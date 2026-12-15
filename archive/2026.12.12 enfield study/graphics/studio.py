"""Render a family of parts under the opening bench lights in Blender."""

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bpy
import numpy as np
from mathutils import Vector

import forge as f
from framing import fixed_view
from motion import exposure
from tools3d import actions, roots

n, source = sys.argv[sys.argv.index("--") + 1 :]
n = int(n)
jobs = json.loads(source)
scene = f.scene
cam = f.cam
if sys.platform == "darwin" and not os.environ.get("BULLET_CPU"):
    prefs = bpy.context.preferences.addons["cycles"].preferences
    prefs.compute_device_type = "METAL"
    prefs.refresh_devices()
    for d in prefs.devices:
        d.use = d.type == "METAL"
    if any(d.use for d in prefs.devices):
        scene.cycles.device = "GPU"
scene.cycles.max_bounces = 3
scene.render.use_persistent_data = True
scene.render.image_settings.compression = 10
scene.render.image_settings.color_mode = "RGBA"
scene.render.image_settings.color_depth = "8"
scene.render.resolution_percentage = 100
scene.cycles.use_denoising = True
scene.cycles.denoising_prefilter = "NONE"
scene.cycles.denoising_quality = "FAST"
if hasattr(scene.cycles, "denoising_use_gpu"):
    scene.cycles.denoising_use_gpu = True
scene.render.film_transparent = True
for g in [f.fly, f.bush, f.wrist, f.rod, f.piston, f.pin, f.rings]:
    roots[g.name] = [g]
    g.hide_render = True

# Display scale and camera orientation are fixed within a fitting sequence.
scales = {
    2: 0.70,
    3: 1.46,
    4: 0.595,
    5: 0.595,
    6: 1.37,
    7: 1.04,
    8: 0.83,
    9: 0.91,
    10: 0.47,
    11: 0.47,
    12: 1.31,
    13: 0.365,
    14: 0.365,
    15: 0.318,
    16: 0.234,
    17: 0.355,
    18: 0.163,
    19: 0.56,
    20: 0.33,
    21: 0.163,
    22: 0.163,
    23: 0.163,
}
whole = n in [18, 21, 22, 23]
direction = Vector((0.47, -1, 0.33))
if n in [2, 4, 5, 10, 11, 20]:
    direction = Vector((0.32, -1, 0.265))
if n in [3, 6, 7, 12]:
    direction = Vector((0.35, -1, 0.31))
if n == 9:
    direction = Vector((-0.65, -1, 0.40))
if n == 10:
    direction = Vector((0.32, 1, 0.265))
if n in [13, 14]:
    direction = Vector((0.48, -1, 0.28))
if n == 15:
    direction = Vector((1, -0.56, 0.34))
if n == 17:
    direction = Vector((1, -0.24, 0.64))
if n == 19:
    direction = Vector((0.59, -1, 0.41))
if whole:
    direction = Vector((0.385, -1, 0.235))
if n in [2, 3, 4, 5, 10, 11] or n >= 20:
    from engine3d import motor

    motor(n)
if n in range(6, 12) or n >= 20:
    from drive3d import transmission

    transmission(n)
if n >= 12:
    from bike3d import chassis

    reveal = chassis(n)

bpy.context.view_layer.update()
families = {}
for k, gs in roots.items():
    for g in gs:
        for o in g.children_recursive:
            if o.type in {"MESH", "CURVE", "FONT"} and o.display_type != "WIRE":
                families[o] = k
for o in scene.objects:
    if o.type == "MESH" and o not in families:
        o.hide_render = True
lights = [
    (o, o.location.copy(), o.data.energy, o.data.size, o.data.size_y)
    for o in scene.objects
    if o.type == "LIGHT"
]
scene.cycles.samples = 4


