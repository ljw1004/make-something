"""The platform, linked suspension, solid wheels and brakes. Z points forwards."""

from math import cos, pi, sin, tau

import numpy as np
from metal import (
    BLACK,
    BRASS,
    COPPER,
    CREAM,
    ENAMEL,
    GREY,
    IRON,
    LEATHER,
    RED,
    RUBBER,
    SHADOW,
    TIN,
    UP,
    ZINC,
    Plate,
    X,
    eye,
    grid,
    polar,
    radial,
    rx,
    ry,
    rz,
)
from motor import clutch
from transmission import complete, front, rear, shafts, transaxle


def shock(q):
    # The can follows the wheel while the mass responds a quarter-cycle later.
    jump = 8 * sin(q.t)
    q = q.at((0, jump, 0))
    if "a" in q:
        q.disc(-39, 0, -15, 30, 6, LEATHER, 8)
        q.bolts(-39, 0, -9, 25, 8, 2)
    if "b" in q:
        q.disc(-39, 0, -8, 24, 5, ZINC, 6)
        q.disc(-39, 0, -4, 9, 13, BRASS, 4)
    if "c" in q:
        q.coil(-39, 0, -3, 12, 20, 5, TIN, 2)
    if "d" in q:
        q.disc(-39, 0, 16, 26, 7, ENAMEL, 6)
        for y in [-20, 20]:
            q.disc(-39, y, -8, 2, 26, TIN)
        q.bolt(-39, 0, 23, 6)
        q.bolts(-39, 0, 22, 21, 5, 2.5)
    if "e" in q:
        q.at((39, -44, 0), UP).turn([(0, 0), (20, 0), (20, 7), (0, 7)], ENAMEL)
        q.box(39, 0, -12, 32, 81, 12, ENAMEL)
        for x in [22, 56]:
            q.rod((x, -39, 0), (x, 43, 0), 3, ZINC)
    dy = -jump + 3 * (1 - cos(q.t)) if "h" in q else 0
    if "f" in q:
        q.coil(39, -37, 0, 11, 29 + dy, 6, BRASS, 1.8, UP)
    if "g" in q:
        q.disc(39, -9 + dy, 0, 14, 33, ZINC, axis=UP)
    if "h" in q:
        q.disc(39, 39, 0, 20, 7, IRON, axis=UP)
        q.at((39, 45, 0), UP).bolt(0, 0, 0, 5)


def dampers(q, swing=None):
    if "i" in q:
        # Keep the ball joints, swivels and studded hubs from the earlier bench.
        front(Plate(dict.fromkeys("abcdefghi"), 0, data=q.data, transform=q.rot, origin=q.org), swing)
    for j in range(2 if "i" in q else 1):
        if "i" in q:
            side = (-1) ** j
            m = q.at((115 * side, 0, 0), np.diag([side, 1, 1]) @ X, 0.77)
            a = Plate(
                {k: v for k, v in q.keys.items() if k in "abcd"},
                q.t,
                data=q.data,
                transform=m.rot,
                origin=m.org,
            )
            shock(a.at((39, 0, 0)))
            b = Plate(
                {k: v for k, v in q.keys.items() if k in "efgh"},
                q.t,
                data=q.data,
                transform=m.rot,
                origin=m.org,
            )
            # The can bolts to a short bracket on the moving arm.
            if swing:
                b = b.at(rot=X.T @ swing[side] @ X)
            t = b.at((-135, -12, -29))
            shock(t)
            if "e" in b:
                t.box(47, -24, 16, 22, 9, 30, IRON)
                t.bolt(47, -24, 31, 4)
        else:
            shock(q)


