"""Opening bench. Run in Blender 4.2. Units are millimetres, shaft along Y."""

import sys
from math import asin, cos, pi, sin, sqrt, tau
from pathlib import Path

import bpy
from mathutils import Vector

OUT = Path(__file__).resolve().parents[3] / "runs" / "enfield-forge"
OUT.mkdir(parents=True, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.samples = 7
scene.cycles.max_bounces = 4
scene.cycles.use_denoising = True
scene.render.film_transparent = True
scene.view_settings.look = "AgX - Medium High Contrast"
scene.world = bpy.data.worlds.new("Open door")
scene.world.color = (0.071, 0.073, 0.076)


def metal(name, dark, light, rough, relief):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    tree = mat.node_tree
    bs = tree.nodes.get("Principled BSDF")
    bs.inputs["Metallic"].default_value = 0.91

    def node(kind, **args):
        n = tree.nodes.new("ShaderNode" + kind)
        for key, val in args.items():
            if isinstance(val, bpy.types.NodeSocket):
                tree.links.new(val, n.inputs[key])
            else:
                n.inputs[key].default_value = val
        return n

    coord = node("TexCoord").outputs["Object"]

    def noise(scale, coords=coord):
        return node(
            "TexNoise", Vector=coords, Scale=scale, Detail=4.0, Roughness=0.66
        ).outputs[0]

    tarnish = noise(0.078 if relief > 0.1 else 0.106)
    ramp = node("ValToRGB", Fac=tarnish)
    for e, pos, rgb in zip(ramp.color_ramp.elements, (0.21, 0.54), (dark, light)):
        e.position = pos
        e.color = (*rgb, 1.0)
    tree.links.new(ramp.outputs[0], bs.inputs["Base Color"])
    variation = node(
        "MapRange", Value=tarnish, **{"To Min": rough + 0.34, "To Max": rough - 0.19}
    )
    tree.links.new(variation.outputs[0], bs.inputs["Roughness"])
    grain = node("Mapping", Vector=coord, Scale=(0.065, 0.09, 1.9))
    streak = node(
        "Bump", Height=noise(1.8, grain.outputs[0]), Strength=0.24, Distance=0.035
    )
    pits = node(
        "Bump",
        Height=noise(1.5),
        Strength=0.55,
        Distance=relief,
        Normal=streak.outputs[0],
    )
    tree.links.new(pits.outputs[0], bs.inputs["Normal"])
    return mat


# Cast surfaces stay dull. Only ground faces carry a clear band of light.
alloy = metal("Aluminium", (0.15, 0.135, 0.111), (0.53, 0.55, 0.55), 0.365, 0.054)
steel = metal("Ground", (0.29, 0.28, 0.265), (0.63, 0.65, 0.67), 0.275, 0.012)
bronze = metal("Gunmetal", (0.117, 0.064, 0.028), (0.49, 0.30, 0.132), 0.425, 0.068)
blue = metal("Blued", (0.022, 0.016, 0.014), (0.13, 0.15, 0.165), 0.33, 0.042)
iron = metal("Foundry skin", (0.042, 0.018, 0.007), (0.087, 0.09, 0.094), 0.46, 0.32)
forged = metal("Drop forged", (0.101, 0.057, 0.032), (0.26, 0.267, 0.273), 0.37, 0.18)


def group(name):
    obj = bpy.data.objects.new(name, None)
    scene.collection.objects.link(obj)
    return obj


def mesh(parent, mat, verts, faces, pos, edge):
    data = bpy.data.meshes.new(mat.name)
    data.from_pydata(verts, [], faces)
    data.materials.append(mat)
    obj = bpy.data.objects.new(mat.name, data)
    scene.collection.objects.link(obj)
    obj.parent = parent
    obj.location = pos
    if edge:
        b = obj.modifiers.new("Broken edge", "BEVEL")
        b.width, b.segments, b.use_clamp_overlap = edge, 3, False
        b.harden_normals = True
        obj.modifiers.new("Faces", "WEIGHTED_NORMAL")
    return obj


def turn(parent, mat, profile, pos=(0, 0, 0), shaft=True, edge=0.45, gap=0):
    # Profile runs up the outside, returning along the bore.
    n, m = (128 if __name__ == "__main__" else 64), len(profile)
    verts, faces = [], []
    for i in range(n + bool(gap)):
        a = -0.94 + gap / 2 + (tau - gap) * i / n
        for r, h in profile:
            x, y = r * cos(a), r * sin(a)
            verts.append((x, h, -y) if shaft else (x, y, h))
    for i in range(n):
        k, l = i * m, ((i + 1) % (n + bool(gap))) * m
        for j in range(m):
            f = (j + 1) % m
            faces.append((k + j, l + j, l + f, k + f))
    if gap:
        faces.extend([tuple(range(m)), tuple(reversed(range(n * m, (n + 1) * m)))])
    obj = mesh(parent, mat, verts, faces, pos, edge)
    for i, p in enumerate(obj.data.polygons):
        j = i % m
        p.use_smooth = i < n * m and profile[j][1] != profile[(j + 1) % m][1]
    return obj


def sleeve(parent, mat, outer, inner, first, last, **kwargs):
    return turn(
        parent,
        mat,
        [(outer, first), (outer, last), (inner, last), (inner, first)],
        **kwargs,
    )


def cut(obj, r, pos, shaft=True, depth=140):
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=80,
        radius=r,
        depth=depth,
        location=pos,
        rotation=(pi / 2 if shaft else 0, 0, 0),
    )
    tool = bpy.context.object
    tool.parent = obj.parent
    tool.display_type = "WIRE"
    tool.hide_render = True
    mod = obj.modifiers.new("Drill", "BOOLEAN")
    mod.object = tool
    mod.operation = "DIFFERENCE"
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.modifier_move_to_index(modifier=mod.name, index=0)


