"""The saloon in its assembly coordinates. X across, Y up, Z towards the grille."""

from math import cos, pi, sin, tau

import numpy as np
from banquette import bench, upholstered
from chassis import power, roadwheel
from instruments import lamps, speedometer, starter, wipers
from metal import (
    BLACK,
    BRASS,
    CLOTH,
    CREAM,
    ENAMEL,
    GLASS,
    GREY,
    IRON,
    LEATHER,
    RED,
    RUBBER,
    SHADOW,
    TIN,
    UP,
    WHITE,
    ZINC,
    Plate,
    X,
    rx,
    ry,
    rz,
)

PAINT = ("849eaa", 0.53)
LIGHT = ("c0c5ba", 0.62)
ROOF = ("584339", 0.17)
WINDOW = ("79afc0", 0.68)
WINDSCREEN = ("79afc0", 0.681)
STRIPE = ("dab878", 0.16)


# Door profiles in the side elevation. In local coordinates the front is on the left.
def outline(q, pts, z=0, r=1.5, m=IRON):
    q.pipe([(x, y, z) for x, y in pts + [pts[0]]], r, m)


def pane(q, pts, glazed=True):
    if glazed:
        q.slab(pts, -2, 1, WINDOW)
    outline(q, pts, -1, 1.6, BLACK)
    outline(q, pts, 0, 1, LIGHT)


def egg_sign(q):
    """Painted directly on the door. Each colour lies flat against the panel."""
    scarlet = ("c3291c", 0.05)
    gold = ("ffbc20", 0.08)
    cream = ("fff5be", 0.07)
    brown = ("411f23", 0.05)
    # Local coordinates across the sign, midway between the handle and sill.
    hand = -1 if np.linalg.det(q.rot) < 0 else 1
    # Letter along the sill. The panel supplies the entire viewing angle.
    p = q.at((-32, 41, 0.09), np.diag([hand, 1, 1]))

    def dab(x, y, w, h, z, paint, tilt=0):
        a = np.arange(42) * tau / 42
        rim = np.column_stack((w * np.cos(a), h * np.sin(a), np.zeros_like(a)))
        p.at((x, y, z), rz(tilt)).skin([np.zeros_like(rim), rim], paint, True, False, True)

    # Ochre and vermilion pinstripes around the cream ground.
    for i, (w, h, dye) in enumerate(
        [(29.7, 16.8, brown), (29, 16, gold), (27.7, 14.7, scarlet), (26.5, 13.7, cream)]
    ):
        dab(0, 0, w, h, 0.025 * i, dye)

    # Hand-letter ŒUFS twice, offsetting the ochre underpainting slightly.
    def stroke(points, width):
        xy = np.array(points, float)
        tangent = np.gradient(xy, axis=0)
        edge = tangent[:, ::-1] * [1, -1] * (width / 2) / np.linalg.norm(tangent, axis=1)[:, None]
        for dx, dy, z, paint in [(0.55, -0.65, 0.1, gold), (0, 0, 0.13, scarlet)]:
            band = np.stack([xy - edge, xy + edge], axis=1)
            band[:, :, 0] += dx
            band[:, :, 1] += dy
            p.skin(np.dstack([band, np.full(band.shape[:2], z)]), paint, False, False, True)

    a = np.linspace(0, tau, 38)
    stroke(np.column_stack((-17.5 + 4.2 * np.cos(a), 5.35 * np.sin(a))), 3.1)
    stroke([(-13.6, -6.65), (-13.6, 6.65)], 3.1)
    for y, end in [(-5.25, -6.4), (0, -7.2), (5.25, -6.4)]:
        stroke([(-14, y), (end, y)], 2.8)
    a = np.linspace(-pi, 0, 19)
    stroke([(-3.5, 6.9), *zip(3.25 * np.cos(a) - 0.25, 3.25 * np.sin(a) - 2.3), (3, 6.9)], 3.2)
    stroke([(6.8, -6.65), (6.8, 6.6)], 3.1)
    stroke([(6, 5.25), (13.5, 5.25)], 2.9)
    stroke([(6, 0.2), (12.8, 0.2)], 2.7)
    stroke([(21.7, 4), (20.6, 5), (19, 5.35), (17.4, 5), (16.2, 3.9),
            (16, 2.5), (16.5, 1.4), (18, 0.5), (20.2, -0.6), (21.5, -1.8),
            (21.8, -3.3), (21.1, -4.6), (19.6, -5.4), (17.7, -5.4),
            (16, -4.8), (14.9, -3.7)], 2.95)
    dab(-1, -9.4, 10.7, 0.8, 0.14, scarlet)

    # A white hen perched on the pinstripe, clear of the door handle.
    for x, y, w, h, tilt in [(8, 16, 3.8, 1.5, 0.94), (9, 15, 3.2, 1.4, 0.55),
                              (3, 13.1, 6.4, 4, 0.06), (-1, 16.4, 3, 3.9, 0.22)]:
        dab(x, y, w, h, 0.15, brown, tilt)
        dab(x, y, w - 0.65, h - 0.65, 0.17, cream, tilt)
    for x, y in [(-2.9, 19.6), (-1.4, 20.6), (0.2, 20.2)]:
        dab(x, y, 1.05, 1.45, 0.18, scarlet, -0.3)
    dab(-3.1, 14.8, 0.95, 1.4, 0.18, scarlet)
    dab(-4, 16.6, 1.55, 0.71, 0.19, gold, 0.18)
    dab(-2, 17.6, 0.51, 0.56, 0.2, brown)
    dab(3.7, 13.1, 3.75, 2, 0.18, gold, 0.23)
    dab(3.3, 13.6, 3.25, 1.6, 0.19, cream, 0.23)


