"""Closed faces on the Bullet. X forward, -Y towards the rider's right."""

import numpy as np

from forge import alloy, forged, iron, mesh, steel
from tools3d import bar, block, bolt, loft, part, path, ring, rubber, wheel


def shell(g, outline, levels, material=alloy):
    """A cast lip, shoulder and shallow dome swept round one XZ outline.

    levels are (depth along Y, inset in mm). The knots for each flange run
    anticlockwise. Use local normals so the tight neck retains its width.
    """
    knots = np.asarray(outline, dtype=float)
    a, b, c, d = [np.roll(knots, shift, axis=0) for shift in (1, 0, -1, -2)]
    t = np.arange(6)[None, :, None] / 6
    b, p, q, r = [
        v[:, None, :]
        for v in (b, c - a, 2 * a - 5 * b + 4 * c - d, 3 * (b - c) + d - a)
    ]
    xy = (b + 0.5 * t * (p + t * (q + t * r))).reshape(-1, 2)
    tangent = np.roll(xy, -1, axis=0) - np.roll(xy, 1, axis=0)
    normal = tangent[:, ::-1] * [-1, 1] / np.linalg.norm(tangent, axis=1)[:, None]
    verts = [(x, y, z) for y, step in levels for x, z in xy + step * normal]
    n = len(xy)
    faces = []
    for row in range(len(levels) - 1):
        for i in range(n):
            j = row * n + i
            k = row * n + (i + 1) % n
            faces.append((j, k, k + n, j + n))
    obj = mesh(
        g,
        material,
        verts,
        faces + [tuple(range(len(verts) - n, len(verts)))],
        (0, 0, 0),
        0,
    )
    for f in obj.data.polygons:
        f.use_smooth = len(f.vertices) == 4
    return obj


def outer(key):
    g = part(key)
    g["outer"] = True
    return g


def timing_side():
    # Plates 02-55 and 04-15. The case, oil filter and magneto-drive boss
    # are separate from the small, roughly triangular gearbox end cover.
    g = outer("case")
    wheel(g, alloy, (0, -69, 0), 122, 46, e=7)
    wheel(g, forged, (0, -94, 0), 117, 5)
    block(g, alloy, (-116, -61, -8), (167, 88, 208), 22)
    block(g, alloy, (-76, -29, -105), (179, 140, 37), 12)
    for x in (-146, -77):
        wheel(g, steel, (x, -22, -127), 13, 9, "z")
    # Tappet inspection door at the bottom of the pushrod tunnel.
    block(g, iron, (0, -82, 138), (114, 45, 96), 12)
    block(g, alloy, (0, -107, 138), (95, 9, 79), 4)
    block(g, forged, (0, -114, 138), (88, 13, 72), 6)
    for z in range(114, 166, 9):
        block(g, iron, (0, -121, z), (77, 4, 4), 1.5)
    bolt(g, 0, -125, 138, 10)
    g = outer("chest")
    outline = [
        (-179, -82),
        (-134, -113),
        (-38, -115),
        (53, -106),
        (97, -76),
        (115, -21),
        (105, 35),
        (72, 72),
        (-13, 87),
        (-56, 129),
        (-83, 168),
        (-125, 176),
        (-158, 149),
        (-165, 109),
        (-163, 60),
        (-187, 7),
    ]
    shell(
        g,
        outline,
        [
            (-72, 2),
            (-101, 0),
            (-106, 0),
            (-108, 4),
            (-111, 4),
            (-113, 0),
            (-125, 1),
            (-131, 6),
            (-135, 15),
            (-136, 18),
        ],
    )
    for x, z in [
        (-168, 8),
        (-146, 72),
        (-53, 88),
        (27, 66),
        (88, 32),
        (96, -42),
        (41, -89),
        (-47, -99),
        (-143, -86),
    ]:
        wheel(g, alloy, (x, -135, z), 10, 7, e=2)
        bolt(g, x, -139, z, 5)
    # Raised diagonal oilway and the horizontal pump and filter housings.
    path(
        g,
        alloy,
        [
            (-112, -125, 137),
            (-83, -125, 94),
            (-32, -125, 45),
            (11, -125, 30),
            (57, -125, 24),
        ],
        38,
        True,
    )
    wheel(g, alloy, (43, -123, 31), 47, 68, e=21)
    for z, x0, x1, r in [(6, -159, 103, 21), (-71, -110, 90, 25)]:
        wheel(g, alloy, ((x0 + x1) / 2, -139, z), r, x1 - x0, "x", 5)
        for x in (x0, x1):
            wheel(g, steel, (x, -139, z), r + 1, 6, "x", 1)
            wheel(g, alloy, (x + (-4 if x < 0 else 4), -139, z), r - 3, 9, "x", 3)
    for x, z in [(0, 6), (-101, -36), (-57, -62), (16, -62), (65, -58)]:
        bolt(g, x, -163 if z == 6 else -138, z, 9 if z == 6 else 6)
    for y, r, d in [(-129, 47, 36), (-148, 44, 9), (-155, 39, 12)]:
        wheel(g, alloy, (-111, y, 139), r, d, e=3)
    # Keep the two gear lever shafts and kick shaft centred on the original
    # gearbox axes. The raised arc follows the short neutral finder.
    g = outer("gearcase")
    shell(
        g,
        [
            (-339, -23),
            (-311, -51),
            (-304, -99),
            (-271, -125),
            (-218, -119),
            (-193, -84),
            (-190, 12),
            (-207, 54),
            (-302, 63),
            (-339, 50),
            (-357, 12),
        ],
        [
            (-105, 1),
            (-119, 0),
            (-121, 3),
            (-124, 3),
            (-126, 0),
            (-157, 1),
            (-166, 5),
            (-171, 14),
        ],
    )
    for x, z in [(-309, -23), (-333, 38), (-215, 36), (-206, -54), (-257, -110)]:
        bolt(g, x, -173, z, 6)
    for x, z, r in [(-274, -66, 28), (-228, -87, 21), (-309, -23, 20), (-274, 0, 19)]:
        wheel(g, alloy, (x, -174, z), r, 14, e=5)
        ring(g, steel, (x, -182, z), r - 4, r - 8, 4)
    path(
        g,
        steel,
        [(-311, -177, 6), (-277, -178, 19), (-245, -177, 15), (-227, -177, 1)],
        4,
        True,
    )
    path(
        g,
        rubber,
        [(-225, -155, 44), (-215, -109, 123), (-240, -83, 250), (-255, -18, 350)],
        4,
        True,
    )["cable"] = True


