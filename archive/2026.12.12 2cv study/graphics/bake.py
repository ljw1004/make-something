"""Build illustrated plates directly from each player's route and return view."""

import json
import subprocess
import sys
from hashlib import sha256
from math import pi, tau

import numpy as np
from chassis import running
from encode import publish
from instruments import DRIVE_FRAMES
from coach import WINDSCREEN, body
from metal import ROOT, Plate, rx, ry
from metal import renderer as draw
from motor import motors, mount_clutch
from orders import recipes
from PIL import Image
from transmission import drive

families = motors + drive + running + body
base = ROOT.parents[1] / "stories/2cv"
art = base / "assets"
rows = json.loads(subprocess.check_output(["node", str(ROOT / "graphics/catalog.mjs")]))
work = base.parents[1] / "runs/deux"
work.mkdir(exist_ok=True, parents=True)


def angle(n, k=None):
    # Keep the driver's view on the loose return. The car faces the other way.
    if (n, k) == (37, "e"):
        return angle(36) @ ry(pi)

    yaw, pitch = {
        1: (-0.25, 0.32),
        2: (0.43, 0.29),
        3: (-0.48, 0.29),
        4: (0.29, 0.20),
        5: (0.68, 0.28),
        8: (0.54, 0.46),
        9: (0.13, 0.2),
        10: (-0.86, 0.28),
        11: (0.48, 0.41),
        13: (0.57, 0.4),
        15: (0.36, 0.38),
        16: (0.41, 0.48),
        17: (0.41, 0.48),
        18: (0.48, 0.47),
        20: (0.33, 0.32),
        21: (0.93, 0.41),
        22: (0.48, 0.32),
        24: (0.21, 0.23),
        25: (0.65, 0.53),
        28: (0.34, 0.31),
        29: (0.34, 0.31),
        30: (0.56, 0.35),
        31: (0.52, 0.31),
        32: (2.48, 0.34),
        33: (2.84, 0.42),
        34: (0.59, 0.32),
        36: (0.24, 0.17),
        37: (0.85, 0.48),
    }.get(n, (0.56, 0.34))
    return rx(pitch) @ ry(-yaw)


def build(n, keys, t=0):
    p = Plate(keys, t)
    if n == 10 and p.has("abcdefghi"):
        mount_clutch(p)
    else:
        families[n - 1](p)
    if not p.data:
        raise ValueError((n, keys))
    return np.vstack(p.data)


def limits(verts, view):
    pts = verts[:, :3] @ view[:2].astype("f4").T
    return np.array([pts.min(0), pts.max(0)])


def picture(verts, view, scale, box, ss=2, plain=False):
    # Two depth-tested passes reveal objects behind the glass while the
    # ink, blades and rubber in front of it stay fully opaque.
    pane = verts[:, 9] == np.float32(WINDSCREEN[1])
    front = draw_plate(verts, view, scale, box, ss, plain)
    if not pane.any() or pane.all():
        return front
    behind = draw_plate(verts[~pane], view, scale, box, ss, plain)
    return Image.blend(behind.convert("RGBa"), front.convert("RGBa"), 0.50).convert("RGBA")