def slab(parent, mat, points, half, centre=0, edge=1):
    n = len(points)
    verts = [(x, y, z) for y in (centre - half, centre + half) for x, z in points]
    faces = [tuple(range(n)), tuple(reversed(range(n, n * 2)))]
    faces += [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)]
    return mesh(parent, mat, verts, faces, (0, 0, 0), edge)


piston, rings, wrist, rod, bush, fly, pin = [
    group(k) for k in ("piston", "rings", "wrist", "rod", "bush", "fly", "pin")
]
# Thin skirt and relieved bottom. Separate lands make true open grooves.
skirt = sleeve(piston, alloy, 34.75, 29, -28, 14, shaft=False, edge=0.30)
skirt.modifiers["Broken edge"].use_clamp_overlap = True
cut(skirt, 10, (0, 0, 0))
cut(skirt, 17, (0, 0, -39))
for s in (-1, 1):
    sleeve(piston, forged, 14, 10, 18, 30, pos=(0, 0, 0), edge=0.6).scale.y = s
sleeve(piston, blue, 30.7, 22, 13, 34, shaft=False)
for a, b in [(17.8, 21.8), (24.8, 28.6), (31.6, 36.8)]:
    sleeve(piston, alloy, 34.76, 30, a, b, shaft=False, edge=0.32)
turn(
    piston,
    alloy,
    [
        (33, 36),
        (34.6, 36.7),
        (31, 38),
        (22, 39.7),
        (0.01, 40),
        (0.01, 27),
        (22, 27),
        (22, 36),
    ],
    shaft=False,
    edge=0.12,
)
turn(
    piston,
    iron,
    [(32, 37.75), (30, 38.65), (21, 40.1), (0.01, 40.6), (0.01, 39), (24, 38.6)],
    shaft=False,
    edge=0.1,
)
for z in (-20.9, -20.1, -19.3):
    sleeve(piston, forged, 34.83, 34.6, z, z + 0.28, shaft=False, edge=0.035)
for i, (a, b) in enumerate([(14, 17.8), (21.8, 24.8), (28.6, 31.6)]):
    band = sleeve(
        rings,
        steel if i else bronze,
        34.98,
        30.8,
        a + 0.15,
        b - 0.15,
        shaft=False,
        edge=0.21,
        gap=0.117,
    )
    band.rotation_euler.z = i * 2.1
    lip = sleeve(
        rings, blue, 34.99, 34.5, a + 0.26, a + 0.94, shaft=False, edge=0.06, gap=0.117
    )
    lip.rotation_euler.z = band.rotation_euler.z
    if not i:
        sleeve(
            rings,
            blue,
            34.99,
            34.55,
            a + 1.45,
            a + 2.35,
            shaft=False,
            edge=0.08,
            gap=0.117,
        )
turn(wrist, steel, [(8.7, -34), (9.9, -33), (9.9, 33), (8.7, 34), (5, 34), (5, -34)])
# Tapered web between forged flanges.
slab(rod, forged, [(-15, 24), (15, 24), (8.8, 162), (-8.8, 162)], 3.5, edge=1.4)
flange = [
    (10, 24),
    (20, 22),
    (15, 34),
    (12, 49),
    (8.7, 148),
    (11, 163),
    (5, 163),
    (4, 151),
    (7.5, 47),
]
for s in (1, -1):
    slab(rod, alloy, [(s * x, z) for x, z in flange[::s]], 10, edge=1.7)