def cylinder_head():
    g = outer("casting")
    # The wide light-alloy fins overhang the dark iron barrel.
    for i in range(6):
        r = (93, 99, 105, 109, 110, 108)[i]
        wheel(g, alloy, (0, 0, 261 + i * 12), r, 6, "z", 2).scale.y = 0.87
    wheel(g, alloy, (0, 0, 292), 77, 65, "z", 7)
    for x in (-43, 43):
        block(g, alloy, (x, -27, 320), (84, 126, 27), 11)
    # The two rounded lips sit separately on the rocker box flanges.
    for x in (-47, 47):
        caps = outer("rockercap")
        wheel(caps, forged, (x, -14, 332), 46, 5, "z", 1).scale.y = 1.55
        wheel(caps, alloy, (x, -14, 337), 46, 7, "z", 2).scale.y = 1.55
        wheel(caps, alloy, (x, -14, 359), 43, 43, "z", 10).scale.y = 1.55
        for y in (-62, 31):
            wheel(caps, steel, (x, y, 382), 9, 7, "z", 1)
        bar(caps, alloy, (x - 26, -65, 341), (x - 26, -60, 370), 5)
        if x > 0:
            for obj in caps.children:
                obj["repeat"] = True


def exhaust():
    # Plate 07-10. The front bend turns outboard of the downtube, then
    # tucks underneath the filter. The clamp and stay belong to the pipe.
    g = part("pipe")
    path(
        g,
        steel,
        [
            (92, -25, 293),
            (162, -68, 269),
            (214, -110, 207),
            (215, -163, 62),
            (173, -201, -51),
            (84, -214, -118),
            (-67, -214, -137),
            (-200, -214, -144),
            (-352, -232, -150),
            (-410, -238, -152),
        ],
        19,
        True,
    )
    tail = part("pipe", (0, 0, 12))
    loft(
        tail,
        steel,
        [
            (-1060, -214, -148, 20, 20),
            (-1054, -214, -148, 24, 24),
            (-982, -214, -150, 24, 24),
            (-937, -214, -151, 43, 43),
            (-899, -214, -153, 45, 45),
            (-510, -214, -163, 44, 44),
            (-470, -214, -164, 42, 42),
            (-442, -214, -164, 22, 22),
            (-397, -214, -164, 22, 22),
        ],
        1,
    )
    for x, z, r in [
        (-1049, -148, 25),
        (-935, -151, 45),
        (-485, -163, 45),
        (-414, -164, 26),
    ]:
        ring(tail, alloy, (x, -214, z), r, r - 5, 12, "x")
    ring(g, alloy, (107, -35, 288), 29, 16, 16, "x").rotation_euler.z = -0.52
    path(g, forged, [(-495, -202, -147), (-480, -172, -101), (-404, -113, -46)], 11)
    bolt(g, -415, -123, -53, 9)
    # The silencer clears the projecting end of the shock absorber stud.
    tail.location.y = -24