def door(q, front=True, glazed=True):
    if front:
        base = [(-65, 21), (-60, 17), (-1, 17), (-1, 71), (-66, 71)]
        top = [(-66, 70), (-52, 111), (-44, 115), (-2, 121), (-1, 69)]
    else:
        base = [(3, 17), (38, 17), (46, 34), (60, 46), (78, 49), (69, 71), (3, 71)]
        top = [(3, 69), (3, 121), (42, 117), (58, 110), (70, 70)]
    q.slab(base, -6, 6, PAINT)
    outline(q, base, 0, 1, SHADOW)
    outline(q, top, -1, 2.9, PAINT)
    q.rod((base[-1][0], 67, 1), (base[-2][0], 67, 1), 1.1, LIGHT)
    if front:
        q.ink([(-60, 22, 1), (-34, 22, 1), (-6, 23, 1)], 0.66, LIGHT)
        egg_sign(q)
    else:
        q.rod((50, 60, 2), (60, 60, 2), 1.7, TIN)
        q.bolt(57, 60, 1, 2)
        q.ink([(8, 23, 1), (34, 23, 1), (40, 32, 1)], 0.62, LIGHT)
        if glazed:
            rear_glass(q)


def rear_glass(q):
    pane(q.at((0, 0, 1)), [(8, 74), (8, 116), (43, 112), (54, 107), (64, 74)])
    q.ink([(15, 89, 1), (25, 111, 1)], 1.3)
    q.ink([(22, 86, 1), (33, 110, 1)], 0.47)


def fold(q, angle=0, upper=True, lower=True, hinge=True, glazed=True):
    if upper:
        pane(q, [(-54, 92), (-48, 109), (-41, 112), (-7, 115), (-7, 92)], glazed)
        q.box(-37, 109, 2, 10, 5, 4, IRON)
        q.bolt(-37, 109, 5, 2, BRASS)
        if glazed:
            q.ink([(-41, 94, 1), (-33, 111, 1)], 1.3)
    if lower:
        p = q.at((0, 92, 2), rx(-angle)).at((0, -92, -2))
        pane(p, [(-55, 92), (-62, 74), (-7, 74), (-7, 92)], glazed)
        p.box(-37, 75, 1, 9, 4, 3, IRON)
        if glazed:
            p.ink([(-49, 76, 1), (-42, 90, 1)], 1.3)
    if hinge:
        q.rod((-55, 92, 1), (-6, 92, 1), 1.55, ZINC)
        for x in [-52, -17]:
            q.disc(x, 92, 1, 2, 8, IRON, axis=X)


def latch(q, lock=True, handle=True):
    if lock:
        q.box(-55, 60, 1, 9, 10, 4, IRON, 3)
        q.box(-55, 60, 3, 5, 5, 3, SHADOW, 0.4)
    if handle:
        q.box(-55, 60, 4, 4, 4, 7, TIN, 0.35)
        q.pipe([(-55, 60, 3), (-55, 60, 8), (-40, 60, 8)], 1.88, TIN)
        q.ball(-55, 60, 6, 2.4, ZINC)


def pillar(q):
    q.box(1, 68, -3, 6, 108, 8, PAINT)
    for y in [32, 89]:
        q.disc(0, y, 2, 2, 14, IRON, axis=UP)