sleeve(rod, alloy, 17.8, 13, -12, 12, pos=(0, 0, 175), edge=1.15)
sleeve(rod, bronze, 13, 10, -12.3, 12.3, pos=(0, 0, 175))
sleeve(rod, alloy, 32, 24, -14, 14, edge=1.35)
sleeve(rod, blue, 24.1, 22, -14.15, 14.15)
liner = sleeve(bush, steel, 21.95, 15.1, -14.7, 14.7, edge=0.65)
cut(liner, 2.5, (0, 0, 0), shaft=False)
sleeve(bush, blue, 19.6, 18.9, -14.74, -14.5, edge=0.07)
sleeve(bush, alloy, 17.7, 15.1, -14.82, -14.5, edge=0.08)
# Rear cheek. Keep the near face open so the crankpin is visible throughout.
disc = sleeve(fly, iron, 99, 14, 19, 50, edge=0.95)
cut(disc, 12.1, (0, 0, 45))
rim = turn(fly, steel, [(100, 15), (101, 17), (101, 51), (99, 53), (88, 53), (88, 15)])
# Shallow knocks on the outside lip, clear of mating faces.
for angle, radius in (
    (0.24, 2.45),
    (0.285, 1.45),
    (0.95, 1.5),
    (1.96, 3.1),
    (2.02, 1.2),
    (3.5, 2.2),
    (4.36, 2.1),
    (5.57, 2.5),
):
    bpy.ops.mesh.primitive_uv_sphere_add(
        segments=16,
        ring_count=10,
        radius=radius,
        location=(100 * cos(angle), 15.6, 100 * sin(angle)),
    )
    dent = bpy.context.object
    dent.parent = fly
    dent.display_type = "WIRE"
    dent.hide_render = True
    mod = rim.modifiers.new("Rim bruise", "BOOLEAN")
    mod.object = dent
    mod.operation = "DIFFERENCE"
for r in (89, 89.8, 90.4, 97.8):
    sleeve(fly, forged, r, r - 0.25, 14.95, 15.3, edge=0.025)
sleeve(fly, blue, 96, 95, 14.8, 15.2, edge=0.08)
sleeve(fly, forged, 87.6, 82, 16, 19.3)
sleeve(fly, steel, 24, 14, 16, 20)
# The far mainshaft projects into the roller bearing behind the cheek.
turn(
    fly,
    steel,
    [(14, 16), (14, 51), (14.95, 53), (14.95, 79), (13.6, 81), (4, 81), (4, 16)],
    edge=0.28,
)
sleeve(fly, steel, 20, 12.1, 15.35, 20, pos=(0, 0, 45))
arc = [
    (
        77 * cos(pi + 0.24 + i * (pi - 0.48) / 64),
        77 * sin(pi + 0.24 + i * (pi - 0.48) / 64),
    )
    for i in range(65)
]
slab(
    fly,
    forged,
    arc + [(48, -17), (21, -26), (0, -28), (-21, -26), (-48, -17)],
    2.5,
    17.4,
    1.2,
)
for x in (-38, 38):
    sleeve(fly, blue, 8, 0.1, 14.2, 15.2, pos=(x, 0, -43), edge=0.36)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=6, radius=6.3, depth=4, rotation=(pi / 2, 0, 0)
    )
    bolt = bpy.context.object
    bolt.parent = fly
    bolt.location = (x, 12.4, -43)
    bolt.data.materials.append(steel)
    bevel = bolt.modifiers.new("Chamfer", "BEVEL")
    bevel.width, bevel.segments = 0.6, 2
turn(
    pin,
    steel,
    [
        (10, -40),
        (12, -38),
        (12, -15),
        (15, -15),
        (15, 15),
        (12, 15),
        (12, 50),
        (10, 52),
        (4, 52),
        (4, -40),
    ],
)
sleeve(pin, blue, 9, 7.1, -40.2, -39.85, edge=0.15)
# A bright bevel lets the fitted hollow wrist pin stand out against its bore.
sleeve(wrist, alloy, 9.25, 5.2, -34.35, -33.35, edge=0.28)


def aim(obj, xyz):
    obj.rotation_euler = (
        (Vector(xyz) - obj.location).to_track_quat("-Z", "Y").to_euler()
    )


def light(location, power, width, height, colour):
    bpy.ops.object.light_add(type="AREA", location=location)
    obj = bpy.context.object
    obj.data.shape = "RECTANGLE"
    obj.data.size, obj.data.size_y = width, height
    obj.data.energy = power
    obj.data.color = colour
    aim(obj, (0, 0, 85))


# Broad light from the open side of the workshop, sky and stone bounce.
light((-245, -320, 475), 8200000, 475, 390, (1, 0.92, 0.81))
light((250, 155, 235), 2330000, 310, 430, (0.82, 0.9, 1))
light((170, -370, 35), 700000, 265, 350, (0.91, 0.94, 1))
light((-75, -60, -285), 400000, 420, 340, (1, 0.80, 0.61))
bpy.ops.object.camera_add()
cam = scene.camera = bpy.context.object
cam.data.clip_end = 4000