def pot(q):
    if "f" in q:
        a = np.linspace(-2.09, 2.09, 39)
        q.at(rot=X).skin(
            [radial(r, a, x) for x, r in [(-80, 20), (-80, 24), (80, 24), (80, 20), (-80, 20)]],
            ENAMEL,
            False,
            False,
        )
        for x in [-80, 76]:
            q.disc(x, 0, 0, 25, 5, IRON, 17, axis=X)
        q.ink([(-75, 17, 12), (34, 17, 12), (68, 17, 12)], 1)
    for j, s in enumerate([-1, 1]):
        if j and "f" not in q:
            break
        p = q.at((9 * j, 0, 0), ry(pi) if s < 0 else eye)
        # Each tie takes its turn, starting and ending at the still pose.
        stroke = max(0.0, sin(q.t) * (-1) ** j) ** 2
        x = 6 + (18 * stroke if q.has("gh") else 0)
        if "a" in q:
            p.disc(x, 0, 0, 4, 129, ZINC, axis=X)
            p.coil(x + 108, 0, 0, 4, 17, 6, IRON, 0.68, X)
            if j:
                p.disc(x + 93, 0, 0, 6, 10, BRASS, axis=X)
        if "b" in q:
            p.disc(x, 0, 0, 19, 6, BRASS, 4, axis=X)
            p.disc(x - 4, 0, 0, 9, 5, TIN, 4, 6, X)
        if "c" in q:
            p.coil(x + 5, 0, 0, 14, 72 - x - 9 * j, 9 if j else 12, ZINC, 2.6, X)
        if "h" in q:
            p.disc(x + 121, 0, 0, 8, 12, IRON, 4, 6, X)
            p.disc(x + 140, 0, -6, 10, 12, ENAMEL, 5)
        if "g" in q:
            p.disc(78 - 9 * j, 0, 0, 15, 13, SHADOW, 5, axis=X)


def roadwheel(q, tyre=True, rim=True, nuts=True, spin=0):
    p = q.at(rot=rz(spin))
    if tyre:
        q.turn(
            [
                (20, -8),
                (21, -10),
                (28, -10),
                (33, -8),
                (35, -5),
                (35, 5),
                (33, 8),
                (29, 10),
                (20, 9),
                (20, -8),
            ],
            BLACK,
        )
        for z in [-5, -1, 3]:
            q.disc(0, 0, z, 35.4, 1.3, RUBBER, 34)
        for a in grid(36) + spin:
            q.at(rot=rz(a)).box(34, 0, 0, 2.8, 3.5, 14, RUBBER, 0.6)
        q.disc(0, 0, 9, 25, 1, IRON, 24)
    if rim:
        p.turn(
            [
                (5, -2),
                (17, -6),
                (18, -9),
                (22, -9),
                (22, 10),
                (20, 11),
                (18, 8),
                (16, 1),
                (11, 6),
                (5, 6),
                (5, -2),
            ],
            GREY,
        )
        p.disc(0, 0, 10, 22, 1, TIN, 21)
        p.disc(0, 0, 4, 7, 5, IRON, 4)
        # The valve comes through the well. Its insert remains visible
        # from the outside once the rim closes the view into the tyre.
        if tyre:
            p.port(0, 17, 2, 1.9, 9, IRON)
            p.disc(0, 17, 11, 2.1, 3, BRASS, 0, 6)
        for a in grid(3) + 0.4:
            p.disc(*polar(0, 0, 10, a, 4), 2.5, 3, SHADOW, 1.2, 16)
            if nuts:
                p.bolt(*polar(0, 0, 10, a, 7), 2.2, TIN)
    if tyre:
        q.ink([polar(0, 0, 29, a, 10) for a in np.linspace(1.4, 2.3, 14)], 0.32, ZINC)


def deck(q, cut=False):
    if cut:
        q.box(0, 6, -5, 92, 8, 98, SHADOW)
        q.box(0, 6, -110, 92, 8, 24, SHADOW)
    else:
        q.box(0, 6, -11, 114, 8, 221, SHADOW)
    for s in [-1, 1]:
        q.box(48 * s, 1, 0, 11, 15, 289, IRON)
        q.box(59 * s, 9, -14, 11, 3, 92 if cut else 178, ZINC)
        for z in [-43, -3, 26] if cut else range(-83, 90, 40):
            q.bolt(56 * s, 9, z, 2)
    for z in [-92, -33, 18, 93] if cut else [-83, -33, 18, 83]:
        q.box(0, 10, z, 117, 4, 7, IRON)
    for x in range(-34, 40, 10):
        q.box(x, 10, -5, 4, 2, 93 if cut else 153, IRON)