def doors(q):
    if "a" in q:
        door(q)
    if "b" in q:
        pillar(q)
    if "c" in q or "d" in q:
        latch(q, "c" in q, "d" in q)
    fold(q, 1.53 * (1 - cos(q.t)), "e" in q, "f" in q, "g" in q)
    if "h" in q:
        door(q, False, False)
    if "i" in q:
        rear_glass(q)


def side(q, s):
    return q.at((s * 64, 0, -9), np.diag([s, 1, 1]) @ X)


# Hand-set canvas line from the header, across the bows and down to the luggage curtain.
ridge = [
    (45, 114),
    (34, 119),
    (14, 124),
    (-13, 126),
    (-38, 125),
    (-59, 121),
    (-78, 113),
    (-88, 105),
    (-94, 100),
    (-133, 61),
    (-149, 43),
    (-160, 22),
]


def fabric(q):
    u = np.linspace(-1, 1, 30)
    rows = []
    for j, (z, y) in enumerate(ridge):
        width = 62 if j < 8 else 58
        dz = 1 if j < 8 else 0
        row = np.stack(
            (width * u, y + dz * (3 - 3 * u * u) + 0.38 * np.cos(u * 14 + j * 0.3), z - 0.8 * np.abs(u)),
            axis=1,
        )
        rows.append(row)
    # Cut the cloth around the actual oblong glazing aperture.
    for i in (8, 9):
        rows[i][:, 1:] = ridge[i][::-1]
    q.skin(rows[:9], ROOF, False)
    q.skin(rows[9:], ROOF, False)
    r = rear_plane(q)
    loop = np.array([[x, y, 0] for x, y in window_loop()])
    border = loop / np.max(abs(loop[:, :2]) / [58, 19.5 * 2**0.5], axis=1)[:, None]
    r.skin([loop, border], ROOF, True)
    for s in [0, -1]:
        q.pipe([r[s] for r in rows], 1.3, LEATHER)
        q.ink([r[s] + [0, 1.1, 0] for r in rows[1:7]], 0.45, STRIPE)
    for i in [2, 4, 6]:
        q.pipe(rows[i] + [0, 0.5, 0], 0.62, LEATHER)
    for x in [-52, 52]:
        q.pipe([(x, 102, -89), (x, 73, -121), (x, 27, -158)], 1.45, LEATHER)


def window_loop():
    # Include the four rays to the corners of the canvas panel.
    slope = 19.5 * 2**0.5 / 58
    corner = np.arctan(slope) + np.arcsin(24 * slope / (13 * (1 + slope * slope) ** 0.5))
    return [
        (s * (24 + 13 * cos(a)), s * 13 * sin(a))
        for s in (1, -1)
        for a in sorted([*np.linspace(-pi / 2, pi / 2, 19), -corner, corner])
    ]


def rear_plane(q):
    return q.at((0, 80.5, -113.5), rx(pi / 4) @ ry(pi))


def rear_frame(q, glass=True, frame=True):
    r = rear_plane(q)
    pts = window_loop()
    if frame:
        outline(r, pts, 0, 2.8, BLACK)
        outline(r, pts, 2.3, 0.75, ZINC)
    if glass:
        r.slab(pts, -0.8, 2, WINDOW)
        for x in (-22, -17):
            r.ink([(x, -10, 1.45), (x + 13, 10, 1.45)], 0.85)


def hood(q):
    if "a" in q:
        fabric(q)
    if "b" in q:
        for z, y in [(14, 124), (-38, 125)] if "a" in q else [(14, 124)]:
            q.pipe([(-65, y - 7, z), (-58, y, z), (0, y + 3, z), (58, y, z), (65, y - 7, z)], 2.5, ZINC)
            for x in (-64, 64):
                q.disc(x, y - 7, z, 3.5, 4, TIN)
    if "c" in q:
        q.box(0, 114, 45, 128, 6, 7, GREY)
        for x in (-60, 60):
            q.pipe([(x, 114, 45), (x, 113, 51), (x, 106, 51), (x, 105, 47)], 2, IRON)
    if "d" in q:
        q.disc(-62, 109, 44, 4, 124, BLACK, 2, axis=X)
    if "e" in q or "f" in q:
        rear_frame(q, "f" in q, "e" in q)
    for x in (46, -46) if "a" in q else (46,):
        if "g" in q:
            q.pipe([(x, 43, -150), (x, 22, -161), (x, 18, -161)], 2.9, CLOTH)
            q.disc(x, 16, -163, 5, 3, TIN, 3.4)
        if "h" in q:
            q.pipe([(x, 20, -157), (x, 16, -164), (x, 10, -162), (x, 11, -150), (x, 15, -149)], 1.6, BRASS)


