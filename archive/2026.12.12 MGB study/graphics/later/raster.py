"""Offscreen orthographic toon pass on the real Sculta solids, including depth-tested ink."""

import json
import struct
from functools import lru_cache
from itertools import product

import moderngl
import numpy as np
from PIL import Image

from .scene import compile_mesh

# Bind the extra reflection to the finish on the original part. That keeps the
# same light on a wheel or spring when a later assembly brings it back.
RELIEF_FINISHES = {
    16: {"graphite cast iron", "forged suspension steel", "machined damper steel",
         "tempered blue black spring steel", "black pivot rubber"},
    17: {"forged swivel", "turned bearing steel", "splined cast hub"},
    19: {"charcoal tire carcass", "reddish black inner tube", "silver painted wheel steel"},
    20: {"cast iron", "ground brake disc faces", "black hydraulic seal",
         "brown graphite friction lining", "machined steel"},
    23: {"cast iron", "oiled spring steel", "rubber", "machined steel"},
    31: {"heater wrinkle paint", "rubber"},
}

VERTEX = """
#version 330
uniform mat4 model, camera;
uniform mat3 normal_matrix;
in vec3 vertex, normal;
out vec3 n;
void main(){gl_Position=camera*model*vec4(vertex,1); n=normalize(normal_matrix*normal);}
"""
FRAGMENT = """
#version 330
in vec3 n;
uniform vec3 base;
uniform float gloss, marked, opacity, fine;
uniform mat3 view_axes;
uniform bool relief;
layout(location=0) out vec4 colour;
layout(location=1) out vec4 surface;
void main(){
    vec3 N=normalize(n);
    float light=dot(N,normalize(vec3(-.6,-.48,.84)));
    float band=.46+.31*smoothstep(.15,.22,light)+.26*smoothstep(.50,.57,light)+.20*max(light,0.);
    float shine=gloss*smoothstep(.87,.98,dot(N,normalize(vec3(-.03,-.99,.06))));
    vec3 material=mix(base*band+vec3(.010,.012,.015),vec3(.88,.88,.83),shine);
    vec3 rgb=pow(clamp(material,0.,1.),vec3(1./2.2));
    // Soft workshop light reflected onto dark faces. Keep the green enamel
    // saturated and leave the bright metal and ink passes alone.
    float shadow=1.-smoothstep(.13,.55,max(max(rgb.r,rgb.g),rgb.b));
    vec3 fill=vec3(.14,.16,.175)*(.46+.54*smoothstep(-.75,.95,N.z))+.048*max(light,0.);
    float cool=smoothstep(.06,.22,2.*(max(base.g,base.b)-base.r));
    rgb+=fill*shadow*mix(1.,.27,cool);
    if (relief && marked == 0.) {
        // A broad light above the viewing side and a narrower return from
        // the right. Roll light across round stock and keep the low faces dark.
        vec3 V=view_axes*N;
        float key=dot(V,normalize(vec3(-.54,.90,.58)));
        float strip=dot(V,normalize(vec3(.86,.38,.32)));
        float high=smoothstep(-.15,.93,key);
        float flash=smoothstep(.78,.99,strip);
        float strength=.64+.36*smoothstep(.01,.075,max(base.g,base.b));
        float sky=smoothstep(.28,.98,N.z);
        float steel=smoothstep(.12,.52,gloss);
        float lift=(.28*high+.16*sky+(.18+.27*gloss)*flash)*strength;
        // A broad white reflection across the turned faces, even when
        // the disc or bearing is turned away from the key light.
        float turned=smoothstep(.17,.34,base.g)*steel;
        lift+=.28*turned*smoothstep(.1,.72,V.z);
        // Warm, diffuse iron and cooler polished steel stay distinct at
        // a shared edge. Keep the rubber neutral and the spring dark.
        vec3 reflection=mix(vec3(1.,.965,.89),vec3(.80,.93,1.),steel);
        reflection=mix(vec3(.9,.94,1.),reflection,smoothstep(.02,.08,base.g));
        rgb=mix(rgb,reflection,min(lift,.68));
    }
    float lum=dot(rgb,vec3(.299,.587,.114));
    vec3 blue=mix(vec3(.075,.16,.22),vec3(.37,.75,.93),lum);
    // Tiny fittings keep their shading and compete for depth like the surrounding metal.
    blue=mix(blue,mix(vec3(.015,.54,.92),vec3(.42,.93,1.),lum),fine);
    colour=vec4(mix(rgb,blue,marked),opacity);
    surface=vec4(.5+.5*N,1.);
}
"""