# width and height of frame in mm, centre height, pixels/mm at 4x.
shots = {
    "piston": (100, 112, 4, 4),
    "rings": (100, 66, 16, 5.35),
    "rod": (100, 248, 80, 4),
    "bush": (70, 70, 0, 6.4),
    "fly": (255, 246, 0, 4),
    "pin": (110, 112, 5, 4.3),
    "wrist": (88, 80, 0, 6),
    "slug": (100, 112, 4, 4),
    "lined": (100, 248, 80, 4),
    "ecc": (255, 246, 0, 4),
    "aligned": (120, 290, 92, 4),
    "pivot": (120, 290, 92, 4),
    "crank": (300, 435, 72, 4),
}
sets = {
    "slug": [piston, rings],
    "lined": [rod, bush],
    "ecc": [fly, pin],
    "aligned": [piston, rings, rod, bush],
    "pivot": [piston, rings, rod, bush, wrist],
    "crank": [piston, rings, rod, bush, wrist, fly, pin],
}


def front_cheek(parent):
    # Only the load path of the second cheek is left in the cutaway.
    sleeve(parent, steel, 17, 12.1, -36.5, -19.5, pos=(0, 0, 45), edge=0.55)
    bridge = [(-12.5, 12.5), (12.5, 12.5), (12.5, 31.5), (-12.5, 31.5)]
    slab(parent, forged, bridge, 7.5, -28, 3)
    turn(
        parent,
        steel,
        [
            (7.8, -93),
            (8.9, -91),
            (8.9, -76),
            (13, -76),
            (13, -41),
            (17, -38),
            (17, -18),
            (3, -18),
            (3, -93),
        ],
    )


def fit(frame, start, stop):
    return (1 + cos(pi * min(1, max(0, (frame - start) / (stop - start))))) / 2


def pose(key, frame):
    scene.cycles.samples = 4 if key == "crank" else 7
    # Slide the closed eye on first, then seat the near cheek. One turn
    # ends at the same dead centre, ready for the replay to separate them.
    angle = tau * max(0, frame - 20) / 32
    x, z = (45 * sin(angle), 45 * cos(angle)) if key == "crank" else (0, 0)
    wrist_z = z + sqrt(175**2 - x * x) if rod in sets.get(key, []) else 0
    visible = sets.get(key, [bpy.data.objects.get(key)])
    for parent in (piston, rings, wrist, rod, bush, fly, pin):
        for obj in parent.children:
            obj.hide_render = obj.display_type == "WIRE" or parent not in visible
        parent.location = (0, 0, 0)
        parent.rotation_euler = (0, 0, 0)
    for part in (rod, bush):
        part.location = (x, 0, z)
        part.rotation_euler.y = -asin(x / 175)
    for part in (piston, rings, wrist):
        part.location = (0, 0, wrist_z)
    fly.rotation_euler.y = angle
    if key in ("ecc", "crank"):
        pin.location = (x, 0, z if key == "crank" else 45)
    for obj in cheek.children:
        obj.hide_render = key != "crank"
    if key == "crank":
        for g in (piston, rings, wrist, rod, bush):
            g.location.y = -66 * fit(frame, 0, 10)
        cheek.location.y = -124 * fit(frame, 10, 20)
        cheek.rotation_euler.y = angle
    if key == "rings":
        rings.rotation_euler.z = -2.1
        rings.location.z = -7.8
        for obj in rings.children:
            obj.hide_render = abs(obj.rotation_euler.z - 2.1) > 0.001
    w, h, mid, scale = shots[key]
    centre = Vector((0, 28 if key in ("fly", "ecc") else 0, mid))
    direction = Vector(
        (0.93, -1, 0.64) if key in ("wrist", "pin", "bush") else (0.57, -1, 0.49)
    )
    # Reframe the sensor without moving the viewpoint as the assembly grows.
    target = Vector((0, 0, 72))
    cam.location = target + direction.normalized() * 1510
    aim(cam, target)
    shift = cam.rotation_euler.to_matrix().inverted() @ (centre - cam.location)
    cam.data.lens = 36 * 1510 / max(w, h)
    cam.data.shift_x, cam.data.shift_y = (
        v * 1510 / (-shift.z * max(w, h)) for v in shift.xy
    )
    scene.render.resolution_x, scene.render.resolution_y = (
        round(w * scale),
        round(h * scale),
    )
    scene.render.filepath = str(OUT / f"{key}-{frame:02}.png")
    bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    cheek = group("Inspection section of near cheek")
    front_cheek(cheek)
    scene.render.use_persistent_data = True
    for name in sys.argv[sys.argv.index("--") + 1 :] or shots:
        key, _, single = name.partition(":")
        for frame in [int(single)] if single else range(52 if key == "crank" else 1):
            pose(key, frame)