def wing(q, rear):
    # Tapered wings rolled under at the outside edge.
    rows = []
    if rear:
        shape = [
            (-56, 10, 7),
            (-53, 22, 20),
            (-43, 33, 30),
            (-23, 43, 31),
            (-2, 45, 29),
            (17, 43, 31),
            (34, 37, 33),
            (48, 25, 24),
            (54, 14, 12),
        ]
    else:
        shape = [
            (-54, 12, 10),
            (-47, 30, 28),
            (-38, 43, 33),
            (-26, 50, 27),
            (-12, 53, 23),
            (2, 54, 21),
            (18, 52, 21),
            (29, 48, 26),
            (41, 41, 33),
            (50, 31, 30),
            (55, 18, 16),
            (56, 11, 9),
        ]
    for z, y, drop in shape:
        depth = z + (-111 if rear else 112)
        rows.append(
            [
                (54, y - 5, depth),
                (70, y, depth),
                (83, y, depth),
                (93, y - 3, depth),
                (98, y - drop * 0.47, depth),
                (99, y - drop, depth),
                (95, y - drop - 1, depth),
            ]
        )
    q.skin(rows, PAINT, False)
    for end in [rows[0], rows[-1]]:
        q.skin([end, [(p[0], 2, p[2]) for p in end]], IRON, False)
    q.pipe([a[5] for a in rows], 1.6, SHADOW)
    q.pipe([a[2] for a in rows], 0.89, LIGHT)
    q.ink([a[3] for a in rows[1:-1]], 0.7, WHITE)
    if rear:
        q.ink([(98, 26, -132), (99, 30, -120), (99, 29, -98)], 0.73, LIGHT)
    else:
        for z in [66, 73, 80]:
            q.rod((95, 22, z), (96, 29, z + 1), 1.5, SHADOW)


def frame(q):
    q.box(0, 15, -44, 129, 5, 200, IRON)
    for side_x in [-62, 62]:
        q.box(side_x, 8, -7, 9, 13, 129, PAINT)
        q.rod((side_x, 14, -69), (side_x, 14, 57), 1.5, LIGHT)
    q.box(0, 36, 56, 124, 46, 7, PAINT)
    q.box(0, 21, -149, 119, 13, 16, GREY)
    for x in (-46, 46):
        q.box(x, 9, -151, 7, 12, 20, IRON)
    q.rod((-73, 5, -160), (73, 5, -160), 4, IRON)
    q.box(0, 12, -157, 86, 7, 8, SHADOW)
    for s in [-1, 1]:
        p = side(q, s)
        p.slab(
            [
                (42, 117),
                (63, 113),
                (86, 100),
                (125, 57),
                (147, 25),
                (146, 15),
                (115, 18),
                (93, 42),
                (70, 50),
                (57, 108),
            ],
            -6,
            5,
            PAINT,
            (87, 73),
        )
        p.pipe(
            [
                (-67, 18, 0),
                (-67, 68, 0),
                (-52, 113, 0),
                (-39, 119, 0),
                (-1, 123, 0),
                (43, 119, 0),
                (72, 109, 0),
                (131, 45, 0),
            ],
            3,
            GREY,
        )
        p.box(-8, 15, -1, 117, 7, 9, IRON)
        p.rod((32, 15, -1), (73, 46, -1), 4, PAINT)
        p.ink([(77, 99, 0), (99, 75, 0), (126, 44, 0)], 0.8, LIGHT)
        p.pen(78, 55, 0, 19, 20)
    q.box(0, 111, 45, 127, 6, 5, PAINT)
    q.box(0, 70, 57, 128, 3, 8, PAINT)
    for x in (-58, 58):
        q.box(x, 64, 56, 10, 10, 7, PAINT)


def windscreen(q, rubber=True, glass=True):
    p = q.at((0, 91, 51), rx(-0.285))
    if rubber:
        outline(p, [(-60, -19), (60, -19), (60, 19), (-60, 19)], 0, 2.5, BLACK)
    if glass:
        p.box(0, 0, -1, 116, 36, 2, WINDSCREEN)
        for x, w in [(-47, 2.5), (-39, 0.9), (24, 1.7), (30, 0.6)]:
            p.ink([(x, -16, 0.6), (x + 19, 16, 0.6)], w)


