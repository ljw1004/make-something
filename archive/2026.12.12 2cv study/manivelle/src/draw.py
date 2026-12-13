"""Orthographic construction, pen and coloured wash plates at four times phone size."""

import sys
from functools import lru_cache
from io import BytesIO
from pathlib import Path

import moderngl as gl
import numpy as np
from model import around_z, part, unit
from PIL import Image
from resvg_py import svg_to_bytes

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT / "art"
WORK = ROOT.parents[2] / "runs" / "manivelle"
WORK.mkdir(parents=True, exist_ok=True)
cam = unit(np.array([0.73, 0.34, 0.90]))
side = unit(np.cross([0, 1, 0], cam))
view = np.stack([side, np.cross(cam, side), cam])
ctx = gl.create_standalone_context()
geometry = ctx.program(
    vertex_shader="""
#version 330
in vec3 pos, normal;
in vec4 paint;
uniform mat3 rot;
uniform vec3 offset,projection;
out vec3 n;
out vec4 pigment;
out float depth;
void main(){
    vec3 p=rot*pos + offset;
    gl_Position=vec4(projection*p,1.);
    depth=p.z;
    n=rot*normal;
    pigment=paint;
}
""",
    fragment_shader="""
#version 330
in vec3 n;
in vec4 pigment;
in float depth;
layout(location=0) out vec4 surface;
layout(location=1) out vec4 colour;
void main(){
    vec3 N=normalize(n);
    surface=vec4(N*(N.z<0.?-1.:1.),depth+800.);
    colour=pigment;
    if(gl_FrontFacing && abs(pigment.g-.478)<.002) colour.rgb=vec3(.19,.245,.29);
}
""",
)
painter = ctx.program(
    vertex_shader="""
#version 330
in vec2 p;
void main(){ gl_Position=vec4(p,0.,1.); }
""",
    fragment_shader=Path(__file__).with_name("wash.frag").read_text(),
)
vb = ctx.buffer(np.array([[-1, -1], [3, -1], [-1, 3]], "f4"))
quad = ctx.vertex_array(painter, [(vb, "2f", "p")])
objects = {}


def solid(name):
    if name not in objects:
        buffer = ctx.buffer(part(name).tobytes())
        objects[name] = ctx.vertex_array(geometry, [(buffer, "3f 3f 4f", "pos", "normal", "paint")])
    return objects[name]


def stage(keys, t=0, separate=None):
    for key in keys:
        a = t if key in ("blades", "dog", "hub", "handle") else 0
        rotate = view @ around_z(np.eye(3), a).T
        move = view @ np.array([0, 0, (separate or {}).get(key, 0)])
        yield key, rotate, move


def bounds(parts):
    boxes = []
    for name, r, d in parts:
        pts = part(name)[:, :3] @ r.T + d
        boxes.append([pts.min(0), pts.max(0)])
    return np.min(boxes, axis=0)[0, :2], np.max(boxes, axis=0)[1, :2]


@lru_cache(None)
def details(scale):
    svg = Path(__file__).with_name("shroud.svg").read_text()
    return Image.open(BytesIO(svg_to_bytes(svg_string=svg, zoom=scale / 3.3))).convert("RGBA")


def render(keys, scale, t=0, box=None, separate=None, ss=2, plain=False):
    parts = list(stage(keys, t, separate))
    lo, hi = bounds(parts) if box is None else box
    scene = [(solid(name), r, d) for name, r, d in parts]
    im = expose(scene, scale, lo, hi, ss, plain)
    w, h = im.size
    mid = (lo + hi) * 0.5

    if "shroud" in keys and not plain:
        # Keep the pen overlay registered to the mouth, even in the exploded plate.
        origin = np.array([w / 2, h / 2]) + np.array([-1, 1]) * mid * scale * ss
        origin += np.array([1, -1]) * view[:2, 2] * (separate or {}).get("shroud", 0) * scale * ss
        corner = origin - np.array([333, 508.5]) * scale * ss / 3.3
        im.alpha_composite(details(scale * ss), tuple(np.rint(corner).astype(int)))
    return im.resize((w // ss, h // ss), Image.Resampling.LANCZOS)


def expose(scene, scale, lo, hi, ss=2, plain=False):
    """Shared ink pass. Callers own the geometry and finish work."""
    mid = (lo + hi) * 0.5
    w, h = np.maximum(176, np.ceil((hi - lo) * scale).astype(int) + 24) * ss
    sz = (int(w), int(h))
    surface = ctx.texture(sz, 4, dtype="f4")
    colour = ctx.texture(sz, 4)
    for tex in [surface, colour]:
        tex.filter = (gl.NEAREST, gl.NEAREST)
        tex.repeat_x = tex.repeat_y = False
    depth = ctx.depth_renderbuffer(sz)
    g = ctx.framebuffer([surface, colour], depth)
    g.use()
    g.clear()
    ctx.enable(gl.DEPTH_TEST)
    geometry["projection"].value = (2 * scale * ss / w, 2 * scale * ss / h, -0.001)
    for obj, r, d in scene:
        geometry["rot"].write(r.T.astype("f4").tobytes())
        geometry["offset"].value = tuple(d - np.r_[mid, 0])
        obj.render()
    ctx.disable(gl.DEPTH_TEST)
    image = ctx.texture(sz, 4)
    f = ctx.framebuffer([image])
    f.use()
    surface.use(0)
    colour.use(1)
    for k, v in dict(form=0, paint=1, px=float(ss), magnify=scale, simple=plain).items():
        painter[k].value = v
    quad.render()
    im = Image.frombytes("RGBA", sz, f.read(components=4, alignment=1)).transpose(
        Image.Transpose.FLIP_TOP_BOTTOM
    )
    for resource in (g, f, image, colour, surface, depth):
        resource.release()
    return im


parts = {
    "shroud": (["shroud"], 2.25),
    "blades": (["blades"], 2.25),
    "hub": (["hub"], 4.6),
    "fan": (["blades", "hub"], 2.25),
    "dog": (["dog"], 7.4),
    "gauze": (["gauze"], 2.25),
    "spider": (["spider"], 2.25),
    "guard": (["gauze", "spider"], 2.25),
    "handle": (["handle"], 2.25),
    "mounted": (["shroud", "blades", "hub"], 2.25),
    "fixed": (["shroud", "blades", "hub", "dog"], 2.25),
    "protected": (["shroud", "blades", "hub", "dog", "gauze", "spider"], 2.25),
}
assembly = parts["protected"][0] + ["handle"]
if __name__ == "__main__":
    for key in sys.argv[1:] or parts:
        if key == "study":
            render(parts["fixed"][0], 3.3).save(WORK / "trial.png")
        else:
            render(*parts[key]).save(ART / (key + ".png"))