def axle(q, front=True, lift=None):
    # Locate each assembly by its actual wheel mounting face. Retain every
    # part of the bench section, down to the steering sockets and studs.
    sign = 1 if front else -1
    radius, drop, reach = (162, 11, 77) if front else (147, 13, 85)
    scale = 83 / radius
    seat = (0, -7 + drop * scale, sign * (112 - reach * scale))
    a = q.at(seat, s=scale)
    swing = {}
    if lift:
        for side in (-1, 1):
            rise = lift[83 * side] - q.org[1] - q.rot[1, 2] * sign * 112
            # Each rigid arm swings around the transverse tube.
            theta = np.arcsin((rise / scale - drop) / np.hypot(reach, drop)) + np.arctan(drop / reach)
            swing[side] = rx(-sign * theta)
    if front:
        dampers(Plate(dict.fromkeys("abcdefghi"), 0, a.data, a.rot, a.org), swing)
    else:
        rear(Plate("abcdefgh", 0, a.data, a.rot, a.org), swing)
        if "f" in q:
            # The set of dampers supplies the rear pair too. Fit the copies
            # only when both axles are present, in either order.
            for side in (-1, 1):
                end = a.at((side * 111, 0, 0), np.diag([side, 1, 1]) @ X, 0.68)
                shock(Plate("abcd", 0, end.data, end.rot, end.org).at((39, 0, 0)))
                can = Plate("efgh", 0, end.data, end.rot, end.org)
                if swing:
                    can = can.at(rot=X.T @ swing[side] @ X)
                shock(can.at((76, -14, -20)))


def platform(q, lift=None):
    # The bench tests one end at a time. On the road each wheel supplies
    # its actual displacement relative to the sprung body.
    if lift is None and q.has("abcdefgh") and q.t:
        lift = {(x, s): 19 * max(0, s * sin(q.t)) ** 2 for s in (-1, 1) for x in (-83, 83)}
    if "a" in q:
        deck(q, cut=True)
    if "b" in q:
        for x in [48, -48] if "a" in q else [48]:
            q.box(x, 14, 126, 18, 10, 25, ENAMEL)
            q.disc(x, 18, 126, 8, 6, BLACK, axis=UP)
            q.at((x, 24, 126), UP).bolt(0, 0, 0)
    if "c" in q:
        q.box(0, 15, 47, 96, 9, 13, IRON)
        q.box(0, 22, 47, 32, 9, 14, RUBBER)
    if "f" in q:
        axle(q, True, {x: lift[x, 1] for x in (-83, 83)} if lift is not None else None)
    if "g" in q:
        axle(q, False, {x: lift[x, -1] for x in (-83, 83)} if lift is not None else None)
    for j in range(2 if "a" in q else 1):
        p = q.at((70 * (-1) ** j, 0, 0))

        def stroke(sign, side=j):
            if lift is None:
                return 0
            return lift[83 * (-1) ** side, sign] - q.org[1] - q.rot[1, 2] * sign * 112

        # The case can yield towards the pulling arm against its buffers.
        # Exaggerate this short travel while leaving the abutments fixed.
        give = 4.8 * np.tanh((stroke(1) - stroke(-1)) / 14)
        if "d" in q:
            p.disc(0, 0, -39 + give, 11, 78, ENAMEL, 2)
            for z in [-35, 33]:
                p.disc(0, 0, z + give, 12, 3, IRON, 10)
            for s in (-1, 1):
                p.rod((0, 0, s * 31 + give), (0, stroke(s) * 0.55, s * 94), 2.4, ZINC)
            p.disc(0, 0, -38 + give, 13, 3, IRON)
            for z in [-94, 94]:
                p.disc(-4, stroke(np.sign(z)) * 0.55, z, 5, 9, IRON, 2, axis=X)
        if "e" in q:
            for z, length in [(-49, 10), (39, 17)] if "d" in q else [(39, 17)]:
                p.coil(0, 0, z if z < 0 else z + give, 9, length + (give if z < 0 else -give), 4, BRASS, 2)
                if "a" in q:
                    end = -50 if z < 0 else 57
                    p.disc(0, 0, end, 12, 3, IRON, 3)
                    p.box(-10 * (-1) ** j, 0, end, 21, 6, 4, IRON)
        if "h" in q:
            for z in [-94, 94] if "d" in q else [94]:
                pin = p.at((0, stroke(np.sign(z)) * 0.55, z), X)
                pin.slab([(-3, -2), (3, -2), (0, 3)], -14, 30, TIN)
                for end in (-14, 13):
                    pin.disc(0, 0, end, 3.8, 3, IRON, 1)