def vent(q, screen=True, flap=True, screw=True, t=0):
    q = q.at((0, 65, 61))
    opening = 0.24 + 0.52 * (1 - cos(t))
    if screen:
        outline(q, [(-52, -5), (52, -5), (52, 5), (-52, 5)], 0, 1.4, IRON)
        for x in range(-50, 51, 4):
            for d in (-2, 2):
                q.rod((x - d, -5, 0), (x + d, 5, 0), 0.53, SHADOW)
    if flap:
        p = q.at((0, 5, 2), rx(-opening))
        p.box(0, -5, 1, 105, 10, 2.5, LIGHT)
        p.rod((-53, 0, 1), (53, 0, 1), 1.5, SHADOW)
    if screw:
        z = 2 + 6 * sin(opening)
        q.disc(39, 0, z - 21, 1.8, 21, BRASS)
        q.coil(39, 0, z - 17, 1.95, 14, 6, ZINC, 0.58)
        p = q.at((39, 0, z - 21), rz(tau * (1 - cos(t))))
        p.disc(0, 0, -3, 5, 5, BLACK)
        p.box(0, 0, -3, 9, 2, 1, TIN)


def upper_rail(q, mirror, visor):
    q = q.at((0, 46, 48.5), ry(pi))
    if mirror:
        q.box(0, 65, 5, 9, 3, 2, IRON)
        q.pipe([(0, 65, 6), (0, 64, 10), (0, 60, 12)], 1, IRON)
        p = q.at((0, 59, 13), ry(-0.22))
        p.box(0, 0, 0, 18, 8, 3, TIN, 1.4)
        p.box(0, 0, 1.5, 16, 6.5, 0.8, GLASS)
        p.ink([(-6, -2, 2), (-2, 2, 2)], 0.6, WHITE)
    if visor:
        q.box(-51, 65, 5, 9, 3, 2, IRON)
        q.rod((-53, 65, 5), (-53, 65, 10), 1.2, TIN)
        q.rod((-54, 65, 10), (-17, 65, 10), 1, IRON)
        p = q.at((-35, 65, 10), rx(-0.67))
        p.box(0, -6, 0, 36, 12, 1.1, ("756958", 0.08), 1)
        # Green service reminder on the back of the driver's card visor.
        p.box(0, -6.6, 0.61, 32, 8.6, 0.22, ("577157", 0.06))
        p.box(0, -6.6, 0.78, 30.7, 7.4, 0.18, ("9dc391", 0.06))
        for x in (-10, 0, 10):
            for y, w in [(-4.6, 7), (-6.6, 8), (-8.3, 6)]:
                p.box(x, y, 0.93, w, 0.58, 0.15, ("426048", 0.04))
        for x in (-14, 14):
            p.disc(x, -1.3, 0.6, 0.65, 0.45, ZINC)


def shell(q):
    if "a" in q:
        frame(q)
    if any(k in q for k in "bcd"):
        vent(q, "c" in q, "b" in q, "d" in q, q.t)
    if "e" in q or "f" in q:
        windscreen(q, "f" in q, "e" in q)
    upper_rail(q, "g" in q, "h" in q)
    if "i" in q:
        for s in [1, -1] if "a" in q else [1]:
            wing(q.at(rot=np.diag([s, 1, 1])), True)


body = [starter, lamps, speedometer, wipers, bench, doors, hood, shell]


def bonnet(q):
    # Converging corrugations follow the pressing all the way to the nose.
    sections = [
        (59, 64, 54),
        (70, 65, 54),
        (91, 65, 52),
        (119, 64, 48),
        (145, 61, 43),
        (155, 58, 40),
        (162, 52, 37),
        (165, 46, 35),
    ]

    def row(z, y, w, u):
        return np.stack((u * w, y + 4 * (1 - u**2) - 7 * u**8, z - 4 * u**4), axis=1)

    q.skin([row(z, y, w, np.linspace(-1, 1, 43)) for z, y, w in sections], PAINT, False)
    for u in np.linspace(-0.92, 0.92, 24):
        pts = np.array([row(z, y, w, np.array([u]))[0] for z, y, w in sections])
        q.pipe(pts, 0.89, LIGHT, 6)
    for s in [-1, 1]:
        q.skin(
            [[(s * w, y - 7, z - 4), (s * (w + 2), 39, z - 4), (s * w, 11, z - 4)] for z, y, w in sections],
            PAINT,
            False,
        )
        for j in range(8):
            q.rod((s * (54 - j * 0.55), 31, 70 + j * 4), (s * (55 - j * 0.55), 45, 70 + j * 4), 1.36, SHADOW)
        q.pipe([(s * 37, 46, 160), (s * 31, 9, 165), (s * 25, 7, 166)], 4, PAINT)
        q.ink([(s * 37, 48, 164), (s * 33, 19, 169), (s * 29, 11, 169)], 0.88, LIGHT)


