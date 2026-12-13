"""Upholstery and hinged right toolbox, in millimetres."""

from math import cos, pi, sin

import numpy as np

from forge import alloy, forged, mesh, slab, steel
from tools3d import (
    actions,
    bar,
    block,
    bolt,
    cream,
    finish,
    gold,
    joint,
    leather,
    loft,
    paint,
    part,
    path,
    ring,
    rubber,
    tan,
    white,
)

# Shared stations give the pan, foam and thin skin the same swept outline.
STATIONS = [
    (-323, 23, 27),
    (-316, 29, 114),
    (-275, 28, 137),
    (-130, 23, 139),
    (-38, 21, 138),
    (30, 1, 143),
    (148, -9, 125),
    (262, -2, 67),
    (276, 5, 17),
]


def upholstery(base):
    g = part("pan", parent=base)
    loft(g, forged, [(x, 0, z - 44, w, 9) for x, z, w in STATIONS], 0.57)
    for x, y, z in [(-240, 85, -25), (163, 54, -62)]:
        for side in (-1, 1):
            block(g, forged, (x, side * y, z), (45, 10, 40), 3)
            bolt(g, x, side * y - 6, z - 11, 8)
    path(
        g,
        paint,
        [
            (-240, -85, -25),
            (-310, -111, 4),
            (-349, -93, 75),
            (-356, -69, 119),
            (-356, 69, 119),
            (-349, 93, 75),
            (-310, 111, 4),
            (-240, 85, -25),
        ],
        10,
        True,
    )
    foam = finish("Sponge rubber", (0.64, 0.32, 0.079), 0.75, 0.35)
    loft(
        part("foam", parent=base),
        foam,
        [(x, 0, z, w, 37) for x, z, w in STATIONS],
        0.57,
    )
    cover = part("cover", parent=base)
    verts, faces = [], []
    # A sheet over the top and both skirts, with an open underside.
    for i, (x, z, w) in enumerate(STATIONS):
        for j in range(33):
            a = -pi / 4 + j * 1.5 * pi / 32
            y = (w + 5) * np.sign(cos(a)) * abs(cos(a)) ** 0.57
            h = z + 43 * np.sign(sin(a)) * abs(sin(a)) ** 0.57
            verts.append((x, y, h))
            if i and j:
                v = len(verts) - 1
                faces.append((v - 34, v - 1, v, v - 33))
    # Close the two ends down to the hem, leaving the bottom open.
    faces.extend(
        [tuple(reversed(range(33))), tuple(range(len(verts) - 33, len(verts)))]
    )
    skin = mesh(cover, leather, verts, faces, (0, 0, 0), 0)
    for face in skin.data.polygons:
        face.use_smooth = True
    skin.modifiers.new("Skirts", "SOLIDIFY").thickness = 3
    for side in (-1, 1):
        path(
            cover, white, [(x, side * (w + 8), z - 11) for x, z, w in STATIONS], 3, True
        )
        path(
            cover,
            leather,
            [(x, side * (w - 10), z - 31) for x, z, w in STATIONS],
            5,
            True,
        )
    xs, heights, widths = zip(*STATIONS)
    for x in range(-288, 233, 30):
        z = np.interp(x, xs, heights)
        w = np.interp(x, xs, widths)
        path(
            cover,
            leather,
            [(x, w * t, z + 43 - 13 * t**6) for t in np.linspace(-0.97, 0.97, 21)],
            3.6,
        )
    # Grab strap passes over the centre, down each side to a steel stud.
    for x in range(-66, -36, 6):
        path(
            cover,
            rubber,
            [
                (x, -140, 4),
                (x, -142, 49),
                (x, -119, 64),
                (x, 0, 71),
                (x, 119, 64),
                (x, 142, 49),
                (x, 140, 4),
            ],
            4,
            True,
        )
    for side in (-1, 1):
        bolt(cover, -51, side * 143, 9, 8)


def saddle(n):
    base = joint(None, (-620, 0, 398) if n != 20 else (0, 0, 0))
    upholstery(base)
    box = joint(None, (-505, -129, 206) if n != 19 else (0, 0, 0))
    body = part("toolbox", parent=box)
    outline = [(-113, 91), (-16, -95), (83, -88), (108, 65), (83, 92)]
    slab(body, paint, outline, 4, 51, 3)
    for (x, z), (a, b) in zip(outline, outline[1:] + outline[:1]):
        side = block(
            body,
            paint,
            ((x + a) / 2, -3, (z + b) / 2),
            (np.hypot(a - x, b - z) + 3, 104, 7),
            2,
        )
        side.rotation_euler.y = -np.arctan2(b - z, a - x)
    path(body, steel, [(x, -53, z) for x, z in outline], 3, closed=True)
    # The front swings out about a vertical hinge, leaving a real recess.
    door = joint(body, (110, -58, 0))
    face = joint(door, (-110, 0, 0))
    slab(face, paint, outline, 4, 0, 3)
    path(face, gold, [(0.89 * x, -5, 0.87 * z) for x, z in outline], 3, closed=True)
    bolt(face, 17, -7, 23, 12)
    bar(body, steel, (109, -55, 24), (109, -55, 60), 5)

    canvas = finish("Ochre canvas", (0.44, 0.19, 0.055), 0.75, 0.26)
    roll = joint(box, (28, -17, -8))
    pouch = part("pouch", parent=roll)
    block(pouch, canvas, (0, 9, 0), (92, 8, 158), 4)
    # Three pockets with rolled hems. The centre pocket overlaps the handle.
    for x, width, top in [(-35, 21, 35), (0, 47, 14), (35, 21, 4)]:
        block(pouch, tan, (x, -10, (top - 76) / 2), (width, 6, top + 76), 2)
        bar(pouch, cream, (x - width / 2, -13, top), (x + width / 2, -13, top), 2.8)
        for side in (-1, 1):
            a = x + side * (width / 2 - 2)
            block(pouch, canvas, (a, -1, (top - 76) / 2), (4, 15, top + 76), 1)
            for z in range(-68, top - 2, 10):
                bar(pouch, cream, (a, -14, z), (a, -14, z + 5), 0.9)
    bar(pouch, canvas, (-43, 0, 71), (-43, 0, -68), 6)
    bar(pouch, cream, (-44, 7, 77), (44, 7, 77), 2.8)
    strap = part("spanner", parent=roll)
    block(strap, steel, (0, -1, -2), (14, 10, 100), 3)
    for z, r in [(-54, 15), (55, 20)]:
        ring(strap, alloy, (0, -1, z), r, r * 0.63, 12)

    def pack(k, keys, t):
        mounted = "framebare" in keys
        door.rotation_euler.z = 0 if mounted else 2.40
        roll.rotation_euler.y = -0.07 if "toolbox" in keys else 0
        for key, g in [("pouch", pouch), ("spanner", strap)]:
            for obj in g.children:
                obj.hide_render = key not in keys or mounted

    actions.append(pack)