def rolling(q, spin=0):
    platform(Plate(dict.fromkeys("abcdefgh"), q.t, data=q.data, transform=q.rot, origin=q.org))
    # The transport bracket and folded jack stay on the rolling chassis.
    jack(q, True)
    for x in [-83, 83]:
        for z in [-112, 112]:
            roadwheel(q.at((x, -7, z), ry(pi / 2 if x > 0 else -pi / 2)), spin=spin * (1 if x > 0 else -1))


def wheels(q):
    if "i" in q:
        platform(Plate(dict.fromkeys("abcdefgh"), q.t, data=q.data, transform=q.rot, origin=q.org))
    if "a" in q:
        if "c" not in q:
            q.turn([(26 + 6 * cos(t), 6 * sin(t)) for t in np.linspace(0, tau, 18)], RUBBER)
        if "c" in q and "d" not in q:
            q.disc(0, 0, -3, 22, 7, RUBBER, 17)
        if "d" not in q:
            q.port(0, 22, 0, 3.1, 8, IRON, rx(pi / 2))
    if "b" in q and "d" not in q:
        q.disc(0, 4, 0, 1.85, 14, TIN, axis=UP)
        q.disc(0, 6, 0, 3.5, 7, BRASS, 0, 6, UP)
        q.disc(0, 4, 0, 2.3, 2, IRON, axis=UP)
    if "c" in q or "d" in q:
        for x, z in [(x, z) for x in [-83, 83] for z in [-112, 112]] if "i" in q else [(0, 0)]:
            p = q.at((x, -7, z), ry(pi / 2 if x > 0 else -pi / 2)) if x else q
            roadwheel(p, "c" in q, "d" in q, "e" in q)
    if "e" in q and "i" not in q:
        q.disc(0, 0, 0, 6, 6, TIN, 3, 6)
    jack(q)


def jack(q, complete=False):
    stowed = complete or "i" in q
    j = q.at((46, 22, -111), rx(-pi / 2), 0.53) if stowed else q
    if stowed and (complete or "f" in q):
        q.box(46, 14, -111, 15, 7, 46, IRON)
    if complete or "f" in q:
        j.box(0, -41, 0, 32, 6, 24, IRON)
        j.box(0, -9, 0, 13, 62, 16, ENAMEL)
        j.box(9, 13, 0, 24, 8, 17, IRON)
    if complete or "g" in q:
        j.disc(0, 16, 0, 4, 32, ZINC, axis=UP)
        j.coil(0, 22, 0, 4, 22, 8, IRON, 0.9, UP)
        j.disc(0, 46, -5, 7, 10, IRON, 3)
    if complete or "h" in q:
        j.pipe([(0, 46, -7), (0, 46, 16), (23, 46, 16), (23, 46, 31)], 2.5, ZINC)
        j.disc(23, 46, 30, 5, 12, IRON, 3, 6)