def grille(q, mesh=True, oval=True, badge=True):
    if mesh:
        q.slab([(-35, 48), (-24, 8), (24, 8), (35, 48)], 162, 4, SHADOW)
        for i in range(-24, 25, 3):
            q.rod((i, 9, 167), (1.38 * i, 47, 167), 0.68, IRON)
        for i in range(11):
            q.rod((-23 - i, 9 + i * 3.8, 167), (23 + i, 9 + i * 3.8, 167), 0.49, ZINC)
        outline(q, [(-34, 48), (-24, 8), (24, 8), (34, 48)], 168, 1.6, TIN)
    if oval:
        a = np.linspace(0, tau, 49)
        q.pipe([(13 * cos(t), 34 + 16 * sin(t), 170) for t in a], 1.35, TIN)
    if badge:
        q.box(0, 34, 170, 4, 29, 2, SHADOW)
        for y in (29, 37):
            q.pipe([(-10, y - 2, 172), (0, y + 4, 172), (10, y - 2, 172)], 2, TIN)


def cheek(q):
    q.box(0, 6, 145, 137, 9, 13, SHADOW)
    for s in [-1, 1]:
        q.box(51 * s, 24, 130, 17, 35, 49, IRON)
        for z in [118, 125, 132, 139]:
            q.rod((60 * s, 16, z), (60 * s, 32, z + 4), 1.4, RUBBER)


def headlamps(q):
    lamps(q.at((0, 66.7, 130.28), s=0.52), "abcdefgh")


def nose(q):
    if "a" in q:
        bonnet(q)
    if any(k in q for k in "bcd"):
        grille(q, "b" in q, "c" in q, "d" in q)
    if "e" in q:
        q.disc(-54, 65, 60, 2.3, 108, IRON, 1, axis=X)
        for x in range(-49, 50, 9):
            q.disc(x, 65, 60, 3, 5, TIN, 1, axis=X)
    if "f" in q:
        bumper(q)
        plaque(q)
    if "a" in q:
        q.pipe([(51, 52, 73), (53, 20, 94), (54, 15, 119)], 1.9, IRON)
        q.bolt(52, 19, 94)
    if "g" in q:
        cheek(q)
    if "h" in q:
        for s in [-1, 1] if "g" in q else [1]:
            wing(q.at(rot=np.diag([s, 1, 1])), False)
    if "i" in q:
        headlamps(q)


def electrics(q):
    if "a" in q:
        # Bundle the conductors, then fan them out to distinct studs. The
        # lower red branch ends at the same post as the heavy starter lead.
        for j, m in enumerate((BRASS, BLACK, RED, ENAMEL)):
            y = 5 + j * 3
            start = (-79 + 10 * j, 31, 14)
            q.pipe(
                [
                    start,
                    (-65 + j * 9, 14 + 2 * j, 14),
                    (-30, y, 3),
                    (26, y, -4),
                    (60, y, 0),
                    (76, 10 + j * 2, 0),
                ],
                1.5,
                m,
            )
            q.disc(*start, 2.5, 1, BRASS, 1.2)
        q.pipe([(-32, 11, 3), (-44, -3, 4), (-51, -23.5, -3.5)], 1.7, RED)
        q.disc(-51, -24, -3.5, 4, 2, BRASS, 2, axis=UP)
        q.pipe([(74, 12, 0), (57, -10, 1), (57, -43, 3), (86, -67, 8)], 1.6, BLACK)
        for x, z in [(-29, 3), (52, -3)]:
            q.box(x, 9, z, 5, 14, 8, RUBBER)
        for x in (-6, 6, 27):
            q.rod((x, 10, -4), (x, 17, 3), 1.7, BRASS)
    if "b" in q:
        q.casting(-64, 44, 0, 43, 26, 22, SHADOW)
        for x in range(-79, -42, 10):
            q.bolt(x, 31, 13, 2, BRASS)
    if "e" in q:
        # The early horn is a diaphragm on a bracket (catalogue 446, p.66).
        horn = q.at((79, 64, 0))
        horn.box(18, 0, -9, 36, 10, 4, IRON)
        horn.bolt(32, 0, -7, 2)
        horn.disc(0, 0, -12, 19, 16, BLACK)
        horn.disc(0, 0, 4, 20, 3, IRON, 13)
        horn.ball(0, 0, 4, 13, SHADOW, 1, 0.4)
        horn.bolts(0, 0, 6, 16, 6, 1.6)
        horn.bolt(0, 0, 8, 2, BRASS)
        horn.bolt(0, -17, 6, 2, BRASS)
    if "f" in q:
        q.casting(79, 14, 0, 16, 15, 16, SHADOW)
        q.rod((83, 14, 0), (108, 24, 2), 2.5, IRON)
        q.box(109, 24, 2, 8, 8, 9, RUBBER)
        q.bolt(79, 20, 9, 2, BRASS)
    if q.has("ef"):
        q.pipe([(79, 20, 10), (71, 28, 13), (71, 40, 13), (79, 47, 9)], 1.8, RED)
    if "g" in q:
        q.box(96, -70, 8, 27, 15, 10, BLACK)
        q.ball(96, -68, 14, 12, RED, 0.52, 0.46)
        q.box(96, -76, 14, 22, 4, 3, CREAM)
    if "h" in q:
        install(q.at((-59, -42, 0), s=0.5), starter, "abcdefghi")