@lru_cache(None)
def meshes(src):
    raw = compile_mesh(src).read_bytes()
    size = struct.unpack_from("<I", raw, 12)[0]
    doc = json.loads(raw[20 : 20 + size])
    data = raw[28 + size :]

    def array(index):
        a = doc["accessors"][index]
        v = doc["bufferViews"][a["bufferView"]]
        dims = {"VEC3": 3, "SCALAR": 1}[a["type"]]
        dt = {5126: "<f4", 5125: "<u4", 5123: "<u2", 5121: "u1"}[a["componentType"]]
        return np.frombuffer(
            data, dt, a["count"] * dims, v.get("byteOffset", 0) + a.get("byteOffset", 0)
        ).reshape(-1, dims)

    out = {}
    for node in doc["nodes"]:
        if "mesh" not in node:
            continue
        pieces = []
        for prim in doc["meshes"][node["mesh"]]["primitives"]:
            attr = prim["attributes"]
            # Sculta instances repeated shapes with a glTF node transform.
            # Resolve that transform in glTF coordinates before returning to Z-up.
            x, y, z, w = node.get("rotation", (0, 0, 0, 1))
            rotation = np.array(
                [
                    [1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
                    [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                    [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)],
                ]
            )
            matrix = rotation @ np.diag(node.get("scale", (1, 1, 1)))
            translation = node.get("translation", (0, 0, 0))
            if "matrix" in node:
                transform = np.asarray(node["matrix"]).reshape(4, 4).T
                matrix, translation = transform[:3, :3], transform[:3, 3]
            pos = (array(attr["POSITION"]) @ matrix.T + translation)[:, [0, 2, 1]].copy()
            norm = (array(attr["NORMAL"]) @ np.linalg.inv(matrix))[:, [0, 2, 1]].copy()
            pos[:, 1] *= -1
            norm[:, 1] *= -1
            pos *= 1000
            idx = array(prim["indices"]).astype("i4").ravel()
            mat = doc["materials"][prim["material"]] if "material" in prim else {}
            pbr = mat.get("pbrMetallicRoughness", {"baseColorFactor": [0.45, 0.46, 0.46, 1]})
            pieces.append((pos, norm, idx, pbr, mat.get("name", "")))
        out[node["name"]] = pieces
    return out


def basis(eye):
    eye = np.asarray(eye, dtype=float)
    eye /= np.linalg.norm(eye)
    right = np.cross((0, 0, 1), eye)
    if np.linalg.norm(right) < 0.001:
        right = np.array([1.0, 0.0, 0.0])
    right /= np.linalg.norm(right)
    return np.array([right, np.cross(eye, right), eye])


@lru_cache(None)
def corners(src, name):
    vertices = np.vstack([p[0] for p in meshes(src)[name]])
    return np.array([(*pt, 1) for pt in product(*zip(vertices.min(axis=0), vertices.max(axis=0)))])


def extent(objects, view):
    points = np.vstack([(corners(src, name) @ mat.T)[:, :3] @ view.T for src, name, mat, _ in objects])
    return points.min(axis=0), points.max(axis=0)


class Studio:
    def __init__(self):
        self.models = {}
        self.gl = moderngl.create_standalone_context(require=330)
        self.program = self.gl.program(vertex_shader=VERTEX, fragment_shader=FRAGMENT)
        self.gl.enable(moderngl.DEPTH_TEST)
        self.gl.blend_func = moderngl.SRC_ALPHA, moderngl.ONE_MINUS_SRC_ALPHA

    def model(self, src, name):
        if (src, name) in self.models:
            return self.models[src, name]
        result = []
        for pos, norm, idx, mat, material in meshes(src)[name]:
            buf = self.gl.buffer(np.hstack([pos, norm]).astype("f4").tobytes())
            indices = self.gl.buffer(idx.tobytes())
            vao = self.gl.vertex_array(self.program, [(buf, "3f 3f", "vertex", "normal")], indices)
            color = tuple(mat["baseColorFactor"][:3])
            gloss = mat.get("metallicFactor", 0) * (1 - mat.get("roughnessFactor", 0.6)) * 0.84
            if "enamel" in material.lower() or color[0] > 2 * color[1]:
                gloss *= 0.24
            transparent = "transparent glass" in material.lower()
            if name in {"speed_dial_glass", "twin_lens"}:
                continue  # Show the instrument face through its clear lens.
            relief = material in RELIEF_FINISHES.get(src, ())
            result.append((vao, color, gloss, transparent, relief))
        self.models[src, name] = result
        return result

    def draw(self, objects, view, lo, hi, scale, size, *, fine=False):
        width, height = size
        # Two shading samples per reference pixel. Encode at the game's 4:1 canvas.
        w, h = (max(2, round(v / 2)) for v in size)
        bounds = hi - lo
        center = (lo + hi) / 2
        camera = np.eye(4)
        camera[:3, :3] = view
        camera[:3, 3] = -center
        far = max(bounds[2], 1) + 20
        camera = np.diag([2 * 4 * scale / width, 2 * 4 * scale / height, -2 / far, 1]) @ camera
        pr = self.program
        pr["camera"].write(camera.T.astype("f4").tobytes())
        pr["fine"].value = float(fine)
        pr["view_axes"].write(view.T.astype("f4").tobytes())
        textures = [self.gl.texture((w, h), 4) for _ in range(2)]
        depth = self.gl.depth_texture((w, h))
        fb = self.gl.framebuffer(textures, depth)
        fb.use()
        fb.clear(0, 0, 0, 0)
        transparent = []

        def render(vao, color, gloss, mat, mark, relief, alpha):
            pr["model"].write(mat.T.astype("f4").tobytes())
            normal = mat[:3, :3]
            inverse = (
                np.linalg.inv(normal) if abs(np.linalg.det(normal)) > 1e-10 else np.linalg.pinv(normal)
            )
            pr["normal_matrix"].write(inverse.astype("f4").tobytes())
            pr["base"].value = color
            pr["gloss"].value = gloss
            pr["marked"].value = float(mark)
            pr["opacity"].value = alpha
            pr["relief"].value = relief
            vao.render()

        for src, name, mat, mark in objects:
            for vao, color, gloss, glass, relief in self.model(src, name):
                if isinstance(mark, tuple):
                    color = tuple(c**2.2 for c in mark)
                    gloss = 0
                    relief = False
                args = (vao, color, gloss, mat, 0.0 if isinstance(mark, tuple) else mark, relief)
                if glass:
                    transparent.append(args)
                else:
                    render(*args, 1.0)
        self.gl.enable(moderngl.BLEND)
        for args in transparent:
            render(*args, 0.38)
        self.gl.disable(moderngl.BLEND)
        rgba = np.frombuffer(textures[0].read(), np.uint8).reshape(h, w, 4)[::-1].copy()
        normal = np.frombuffer(textures[1].read(), np.uint8).reshape(h, w, 4)[::-1, :, :3].astype("i2")
        z = np.frombuffer(depth.read(), np.float32).reshape(h, w)[::-1] * far
        occupied = rgba[:, :, 3] > 0
        edge = np.zeros((h, w), bool)
        for axis in (0, 1):
            for offset in (-1, 1):
                nearby = np.roll(occupied, offset, axis)
                normal_jump = np.max(np.abs(normal - np.roll(normal, offset, axis)), axis=2) > 74
                behind = np.roll(z, offset, axis) - z > 2.0 / scale
                edge |= occupied & (~nearby | behind | normal_jump)
        rgba[edge, :3] = rgba[edge, :3] * 0.53 + np.array([21, 32, 37]) * 0.47
        near_alpha = rgba[:, :, 3]
        # Standard alpha blending above writes premultiplied RGB over transparent pixels.
        trans = (near_alpha > 0) & (near_alpha < 250)
        rgba[trans, :3] = np.minimum(
            255, rgba[trans, :3].astype(float) / np.sqrt(near_alpha[trans, None] / 255)
        )
        fb.release()
        depth.release()
        for tex in textures:
            tex.release()
        return Image.fromarray(rgba).resize((width, height), Image.Resampling.BILINEAR)