def pedals(q):
    q = q.at(rot=ry(1.32))
    t = (1 - cos(q.t)) / 2
    angle = -0.43 * t
    travel = -24 * sin(angle)
    if "a" in q:
        q.box(-30, 0, -9, 58, 26, 10, ENAMEL)
        for x in [-54, -6]:
            q.port(x, 0, 0, 10, 6, IRON, X)
    if "b" in q:
        q.disc(-62, 0, 0, 5, 65, TIN, axis=X)
    for k, x, z in [("c", -15, 6), ("d", -44, -4)]:
        if k not in q:
            continue
        u = q.at((x, 0, 0), rx(angle if k == "c" else 0.11))
        u.disc(-7, 0, 0, 9, 14, IRON, 5, axis=X)
        u.pipe([(0, 0, 0), (0, 46, 8), (z, 65, 20)], 4, IRON)
        u.disc(z, 65, 17, 12, 6, RUBBER)
        u.disc(z, 65, 22, 10, 2, BLACK, 7)
        if k == "d":
            u.disc(-3, 24, 4, 5, 6, IRON, 2, axis=X)
        if k == "c":
            u.rod((0, 0, 0), (0, -24, 0), 4, IRON)
    p = q.at((-15, -22, 17), ry(-pi / 2))
    if "e" in q:
        # Section the near half of the bore. Keep the cut faces, including
        # the two ports either side of the resting cup (x=31 to 35).
        arc = np.linspace(0, pi, 33)
        p.skin([np.column_stack((np.full_like(arc, x), r*np.cos(arc), -r*np.sin(arc)))
                for x, r in [(4, 10), (73, 10), (73, 15), (4, 15), (4, 10)]], ENAMEL, False)
        p.box(38, -12.5, 0, 68, 5, 3, IRON, 0.25)
        for a, b in [(4, 24), (29, 36), (38, 73)]:
            p.box((a+b)/2, 12.5, 0, b-a, 5, 3, IRON, 0.25)
        for x in (21, 41):
            p.box(x, 17, -1.8, 6, 6, 6, IRON, 0.5)
        p.box(31, 17, -5, 17, 6, 3, ENAMEL)
        p.disc(0, 0, 0, 15, 7, IRON, 10, axis=X)
        p.disc(70, 0, 0, 15, 10, IRON, 3, axis=X)
        p.disc(79, 0, 0, 7, 5, BRASS, 2.4, 6, X)
        if "a" in q:
            q.box(-7, -7, 9, 6, 14, 24, ENAMEL)
    if "f" in q:
        p.coil(36.4 + travel, 0, 0, 7, 32.2 - travel, 8, TIN, 1.4, X)
    if "g" in q:
        p.rod((-17 + travel, 22 - 24 * cos(angle), 0), (7 + travel, 0, 0), 3.5, BRASS)
        p.disc(6 + travel, 0, 0, 9, 30, ZINC, axis=X)
        p.disc(31 + travel, 0, 0, 10, 4, RUBBER, axis=X)
    if q.has("eh"):
        # Show the fluid in section from the brass union to the bore.
        fluid = ("eca335", 0.18)
        p.box(31, 17.5, 0, 14, 5, 1.7, fluid, 0.18)
        for x, width in [(26.5, 5), (37, 2)]:
            p.box(x, 12.5, 0, width, 5, 1.7, fluid, 0.1)
    if "h" in q:
        p.disc(31, 20, 0, 12, 4, BRASS, 6, 6, UP)
        p.disc(31, 24, 0, 8, 4, ZINC, 5, axis=UP)
        p.disc(31, 27, 0, 15, 32, CREAM, axis=UP)
        p.disc(31, 58, 0, 16, 6, RED, axis=UP)
    if "i" in q:
        p.pipe([(78, 0, 0), (96, 0, 0), (96, 25, 0), (104, 45, 15)], 2.4, COPPER)
        p.pipe([(96, 15, 0), (110, 19, -14), (110, 21, -41)], 2.4, COPPER)
        p.ball(96, 15, 0, 5, BRASS)