def switch_panel(q):
    if "e" in q:
        q.disc(0, 17, 8, 14, 12, IRON)
        q.disc(0, 17, 20, 11, 2, CREAM)
        q.strip(0, 13, 23, 10, 1, pi / 2, RED, 1)
        for t in np.linspace(0.43, 2.71, 9):
            q.at((0, 17, 22), rz(t)).box(9, 0, 0, 2, 1, 1, RUBBER)
    if "f" in q:
        q.disc(27, 17, 6, 8, 19, BRASS)
        q.disc(27, 17, 22, 6, 6, BLACK)
        q.box(28, 17, 32, 12, 4, 10, TIN)
        q.disc(28, 17, 37, 7, 3, ZINC, 4)
    if "h" in q:
        q.box(13, 16, 4, 66, 36, 9, ENAMEL)
        for x, r in [(0, 13), (27, 8)]:
            q.disc(x, 17, 8.5, r, 1, BLACK)
        for x in [-16, 42]:
            q.bolt(x, 3, 8, 2)
        q.ink([(-14, 32, 9), (33, 32, 9)], 0.61)


def heater(q):
    if "a" in q:
        q.at((-48, -16, -10), X).turn([(12, 0), (15, 1), (11, 12), (7, 18), (6, 18), (11, 0)], IRON)
    if "b" in q:
        q.pipe(
            [(-32, -16, -10), (-11, -16, -10), (-5, -17, -10), (0, -20, -10), (3, -24, -10), (3, -28, -10)],
            6.7,
            LEATHER,
        )
        for x in range(-32, -10, 3):
            q.disc(x, -16, -10, 7.5, 1, BRASS, 6, axis=X)
    if "c" in q:
        q.disc(3, -31, -10, 6.4, 2, TIN, axis=UP)
        q.rod((3, -30, -10), (21, -30, 1), 1.8, IRON)
        q.ball(21, -30, 1, 3, BLACK)
    if "d" in q:
        q.port(3, -37, -10, 9, 12, IRON, UP)
        q.box(3, -24, -18, 22, 4, 3, ENAMEL)
        q.box(3, -12, -19, 10, 24, 3, ENAMEL)


def fascia(q):
    # Leave room beside the air duct for the speedometer cable.
    heater(q.at((24, 0, 15)))
    if "i" in q:
        q.box(0, 0, 0, 121, 3, 25, IRON)
        q.box(0, 12, -9, 115, 23, 5, PAINT)
        q.rod((-60, 1, 13), (60, 1, 13), 1.5, TIN)
        q.rod((-58, 22, -6), (58, 22, -6), 1.4, LIGHT)
        q.box(0, 17, -6, 107, 5, 1, SHADOW)
        q.port(-51, 18.23, -8, 8, 7, SHADOW)
    if "g" in q:
        wipers(q.at((-28.56, 18.23, -10), s=0.22), "abcdefgh", installed=True)
    install(q.at((-15, 3, -5), s=0.43), switch_panel, q.keys)