def drive_layer(output):
    """Look through the near side without moving either sprocket or the camera."""
    groups = [g for key in ("toothed", "finalchain", "chainguard") for g in roots[key]]
    groups.extend(g for g in roots["case"] if g.get("chain_plane"))
    drive = {obj for group in groups for obj in group.children_recursive}
    hidden = [obj for obj in families if obj not in drive and not obj.hide_render]
    for obj in hidden:
        obj.hide_render = True
    scene.render.filepath = f"{output}-drive.png"
    bpy.ops.render.render(write_still=True)
    for obj in hidden:
        obj.hide_render = False


def stage(k, keys, count):
    visible = set(keys)
    assert visible <= roots.keys(), visible - roots.keys()
    # One representative of a repeated fitting is enlarged while loose.
    selected = []
    for o, name in families.items():
        o.hide_render = (
            (o.get("stowed", False) and "framebare" in visible)
            or (o.get("connected", False) and "core" not in visible)
            or (o.get("installed", False) and "barrel" not in visible)
            or name not in visible
            or (
                o.get("repeat", False)
                and (len(keys) == 1 or k == "shock")
                and n not in (12, 15)
                and k != "rubber"
            )
        )
        if not o.hide_render:
            selected.append(o)
    for act in actions:
        act(k, visible, 0)
    bpy.context.view_layer.update()
    active = [o for o in selected if not o.hide_render]
    assert active, k
    boxes = np.concatenate(
        [
            np.array([*o.bound_box]) @ np.array(o.matrix_world.to_3x3()).T
            + np.array(o.matrix_world.translation)
            for o in active
        ]
    )
    lo, hi = boxes.min(0), boxes.max(0)
    mid = Vector((lo + hi) * 0.5)
    maxdim = max(hi - lo)
    d = direction.copy()
    if k in ("spring", "bearing", "backtyre"):
        d.z += 0.24
    if k == "race":
        d.z = 1.35
    if k == "airbox":
        # Look at the back to see the tongue that fits the frame.
        d = Vector((0.48, 1, 0.33))
    if n == 21 and k in ["carb", "spark"]:
        d = Vector((0.39, -1, 0.29))
    # Work at installed scale by default. Close-ups are explicit so an
    # unfamiliar part cannot silently change size merely by becoming a result.
    scale = scales[n]
    if k in (
        "bearing",
        "spring",
        "filter",
        "wires",
        "rubber",
        "battery",
    ):
        scale = max(scale, 96 / maxdim)
    if k in ("airbox", "points", "fork", "hub", "rests", "feed", "return"):
        scale = max(scale, 83 / maxdim)
    if k == "race":
        # Keep the original 44 px diameter of a single loose bearing.
        scale = 44 / 90
    if k in ("ratchet", "small", "sprocket"):
        scale = 55 / maxdim
    if n == 17 and k in ("bulb", "speedo"):
        scale = 0.62 if k == "bulb" else 0.55
    if n == 21 and k in ("spark", "carb"):
        scale = 0.52
    if n == 14 and k in ("toothed", "rearplate", "rearbrake"):
        scale = 0.475
    toolbox = n == 19 and k in (
        "pouch", "toolroll", "spanner", "tools", "toolbox", "boxroll", "boxspanner"
    )
    if toolbox:
        scale = 0.675
        d = Vector((0.25, -1, 0.37))
    if k == "rests":
        d = Vector((0.58, -1, 0.63))
    if k == "tools" and n == 22:
        scale = 0.27
        d = Vector((0.25, -1, 0.37))
    aim = Vector((0, 0, 106))
    if n == 3:
        aim.z = 300
    elif n in (6, 7, 8, 9, 12, 13, 14, 19, 20):
        aim = Vector((0, 0, 0))
    elif n in (10, 11):
        aim = Vector((-126, -56, 81))
    elif whole:
        aim = Vector((-65, 0, 107))
    if scale != scales[n] or (mid - aim).length > 1.8 * maxdim:
        aim = mid
    if count > 1 and n in (2, 4, 6, 7, 11, 15):
        aim = mid
    if toolbox:
        aim = Vector((55, -74, 0))
    if n == 15:
        aim = Vector((-170, 0, 326))
    # Keep loose fittings in the same projection as their final assembly.
    # Only the sensor crop moves when a fitting is shown on its own.
    if n == 16:
        aim = Vector((-280, 0, 66))
    if n == 17:
        aim = Vector((-66, 0, 129))
    if n == 20:
        seat = bool(visible & {"pan", "foam", "cover"})
        aim = Vector((-30, 0, 18) if seat else (-138, -65, 112))
    span = max(275 / scale, maxdim, 820 if n == 17 else 0)
    dist = span * 4.5
    cam.data.clip_end = dist * 3
    cam.location = aim + d.normalized() * dist
    f.aim(cam, aim)
    xyz = (boxes - np.array(cam.location)) @ np.array(cam.rotation_euler.to_matrix())
    xy = xyz[:, :2] * (-dist / xyz[:, 2:])
    a, b = xy.min(0), xy.max(0)
    centre = (a + b) / 2
    size = (b - a) * 1.025 + 8 / scale
    if count > 1 and n != 23:
        size += np.array([20, 22]) / scale
    if n == 15 and count > 1:
        size += 100
    if k in (
        "bearing",
        "spring",
        "feed",
        "return",
        "filter",
        "points",
        "fork",
        "wires",
        "rubber",
        "airbox",
        "battery",
        "rests",
    ):
        scale = max(scale, 72 / max(b - a))
    pixels = np.ceil(size * scale * 4).astype(int)
    frame = fixed_view(n, k, visible)
    if frame:
        centre, pixels = map(np.array, frame)
    if k == "mountings":
        # Move round the down tube to separate the near and far mounting
        # faces. Frame the area between the top tube and the gearbox.
        aim = Vector((-320, 22, 214))
        cam.location = aim + Vector((0.63, -1, 0.30)).normalized() * dist
        f.aim(cam, aim)
        centre, pixels, scale = np.zeros(2), np.array([1000, 688]), 0.59
    cam.data.lens = 36 * dist * scale * 4 / max(pixels)
    cam.data.shift_x, cam.data.shift_y = centre * scale * 4 / max(pixels)
    scene.render.resolution_x, scene.render.resolution_y = map(int, pixels)
    lightscale = max(90, span) / 380
    for obj, pos, power, w, h in lights:
        obj.location = aim + (pos - Vector((0, 0, 85))) * lightscale
        obj.data.energy = power * lightscale**2
        obj.data.size = w * lightscale
        obj.data.size_y = h * lightscale
        f.aim(obj, aim)
    scene.cycles.samples = 4 if count > 1 else (14 if k == "bullet" else 6)
    if n in (21, 22):
        scene.cycles.denoising_quality = "HIGH"
        scene.cycles.denoising_prefilter = "ACCURATE"
    if n == 23:
        scene.cycles.denoising_prefilter = "FAST"
    print("Stage", k, pixels, scale, len(active), flush=True)
    for i in range(
        count // 2 + 1 if k in ("carb", "forks", "frontbrake") and count > 1 else count
    ):
        t = i / count
        if i:
            for act in actions:
                act(k, visible, t)
        output = f.OUT.parent / "enfield-3d" / f"{n}-{k}-{i}"
        # Render both sides of a dissolve at exactly the same shaft and wheel angles.
        mix = exposure(t) if k == "running" else 0
        if mix < 1:
            scene.render.filepath = f"{output}.png"
            bpy.ops.render.render(write_still=True)
        if k in ("engined", "driven", "chainshield"):
            drive_layer(output)
        if mix > 0:
            reveal(k, visible, t, cut=True)
            scene.render.filepath = f"{output}-open.png"
            bpy.ops.render.render(write_still=True)


for job in jobs:
    stage(*job)