def parking(q):
    if "a" in q:
        q.box(-22, 7, 0, 100, 11, 13, IRON)
        for x in range(-49, 15, 8):
            q.slab([(x, 12), (x + 6, 12), (x + 6, 19)], -5, 10, TIN)
        q.ink([(-63, 9, 7), (-47, 9, 7), (14, 9, 7)], 0.7)
    if "b" in q:
        # A spring catch sits in a fixed guide over the notched pull.
        q.box(-26, 15, -9, 43, 32, 5, ENAMEL)
        q.box(-26, 0, -2, 43, 5, 19, ENAMEL)
        q.slab([(-43, 15), (-42, 26), (-18, 33), (-10, 29), (-15, 21), (-36, 22)], -4, 9, BRASS, (-25, 26))
        q.disc(-18, 26, -10, 4, 18, IRON)
        q.bolt(-18, 26, 5, 4)
        q.ink([(-39, 25, 6), (-25, 29, 6)], 0.7)
    if "c" in q:
        q.pipe([(-16, 26, 0), (-18, 39, 0), (-29, 43, 0), (-39, 38, 0), (-39, 25, 0)], 2.3, TIN)
    if "d" in q:
        q.pipe([(-67, 7, 0), (-78, 7, 0), (-85, 1, 0), (-85, -29, 0)], 5, ENAMEL)
        q.disc(-85, -31, 0, 6, 30, RUBBER, axis=UP)
    if "e" in q:
        q.rod((25, 7, 0), (38, -42, 0), 5, IRON)
        q.bolt(25, 7, 6, 5, BRASS)
        q.disc(38, -42, -10, 9, 22, ENAMEL, 4)
        q.rod((32, -25, 0), (44, -32, 0), 6, IRON)
        for x, y in [(32, -24), (44, -32)]:
            q.disc(x, y, -5, 7, 11, IRON, 3)
            q.bolt(x, y, 6, 3, TIN)
    for s in [-1, 1] if "e" in q else [1]:
        z = q.at((38 - s * 6, -28 + s * 4, 0))
        if "f" in q:
            z.pipe([(0, 0, 4), (15, 10 * s, 4), (33, 25 * s, 4), (51, 35 * s, 4), (64, 35 * s, 4)], 1.8, TIN)
            z.pipe([(15, 10 * s, 4), (24, 17 * s, 4), (35, 27 * s, 4), (51, 35 * s, 4)], 3.4, RUBBER)
            for x, y in [(12, 8 * s), (48, 34 * s)]:
                z.disc(x, y, 4, 4.5, 6, COPPER, axis=X)
            z.disc(0, 0, 1, 5, 6, ZINC, 2.5)
            z.disc(64, 35 * s, 2, 5, 5, ZINC, 2.5)
        if "g" in q:
            z.strip(64, 35 * s, 4, 40, 8, -s * 1.12, BRASS)
            z.disc(75, 12 * s, -2, 8, 11, BRASS, 3)
            z.bolt(64, 35 * s, 8)
            z.disc(81, -1 * s, 1, 5, 7, BRASS, 2.4)
        if "h" in q:
            z.box(91, 12 * s, 6, 36, 8, 7, ENAMEL)
            for side in [-1, 1]:
                z.box(109, 12 * s + 4 * side, 6, 11, 3, 7, IRON)
            z.bolt(75, 12 * s, 10, 4)


# Keep the installed shafts on the clutch axis. In the gearbox view the
# input is 18 above the reference line, the differential 23 below it.
BOX_SCALE = 0.42
BOX_Z = 62
BOX_Y = 25 - (8.95 + 18 * 0.65) * BOX_SCALE
DRUM_Y = BOX_Y - 6 * BOX_SCALE
DRUM_Z = BOX_Z + 71 * BOX_SCALE


def fitted_drive(q):
    p = q.at((0, BOX_Y, BOX_Z), s=BOX_SCALE)
    transaxle(p)
    # Restore the span omitted on the bench. A slim journal passes over
    # the cage and through the release ring to the splined clutch centre.
    tip = BOX_Z + (93 * 0.65 - 4.4) * BOX_SCALE
    q.disc(0, 25, tip - 0.4, 1.45, 117 - tip + 0.4, IRON)
    for angle in grid(8) + pi / 8:
        q.at((0, 25, 112), rz(angle)).box(1.53, 0, 2.4, 0.5, 0.64, 4.8, TIN)
    # A cutaway bell mouth with two ribs back to the sides of the case.
    arc = np.linspace(-0.35, pi + 0.35, 42)
    bell = q.at((0, 25, 92))
    bell.skin([radial(r, arc, z) for r, z in [(14, 0), (21, 0), (21, 6), (14, 6), (14, 0)]],
              IRON, False)
    for side in (-1, 1):
        # Use the same drum, crosses and forks as on the drive-shaft
        # bench. Keep the end forks parallel to the two wheel axes.
        q.rod((side * 18, 26, 94), (side * 15 + 3, 26, 74), 2, IRON)
        mirror = np.diag([side, 1, 1])
        complete(q.at((0, DRUM_Y, DRUM_Z), mirror, BOX_SCALE), shafts, "h")
        inner = np.array([107 * BOX_SCALE, DRUM_Y, DRUM_Z])
        outer = np.array([66, -7, 112])
        v = outer - inner
        reach = np.linalg.norm(v)
        slope = ry(-np.arctan2(v[2], v[0])) @ rz(np.arcsin(v[1] / reach))
        complete(q.at(mirror @ inner, mirror, BOX_SCALE), shafts, "abc")
        complete(q.at(mirror @ inner, mirror @ slope, reach / 115), shafts, "deg")
        complete(q.at(mirror @ outer, mirror @ slope, reach / 115), shafts, "c")
        complete(q.at(mirror @ outer, mirror, 0.36), shafts, "abd")
        q.disc(side * 78, -7, 112, 2.2, 5, ZINC, axis=ry(side * pi / 2))