def installed_wiring(q):
    # Lay out the same terminals and devices from the loose loom. Only
    # flexible leads change their paths as the branches reach their mounts.
    install(q.at((36, 43, 66), s=0.24), electrics, "b")
    install(q.at((18, 60, 61), ry(pi / 2), 0.48), electrics, "h")
    install(q.at((12, 55, 23), s=0.26), electrics, "f")
    install(q.at((-55, 23, 99), s=0.24), electrics, "e")
    install(q.at((91, 46, -155), ry(pi), 0.36), electrics, "g")
    q.pipe([(33, 60, 26), (37, 55, 51), (-34, 50, 73), (-36, 34, 101)], 1.25, RED)
    q.pipe(
        [
            (33, 58, 23),
            (28, 21, 47),
            (-50, 17, 26),
            (-54, 17, -129),
            (-54, 18, -145),
            (57, 20, -149),
            (57, 21, -158),
        ],
        1.2,
        BLACK,
    )
    for j, m in enumerate((BRASS, BLACK, RED, ENAMEL)):
        q.pipe(
            [
                (17 + 2.4 * j, 50, 69),
                (16 + j * 2.5, 43, 64),
                (10, 43 + j * 2, 59),
                (7, 43 + j * 2, 43),
                (32, 57 + j, 23),
            ],
            1.05,
            m,
        )
    q.pipe([(22, 47, 62), (16, 42, 65), (11, 46, 77), (16.32, 48.72, 85.48)], 1.3, RED)


def bumper(q):
    q.pipe([(-94, 3, 159), (-84, 3, 174), (-64, 3, 180), (64, 3, 180), (84, 3, 174), (94, 3, 159)], 4.2, GREY)
    for s in [-1, 1]:
        q.box(s * 49, 4, 162, 8, 7, 42, IRON)
        q.box(s * 52, 5, 180, 5, 17, 10, LIGHT)
    q.ink([(-80, 6, 176), (-64, 6, 182), (36, 6, 182)], 0.84, TIN)


def plaque(q):
    q.box(0, 4, 184, 65, 14, 3, RUBBER)
    # Seine, 1952. The letters are painted with a curved bowl and short crossbar.
    letters = {"5": "afgcd", "2": "abged", "7": "abc", "3": "abgcd"}
    lines = {
        "a": (0, 4, 4, 4),
        "b": (4, 4, 4, 0),
        "c": (4, 0, 4, -4),
        "d": (4, -4, 0, -4),
        "e": (0, -4, 0, 0),
        "f": (0, 4, 0, 0),
        "g": (0, 0, 4, 0),
    }
    for j, ch in enumerate("375 BF 75"):
        sign = q.at((j * 6.6 - 28.5, 4, 186))
        if ch == "B":
            sign.ink(
                [
                    (0, -4, 0),
                    (0, 4, 0),
                    (3, 4, 0),
                    (4, 3, 0),
                    (4, 1, 0),
                    (3, 0, 0),
                    (4, -1, 0),
                    (4, -3, 0),
                    (3, -4, 0),
                    (0, -4, 0),
                ],
                0.76,
            )
            sign.ink([(0, 0, 0), (3, 0, 0)], 0.71)
        if ch == "F":
            sign.ink([(0, -4, 0), (0, 4, 0), (4, 4, 0)], 0.78)
            sign.ink([(0, 0, 0), (3, 0, 0)], 0.71)
        for seg in letters.get(ch, ""):
            x, y, u, v = lines[seg]
            sign.ink([(x, y, 0), (u, v, 0)], 0.74)


def install(q, drawing, parts):
    assembly = Plate(parts)
    drawing(assembly)
    for mesh in assembly.data:
        q.add(mesh)


def car(q, driving=False):
    if "a" in q or driving:
        # The road draws its own rolling platform, with independent axle travel.
        install(q, power, "abcdeghi" if driving else "abcdefghi")
    if "b" in q:
        install(q, shell, "abcdefghi")
    if "c" in q:
        for z in [9, -60] if "b" in q else [9]:
            upholstered(q.at((0, 43, z)))
    if "d" in q:
        install(q, nose, "abcdefghi")
    if "e" in q:
        install(q.at((0, 46, 43), ry(pi)), fascia, "abcdefghi")
    if "f" in q:
        for s in [1, -1] if "b" in q else [1]:
            d = side(q, s)
            doors(Plate("abcdefghi", 0, d.data, d.rot, d.org))
    if "g" in q:
        roadwheel(q.at((0, 27.5, -111), UP), nuts=False)
    if "h" in q:
        if "b" in q:
            installed_wiring(q)
        else:
            install(q.at(s=0.36), electrics, "abefgh")
    if "i" in q:
        install(q, hood, "abcdefgh")


body.extend([nose, electrics, fascia, car])