def draw_plate(verts, view, scale, box, ss, plain):
    v = draw.ctx.buffer(verts.tobytes())
    obj = draw.ctx.vertex_array(draw.geometry, [(v, "3f 3f 4f", "pos", "normal", "paint")])
    im = draw.expose([(obj, view, np.zeros(3))], scale, *box, ss, plain)
    obj.release()
    v.release()
    return im.resize((im.width // ss, im.height // ss), Image.Resampling.LANCZOS)


# Longest visible extent in points on the 390 × 844 drawing. Set the bench
# from its most detailed join, with room for the other branch above/below.
extent = {
    1: 272,
    2: 219,
    3: 292,
    4: 296,
    5: 286,
    6: 266,
    7: 244,
    8: 280,
    9: 307,
    10: 265,
    11: 263,
    12: 267,
    13: 308,
    14: 223,
    15: 313,
    16: 326,
    17: 315,
    18: 291,
    19: 316,
    20: 321,
    21: 317,
    22: 302,
    23: 270,
    24: 317,
    25: 318,
    26: 267,
    27: 283,
    28: 214,
    29: 328,
    30: 237,
    31: 261,
    32: 306,
    33: 294,
    34: 268,
    35: 273,
    36: 260,
    37: 287,
}

# A whole small mechanism can be inspected separately up to its installation.
# These groups share one scale with their mating parts throughout the build.
inspection = {
    3: [("fg4", 1.62)],
    4: [("abcdefg1234569", 3.05)],
    5: [("acd23", 1.6)],
    13: [("abcd123", 1.64), ("e4", 1.42)],
    15: [("abcdefg1234569j", 1.42)],
    17: [("abcdefg1234569", 1.62)],
    19: [("abcd123", 1.86), ("efgh456", 1.57)],
    22: [("abcd1230", 2.25), ("fgh45", 1.4)],
    24: [("b", 1.45), ("c", 1.42)],
    25: [("abc12j", 1.4), ("ig4", 1.8)],
    30: [("b12", 1.95)],
    36: [("efh670", 2.45)],
    37: [("e", 1.2), ("h", 1.8)],
}


def magnifications(n, row, boxes):
    sizes = {k: max(b[1] - b[0]) for k, b in boxes.items()}
    base_scale = 4 * extent[n] / max(sizes.values())
    scale = {k: base_scale for k in sizes}
    for group, factor in inspection.get(n, []):
        for k in group:
            scale[k] *= factor
    # Only a loose detail may be enlarged on its own. A receiver and every
    # successor stay at the same scale even when there are alternative orders.
    for k, size in sizes.items():
        if k in "abcdefghi" and (n, k) != (5, "e") and scale[k] * size < 200:
            scale[k] = max(scale[k], 240 / size)
    for _ in scale:
        for a, b, c in row["recipes"]:
            scale[b] = scale[c] = max(scale[b], scale[c])
            scale[a] = max(scale[a], scale[c])
    for _ in scale:
        for a, b, c in row["recipes"]:
            scale[c] = scale[b] = min(scale[c], scale[b], scale[a], 4 * extent[n] / max(sizes[c], sizes[b]))
    return scale


# The extension is the same for moving illustrations and stills. Count poses
# per view so that e.g. the two gearbox demonstrations can run independently.
motion_frames = {
    (1, "8"): 32, (2, "8"): 32, (3, "3"): 48, (4, "3"): 120, (5, "8"): 48,
    (6, "6"): 32, (7, "2"): 32, (7, "8"): 32, (9, "8"): 40, (10, "7"): 40, (10, "8"): 40,
    (11, "8"): 36, (12, "8"): 32, (13, "3"): 80, (13, "7"): 136, (14, "7"): 32,
    (16, "7"): 96, (17, "8"): 96, (19, "6"): 32, (20, "9"): 32,
    (21, "7"): 48, (23, "8"): 32, (27, "7"): 32, (28, "8"): DRIVE_FRAMES,
    (29, "7"): DRIVE_FRAMES, (31, "7"): 32, (33, "2"): 32,
}


def bake(n):
    row = rows[n - 1]
    states = recipes(row)
    first = {}
    boxes = {}
    frames = {}
    for k, keys in states.items():
        view = angle(n, k)
        # Frame the loose window over the same swing as the finished door.
        # Its still shows the hinge partway open. The fit uses closed geometry.
        loose_window = (n, k) == (31, "5")
        count = motion_frames[31, "7"] if loose_window else motion_frames.get((n, k), 1)
        ts = tau * np.arange(count) / count
        frames[k] = [1.35] if loose_window else ts
        verts = build(n, keys)
        first[k] = verts
        boxes[k] = limits(verts, view)
        if count > 1:
            for t in ts[1:]:
                lim = limits(build(n, keys, t), view)
                boxes[k][0] = np.minimum(lim[0], boxes[k][0])
                boxes[k][1] = np.maximum(lim[1], boxes[k][1])
    scale = magnifications(n, row, boxes)
    metrics = {}
    for k, keys in states.items():
        view = angle(n, k)
        dest = base / row["files"][k]
        out = []
        for t in frames[k]:
            v = first[k] if t == 0 else build(n, keys, t)
            im = picture(v, view, scale[k], boxes[k])
            # Reserve pickup space for the pin, fan hub and exhaust pieces.
            padding = {(1, "e"): (480, 0), (5, "e"): (196, 196), (8, "f"): (540, 376), (8, "g"): (208, 264)}
            if (n, k) in padding:
                w, h = padding[n, k]
                grip = Image.new("RGBA", (max(im.width, w), max(im.height, h)))
                grip.paste(im, ((grip.width - im.width) // 2, (grip.height - im.height) // 2))
                im = grip
            out.append(im)
        count = len(out)
        if count > 1:
            source = work / dest.name
            # Keep the stationary ink identical between poses. Recompressing a
            # lossy intermediate makes the housing appear to change every frame.
            gearbox = (n, k) in {(11, "8"), (12, "8"), (13, "7")}
            duration = 55 if n == 11 or count > 40 else 85
            if (n, k) == (10, "8"):
                duration = [750, 350] + [80] * (count - 2)
                duration[14] = duration[27] = 300
            if n in (28, 29):
                duration = [520] + [40] * (count - 1)
            out[0].save(
                source,
                save_all=True,
                append_images=out[1:],
                duration=duration,
                lossless=gearbox or n in (9, 14),
                quality=25 if gearbox else 92,
                loop=0,
                method=0 if gearbox else 3,
            )
        else:
            source = work / dest.with_suffix(".png").name
            out[0].save(source)
        publish(source, dest, work)
        metrics[k] = [float(scale[k]), boxes[k].mean(0).tolist()]
        metrics[k].extend([sha256(first[k]).hexdigest(), sha256(dest.read_bytes()).hexdigest()])
    (work / f"{n}.json").write_text(json.dumps(metrics))
    print(n, len(states), flush=True)


if __name__ == "__main__":
    for n in list(map(int, sys.argv[1:])) or range(1, 38):
        bake(n)