def fitted_handbrake(q):
    # Rotate the complete pull and relay into the car. The forked shoe
    # spreaders move apart to the two drums, retaining their cable eyes.
    base = np.array([-10, 52, 38])
    scale = 0.48
    facing = ry(-pi / 2) @ np.diag([1, 1, -1])
    complete(q.at(base, facing, scale), parking, "abcde")
    for side in (-1, 1):
        seat = np.array([side * 70 * BOX_SCALE, DRUM_Y, DRUM_Z])
        # The local expander is centred on its shoe-lever pivot.
        pivot = np.array([107, -12, 0])
        local = ry(-side * pi / 2)
        start = base + scale * (facing @ [38 - side * 6, -28 + side * 4, 4])
        end = seat + 0.31 * (local @ (np.array([96, 11, 4]) - pivot))
        complete(q.at(seat - 0.31 * (local @ pivot), local, 0.31), parking, "gh")
        path = [start, (side * 24, 38, 61), (side * 34, 34, 68), end]
        q.pipe(path, 1.1, TIN)
        q.pipe(path[1:3], 2.1, RUBBER)
        for point in path[1:3]:
            q.ball(*point, 2.4, COPPER)


def power(q):
    if "f" in q:
        rolling(q)
    if "d" in q:
        fitted_drive(q)
    if "e" in q:
        # Turn the complete engine round, bringing the clutch thrust face
        # to the graphite ring at z=100. Retain every fitted component.
        p = q.at((0, 25, 132.24), ry(pi), 0.26)
        engine = Plate("abcdefghi")
        clutch(engine)
        p.add(np.vstack(engine.data))
    if "a" in q:
        q.pipe([(47, 32, 98), (22, 30, 98), (10, 25, 98)], 3, IRON)
        q.bolt(47, 32, 99)
        q.bolt(22, 30, 99)
        for side in (-1, 1):
            q.pipe([(10, 25, 98), (7, 25 + side * 9, 98), (0, 25 + side * 9, 98)], 2.7, ZINC)
    if "b" in q:
        q.disc(0, 25, 96, 9, 4, BLACK, 4)
    # Undo the inspection angle and face the pedal pads towards the
    # driver. The brake pipes and reservoir stay on the same cylinder.
    bracket = np.array([25, 23, 13])
    pedal_scale = 0.43
    across = np.diag([-1, 1, 1])
    if "c" in q:
        eye = bracket + pedal_scale * (across @ (rx(0.11) @ [-44, 24, 4]))
        q.pipe([(47, 32, 98), (53, 36, 89), (50, 40, 67), eye], 2, RUBBER)
        q.disc(47, 32, 96, 4, 6, BRASS, 2)
    if "g" in q:
        complete(q.at(bracket, across @ ry(-1.32), pedal_scale), pedals, "abcdefghi")
    if "i" in q:
        q.rod(bracket, (16, 41, 15), 1.65, ZINC)
        q.box(16, 41, 15, 7, 16, 3.3, BLACK)
    if "h" in q:
        fitted_handbrake(q)


running = [dampers, pot, platform, wheels, pedals, parking, power]
