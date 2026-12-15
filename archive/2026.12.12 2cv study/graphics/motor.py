"""Flat twin. Open the near faces and follow the crank through the timing pair."""

from collections import Counter
from math import atan2, cos, pi, sin, sqrt, tau

import numpy as np
from lubrication import passages
from metal import (
    BLACK,
    BRASS,
    COPPER,
    CREAM,
    ENAMEL,
    IRON,
    LEATHER,
    RED,
    RUBBER,
    SHADOW,
    SPARK,
    TIN,
    UP,
    ZINC,
    X,
    grid,
    model,
    polar,
    radial,
    rx,
    ry,
    rz,
)


def piston(q, ring=True, pin=True):
    h = q.at(rot=X)
    h.turn([(12, -16), (17, -16), (17, 6), (15, 7), (15, 10), (17, 11), (17, 15), (15, 16), (0, 16)], ZINC)
    # The oil scraper and lower compression ring are already on the skirt.
    for x, width in [(-12, 3), (4, 1.6)]:
        h.disc(0, 0, x, 17.35, width, IRON, 16)
    q.disc(0, 0, 13, 7, 4, SHADOW, 4)
    q.disc(0, 0, 16.8, 4, 0.2, BLACK)
    q.ink([(11, 9, 14), (14, 6, 16), (14, -5, 16)], 0.65)
    q.pen(-15, -8, 15, 5, 7)
    if ring:
        h.disc(0, 0, 7, 17.7, 3, BRASS, 14.9)
    if pin:
        q.disc(0, 0, -19, 4.7, 39, ZINC, 2)


def cylinder(q):
    # The front quarter of each barrel is cut away on the moving plate.
    a = np.linspace(-2.08, 2.08, 48)
    for x in range(49, 113, 6):
        r = 26 if x < 109 else 29
        band = q.at((x, 0, 0), X)
        band.skin(
            [radial(rr, a, z) for rr, z in [(18, 0), (r, 0), (r, 2), (20, 2), (20, 6), (18, 6), (18, 0)]],
            IRON,
            False,
            False,
        )
        for j in (0, -1):
            band.skin([[radial(rr, a, z)[j] for rr in (18, r)] for z in [0, 2]], TIN, False)
    for y in (-22, 22):
        q.rod((46, y, 12), (115, y, 12), 1.4, BRASS)


def case(q):
    q.casting(0, -6, -24, 88, 81, 23, IRON)
    q.disc(0, 0, -15, 24, 10, SHADOW, 9)
    q.box(0, -49, -4, 78, 13, 49, ENAMEL)
    for s in (1, -1):
        q.box(s * 41, -31, -2, 10, 31, 48, ZINC)
        q.bolt(s * 40, -32, 23)
        q.rod((s * 40, 8, -19), (s * 24, 33, -18), 6, ZINC)
    for x in range(-30, 31, 10):
        q.box(x, -57, -5, 4, 6, 42, ZINC)


def boxer(q):
    t = q.t
    if "d" in q:
        case(q)
    if "c" in q:
        q.disc(0, 0, -23, 8, 43, IRON)
        for z in [-11, 11]:
            q.disc(0, 0, z, 17, 5, ZINC, 6)
    for j, s in enumerate([1, -1]):
        if j and "c" not in q:
            break
        x, y = 15 * cos(t), 15 * sin(t)
        wrist = x + sqrt(72**2 - y**2)
        side = q.at((0, 0, -j * 13 + 6), rz(j * pi))
        if "c" in q:
            side.strip(0, 0, -5, 16, 18, t, IRON, 10)
            side.disc(x, y, -6, 11, 12, BRASS, 5)
            side.strip(x, y, 0, 72, 10, atan2(-y, wrist - x), TIN, 7)
            side.disc(wrist, 0, -5, 8, 11, BRASS, 4)
            side.disc(x, y, 4, 5, 4, ZINC, 2)
        pos = side.at((wrist, 0, 0))
        if q.keys["a"] > j:
            piston(pos, q.keys["b"] > j, q.keys["e"] > j)
        elif "c" not in q:
            if "b" in q:
                pos.disc(7, 0, 0, 17.7, 3, BRASS, 14.9, axis=X)
            if "e" in q:
                pos.disc(0, 0, -19, 4.7, 39, ZINC, 2)
        if q.keys["f"] > j:
            cylinder(side)


def head(q):
    if "a" in q:
        q.casting(0, -16, -20, 85, 47, 25, IRON)
        for y in range(-34, 4, 6):
            q.box(0, y, -6, 96, 3, 26, ZINC)
        q.port(0, -14, -5, 12, 20, ENAMEL)
        for s in [-1, 1]:
            # Section the head around each guide, keeping the seating faces.
            q.box(s * 18, -36, 5, 24, 8, 26, IRON)
            q.disc(s * 18, -42, 9, 10, 4, SHADOW, 5, axis=UP)
            q.box(s * 18, 1, 5, 20, 7, 26, IRON)
            q.disc(s * 18, 4, 9, 10, 3, ZINC, 3, axis=UP)
            for y in (-28, -4):
                q.box(s * 43, y, 6, 10, 7, 20, IRON)
                q.disc(s * 43, y - 5, 14, 5, 10, IRON, 2.7, axis=UP)
            q.box(s * 34, 16, -7, 9, 38, 17, IRON)
            q.bolt(s * 34, 32, 2)
    if "h" in q:
        q.box(0, 51, -9, 100, 10, 38, ENAMEL, 6)
        for s in [-1, 1]:
            q.box(47 * s, 30, -9, 5, 39, 34, ENAMEL)
        q.ink([(-43, 54, 10), (14, 54, 10), (38, 53, 10)], 0.65)
        q.bolt(0, 50, 10)
    for j, s in enumerate([-1, 1]):
        x = s * 18
        dy = 7.5 * max(0, s * sin(q.t)) ** 3
        if "bc"[j] in q:
            q.disc(x, -44 - dy, 9, 10 - j * 2, 4, TIN, axis=UP)
            q.disc(x, -41 - dy, 9, 2.7, 75, ZINC, axis=UP)
        if j and "a" not in q:
            continue
        if "d" in q:
            q.coil(x, 6, 9, 8, 23 - dy, 5, BRASS, 1.5, UP)
            q.disc(x, 29 - dy, 9, 10, 3, IRON, axis=UP)
        lever = q.at((s * 30, 34, 10), rz(s * atan2(dy, 12)))
        if "e" in q:
            lever.box(0, 0, 0, 33, 7, 9, ENAMEL)
            lever.disc(0, 0, -6, 7, 13, IRON, 3)
            lever.ball(s * 14, 0, 0, 4, BRASS)
        if "f" in q:
            q.disc(s * 30, 34, -21, 3.6, 41, TIN, 1)
        if "g" in q:
            q.disc(s * 43, -38 + dy, 14, 2.6, 71, ZINC, axis=UP)
            q.disc(s * 43, -43 + dy, 14, 6, 15, SHADOW, axis=UP)


def engine(q):
    # The timing end faces us on the first plate. The other end carries
    # the crank flange in plain view when the whole engine is turned round.
    q.casting(0, -5, 0, 94, 96, 40, IRON)
    q.box(0, -55, 0, 94, 17, 40, SHADOW)
    for x in range(-36, 37, 9):
        q.box(x, -65, 0, 4, 6, 36, ZINC)
    q.disc(0, 0, 20, 31, 4, ENAMEL, 8)
    q.bolts(0, 0, 24, 25, 6, 2.5)
    q.disc(0, 0, 20, 7, 14, TIN, 3)
    rear = q.at(rot=ry(pi))
    rear.disc(0, 0, 19, 10, 40, ZINC, 4)
    rear.disc(0, 0, 37, 25, 8, IRON, 10)
    rear.bolts(0, 0, 44, 19, 6, 2.5)
    for s in [-1, 1]:
        side = q.at(rot=ry(0 if s == 1 else pi))
        side.disc(40, 0, 0, 25, 62, SHADOW, 13, axis=X)
        for x in range(46, 99, 6):
            side.disc(x, 0, 0, 31, 2.7, ZINC, 22, axis=X)
        for y in [-26, 26]:
            side.rod((35, y, 19), (111, y, 19), 3, BRASS)


def endcap(side):
    side.casting(112, 0, 0, 29, 64, 60, ZINC)
    for x in range(102, 127, 5):
        side.box(x, 0, 0, 2, 72, 70, IRON)
    side.at((135, 0, 0), X).casting(0, 0, 0, 56, 48, 18, ENAMEL)
    side.port(113, 30, 0, 11, 13, IRON, UP)
    side.bolt(116, 1, 35, 5)


def timing(q):
    if "a" in q:
        engine(q)
    if "b" in q:
        q.gear(0, 0, 26, 14, 5, 12, TIN, 2 * q.t, 7)
        q.at((0, 0, 34.5), rz(2 * q.t)).strip(3, 0, 0, 9, 3, 0, RED)
    if "c" in q:
        # The journal steps down at the back to enter the oil pump.
        q.at((0, -39, 0)).turn([(0, -33), (2.75, -33), (2.75, -20), (5, -20), (5, 36), (0, 36)], IRON)
        # The opposed followers meet corresponding lobes half a cam turn
        # apart. Separate inlet and exhaust events by a quarter turn here.
        for z, offset in [(-18, 0), (-7, pi / 2), (4, pi / 2), (15, 0)]:
            phase = q.t + offset
            q.disc(3 * cos(phase), -39 - 3 * sin(phase), z, 8, 7, ZINC)
    if "d" in q:
        q.gear(0, -39, 26, 28, 5, 24, BRASS, -q.t + 0.13, 5)
        q.at((0, -39, 34.5), rz(-q.t)).strip(5, 0, 0, 15, 3, 0, RED)
    if "e" in q:
        # The rim closes back against the crankcase clear of the gears.
        for x in [-36, 36]:
            q.box(x, -24, 29, 5, 94, 18, IRON)
        for y in (-69, 21):
            q.box(0, y, 29, 74, 5, 18, IRON)
        q.casting(0, -24, 40, 76, 95, 5, IRON)
        q.disc(0, 0, 42, 18, 3, ENAMEL, 7)
        q.disc(0, 0, 34, 7, 16, TIN, 3)
        q.bolts(0, 0, 45, 14, 4, 2.5)
        q.disc(0, -39, 42, 18, 3, ENAMEL)
        q.bolts(0, -39, 45, 14, 4, 2.5)
    for j, s in enumerate([1, -1]):
        side = q.at(rot=ry(pi * j))
        if q.keys["f"] > j:
            endcap(side)
        if q.keys["g"] > j:
            side.disc(95, 0, 0, 32, 4, COPPER, 25, axis=X)


def oil(q):
    if "i" in q:
        # The pump fits the back of the camshaft. Keep both copper
        # shims and the timing drive on the now hidden face.
        timing(type(q)(Counter("abcdeffgg"), 0, q.data, q.rot @ ry(pi), q.org))
    if "h" in q:
        for x in [-29, 29]:
            q.pipe([(x, -12, 26), (x * 1.4, 17, 29), (x, 55, 26)], 3, COPPER)
            q.disc(x, -12, 19, 6, 10, BRASS, 2, 6)
            q.box(x, 71, 26, 7, 40, 18, ENAMEL)
        for y in range(53, 91, 4):
            q.box(0, y, 26, 58, 2.2, 17, ZINC)
    p = q.at((-4.9 * 0.55, -39, 26.6), s=0.55)
    if "c" in q:
        p.disc(0, 0, -12, 38, 12, ENAMEL, 8)
        p.disc(0, 0, 0, 38, 9, IRON, 33)
        p.bolts(0, 0, 9, 35, 5, 2)
    # The eccentric pinion carries oil clockwise from the bottom to the top.
    # The ring advances thirteen of its sixteen teeth in one pinion turn.
    phase = -2 * q.t
    if "a" in q:
        p.gear(4.9, 0, 0, 22, 10, 13, TIN, phase)
        p.at((4.9, 0, 12), rz(phase)).strip(5, 0, 1, 10, 2.6, 0, RED)
    if "b" in q:
        p.disc(0, 0, 0, 32, 11, ZINC, 27)
        for a in grid(16) + phase * 13 / 16 + 0.26:
            p.disc(*polar(0, 0, 27, a, 0), 3, 11, ZINC, 0, 12)
    passages(p)
    if "e" in q:
        # The bypass takes pressure from the outlet, not the inlet crescent.
        p.pipe([(24, 50, 14), (33, 50, 14), (39, 42, 14), (39, -6, 14), (39, -6, 4)], 3, COPPER)
        p.box(54, -6, -6, 55, 24, 15, ENAMEL)
        for x in [35, 77]:
            p.disc(x, -6, 1, 12, 6, ZINC, 6, 6, X)
    if "f" in q:
        p.ball(44, -6, 4, 7, TIN)
    if "g" in q:
        p.coil(49, -6, 4, 6, 29, 7, ZINC, 1.35, X)


def armature(q, start=-23):
    q.disc(0, 0, start, 4, 38 - start, IRON)
    q.disc(0, 0, -16, 16, 30, SHADOW, 4)
    for t in grid(14):
        q.disc(*polar(0, 0, 15, t, -14), 2.5, 28, COPPER, 0, 8)
        q.disc(*polar(0, 0, 8, t, 16), 1.65, 10, BRASS, 0, 8)


def cooling(q):
    if "i" in q:
        # The pump is at the rear. Turn the complete oiled twin to face us.
        oil(type(q)("abcdefghi", 0, q.data, q.rot @ ry(pi), q.org))
    p = q.at((0, 0, 62), s=0.71)
    if "a" in q:
        p.disc(0, 0, -24, 36, 5, IRON, 10)  # mounting flange against the crankcase
        p.disc(0, 0, -20, 34, 38, ENAMEL, 28)
        p.bolts(0, 0, 18, 31, 4, 2)
        for j in range(2):
            r = p.at(rot=rz(pi * j))
            r.box(22, 0, -2, 8, 23, 29, SHADOW)
            for y in range(-10, 11, 3):
                r.at((22, y, -2), UP).disc(0, 0, 0, 10, 2.7, COPPER, 6)
    if "c" in q:
        armature(p)
        p.disc(0, 0, 35, 7, 13, ZINC, 3)
    if "d" in q:
        p.disc(0, 0, 18, 32, 6, IRON, 22)
        for s in [-1, 1]:
            p.box(16 * s, 0, 23, 15, 10, 8, BLACK)
            p.bolt(20 * s, 0, 28, 2, BRASS)
    f = q.at((0, 0, 99), s=0.56)
    if "g" in q:
        # The prototype has a dynamo built in. Keep the pressing and its
        # mounting ears, leaving the centre open for our own armature.
        faces = model.part("shroud").reshape(-1, 3, 10)
        central = np.linalg.norm(faces[:, :, :2], axis=2).max(axis=1) < 80
        f.add(faces[~central].reshape(-1, 10))
    if "h" in q:
        for j in range(2 if "g" in q else 1):
            side = f.at(rot=ry(pi * j)) if not j else f.at((0, 0, -260), ry(pi))
            side.box(193, 61, -125, 102, 12, 107, ENAMEL, 7)
            side.box(195, 26, -78, 97, 71, 9, ENAMEL)
            for k in range(5):
                side.box(172 + 12 * k, 24, -72, 4, 42, 4, IRON)
    if "b" in q:
        for part in ("gauze", "spider"):
            f.add(model.part(part))
    for key, name in [("e", "hub"), ("e", "dog"), ("f", "blades")]:
        if key in q:
            f.at(rot=rz(q.t)).add(model.part(name))


motors = [boxer, head, timing, oil, cooling]


def pump(q):
    # A front section keeps both one-way valves and the working chamber in sight.
    drop = 5 * sin(q.t)
    if "e" in q:
        q.box(0, 1, -7, 62, 36, 9, ENAMEL)
        q.box(0, 23, -4, 64, 7, 19, IRON)
        for sign in [-1, 1]:
            q.box(30 * sign, 5, 1, 6, 35, 14, IRON)
            q.port(sign * 26, 13, 1, 6, 15, BRASS, ry(sign * pi / 2))
            q.box(sign * 18, 20, 0, 24, 4, 16, ZINC)
            for x in (8, 23):
                q.box(sign * x, 8, 2, 6, 4, 13, TIN)
        q.box(0, 13, 2, 9, 16, 13, IRON)
        q.box(16, -23, -2, 10, 28, 8, ENAMEL)
        q.box(0, -13, -2, 65, 6, 12, IRON)
    if "f" in q:
        for sign in [-1, 1] if "e" in q else [-1]:
            x = 15.5 * sign
            travel = max(0, -sign * cos(q.t)) * 5 if "h" in q else 0
            q.disc(x, 6, 3, 8, 4, BRASS, 4, axis=UP)
            q.disc(x, 6.5 + sign * (3.5 + travel), 3, 7, 3, TIN, axis=UP)
    if "g" in q:
        q.pipe([(-31, -10, 6), (-16, -10 - drop, 6), (16, -10 - drop, 6), (31, -10, 6)], 2, RED)
        q.disc(0, -29 - drop, 6, 3, 20, BRASS, axis=UP)
        q.disc(0, -12 - drop, 6, 8, 4, ZINC, axis=UP)
    if "h" in q:
        q.rod((0, -28 - drop, 6), (38, -28 + 1.375 * drop, 6), 3, ZINC)
        q.bolt(16, -28, 2, 5)


def tank(q):
    if "a" in q:
        # Cut through the wall beneath the filler. The gauge reaches into
        # the petrol and the strainer remains just clear of the floor.
        q.box(-30, 0, -21, 110, 67, 30, ENAMEL, 10)
        for x in (-81, 21):
            q.box(x, 0, 9, 8, 66, 46, ENAMEL)
        for y in (-31, 30):
            q.box(-30, y, 9, 108, 7, 46, ENAMEL)
        q.box(-30, -18, -3, 96, 20, 6, ("c48b35", 0.4))
        q.ink([(-77, -8, 0), (-34, -8, 0), (17, -8, 0)], 0.7)
        for x in (-65, -14):
            q.disc(x, 33, 1, 11, 3, IRON, 7, axis=UP)
        for x in (-81, 21):
            q.bolt(x, 0, 32)
    if "b" in q:
        q.pipe([(-65, 26, 1), (-65, 47, 1), (-84, 66, 7), (-84, 84, 7)], 7, IRON)
        q.port(-84, 72, 7, 9, 13, TIN, UP)
    if "c" in q:
        q.pipe([(-65, -25, 1), (-65, 47, 1), (-84, 66, 7), (-84, 91, 7)], 2, BRASS)
        for y in range(-23, 25, 6):
            q.box(-65, y, 3, 4, 1.4, 1, SHADOW)
        q.disc(-84, 85, 7, 12, 7, RED, axis=UP)
        q.box(-84, 94, 7, 15, 5, 5, BRASS)
    if "d" in q:
        q.disc(-14, 35, 0, 13, 5, BRASS, axis=UP)
        q.disc(-14, -25, 0, 5, 70, IRON, axis=UP)
        for j in range(7):
            q.disc(-14, -24 + 3 * j, 0, 9, 2, TIN, axis=UP)
    attached = "i" in q
    if attached:
        q.pipe([(-14, 44, 0), (30, 44, 0), (44, 26, 8), (90, 26, 8)], 3, COPPER)
        q.disc(73, 26, 8, 4, 17, RUBBER, axis=X)
    pump(q.at((110, 19, 8), s=0.53) if attached else q)


def throat(q):
    if "d" in q:
        q.port(0, -52, 0, 23, 20, ENAMEL, UP)
        q.port(0, 34, 0, 24, 17, IRON, UP)
        q.box(0, 0, -24, 43, 77, 7, IRON)
        for x in [-22, 22]:
            q.rod((x, -44, 0), (x, 39, 0), 3, TIN)
    if "e" in q:
        profile = [(17, -2), (20, 1), (14, 15), (20, 33), (17, 34), (10, 15), (17, -2)]
        arc = np.linspace(-0.35, pi + 0.1, 44)
        q.at(rot=UP).skin([radial(r, arc, y) for r, y in profile], BRASS, False, False)
    if "f" in q:
        q.disc(0, 15, 6, 3, 30, COPPER, 1.5, axis=X)
        q.disc(25, 15, 6, 6, 7, BRASS, 2, 6, X)
        q.port(0, 12, 6, 3.5, 9, BRASS, UP)
    if "g" in q:
        q.disc(-29, -23, 0, 3, 62, ZINC, axis=X)
        q.box(0, -23, 2.8, 32, 1.4, 1, BLACK)
        q.bolt(29, -23, 2, 4)
    if "h" in q:
        r = q.at((0, -23, 0), rx(-0.62 + 0.54 * cos(q.t)))
        r.disc(0, 0, -1, 19, 2, BRASS)
        r.ink([polar(0, 0, 17, t, 1.2) for t in np.linspace(1.22, 3, 17)], 0.63)
        r.pen(3, 6, 1.1, 7, 6)
        for x in [-9, 9]:
            r.bolt(x, 0, 2, 2)


def carb(q):
    tilt = 0.18 * sin(q.t)
    lift = 23 * sin(tilt)
    if "a" in q:
        q.box(45, 5, -12, 42, 50, 16, ENAMEL)
        q.box(45, -18, 2, 46, 8, 39, IRON)
        for x in (26, 64):
            q.box(x, 6, 2, 5, 42, 30, IRON)
    if "b" in q:
        arm = q.at((29, 16, 8), rz(tilt))
        arm.disc(0, 0, -8, 3, 13, IRON)
        arm.rod((0, 0, 0), (23, -9, 0), 2, IRON)
        arm.rod((0, 0, 0), (26, -2, 0), 2, TIN)
        arm.ball(22, -15, 0, 11, BRASS, 0.76, 0.9)
    if "c" in q:
        q.box(45, 29, 1, 46, 7, 40, IRON)
        q.disc(56, 23, 7, 7, 21, BRASS, axis=UP)
        q.disc(54, 15 + lift, 8, 2.6, 20, TIN, axis=UP)
    if q.has("abc"):
        level = 1 + lift
        q.box(45, (level - 14) / 2, 6, 33, level + 14, 21, ("cd7422", 0.35))
        q.ink([(29, level, 16.5), (48, level, 16.5), (60, level, 16.5)], 0.7)
    if "i" in q:
        q.pipe([(56, 41, 7), (56, 55, 7), (77, 60, 7), (83, 45, 19), (85, 23, 22)], 3, COPPER)
    throat(q)


def induction(q):
    # Both runners meet each head from above. The exhaust passage runs just
    # under the carburettor flange and has a single outlet for the downpipe.
    for z, height, metal in [(0, 59, IRON), (22, 52, SHADOW)]:
        q.pipe(
            [
                (-110, 33, z),
                (-108, 45, z),
                (-85, height, z),
                (0, height, z),
                (85, height, z),
                (108, 45, z),
                (110, 33, z),
            ],
            7,
            metal,
        )
        for x in (-110, 110):
            q.disc(x, 32, z, 10, 6, ZINC, 6, axis=UP)
    q.box(0, 57, 12, 32, 13, 39, ZINC)
    q.disc(0, 62, 14, 9, 2, SHADOW, axis=UP)
    q.pipe([(80, 52, 22), (100, 54, 39), (128, 50, 50)], 8, SHADOW)
    q.port(119, 51, 50, 10, 12, IRON, X)


def gas(q):
    if "h" in q:
        cooling(type(q)("abcdefghi", 0, q.data, q.rot, q.org))
    if "b" in q:
        induction(q)
    if "c" in q:
        q.disc(0, 63, 14, 15, 6, RUBBER, 9, axis=UP)
    if "a" in q:
        # Keep the float chamber, throttle and bent delivery pipe
        # together on the manifold. The carburettor foot sits at y=69.
        part = q.at((0, 89.8, 14), s=0.4)
        carb(type(q)("abcdefghi", 0, q.data, part.rot, part.org))
    if "d" in q:
        # Leave room for the delivery pipe to rise above the bowl.
        q.port(0, 110, 14, 10, 8, IRON, UP)
        q.disc(0, 118, 12, 33, 25, SHADOW, axis=UP)
        for y in [119, 139]:
            q.disc(0, y, 12, 35, 4, IRON, axis=UP)
        q.pipe([(-19, 132, 10), (-51, 132, 10), (-69, 121, 15)], 9, SHADOW)
        q.bolt(0, 132, 44)
    if "i" in q:
        # Only the trailing section of the tank line is in this view.
        # The pump's outlet meets the pipe on the lid of the float bowl.
        part = q.at((69, 64, -23), s=0.53)
        pump(type(q)("efgh", 0, q.data, part.rot, part.org))
        part.disc(-60, 13, 1, 4, 20, RUBBER, axis=X)
        part.pipe([(-60, 13, 1), (-65, 13, 1), (-65, 13, -55)], 3, COPPER)
        q.pipe([(90, 71, -22.47), (96, 71, -22.47), (96, 94, -12),
                (67, 97, 6), (34, 92, 17), (34, 99, 22.8)], 1.7, COPPER)
        q.pipe([(40, 32, -13), (57, 43, -23), (69, 57, -23)], 5, ENAMEL)
    if "e" in q:
        q.port(131, 51, 50, 10, 10, IRON, X)
        q.pipe(
            [
                (138, 51, 50),
                (150, 50, 50),
                (158, 38, 50),
                (158, -55, 50),
                (150, -70, 50),
                (134, -79, 50),
                (108, -79, 50),
            ],
            7,
            IRON,
        )
        # A 183-1, the expansion pot supplied with its bent pipe.
        q.disc(47, -79, 50, 16, 66, ZINC, axis=X)
        for x in (48, 108):
            q.disc(x, -79, 50, 17, 4, SHADOW, axis=X)
        q.pipe([(48, -79, 50), (27, -84, 50), (13, -106, 34), (13, -106, 10)], 6, IRON)
    if "f" in q:
        q.disc(-60, -106, 0, 16, 92, ZINC, axis=X)
        for x in (-45, 0):
            q.disc(x, -106, 0, 18, 5, SHADOW, axis=X)
        q.port(13, -106, 9, 8, 9, IRON)
    if "g" in q:
        q.pipe([(-54, -106, 0), (-80, -106, 0), (-99, -106, -22), (-106, -101, -77)], 6, IRON)


def dressed_engine(q):
    gas(type(q)("abcdefghi", 0, q.data, q.rot, q.org))


def ignition(q):
    if "i" in q:
        dressed_engine(q)
    z = q.at((0, 82, 95), s=0.72) if "i" in q else q
    if "a" in q:
        for y in range(-6, 7, 3):
            z.box(0, y, 0, 96, 2.7, 11, IRON)
    for key, r, n, m in [("b", 10, 21, COPPER), ("c", 14, 11, BRASS)]:
        if key in q:
            z.coil(-34, 0, 0, r, 68, n, m, 2.4 if key == "c" else 1.6, X)
    if "d" in q:
        # A 212-01 has a folded triangular metal can. Cut away the near
        # slope between the two collars to show the nested windings.
        end = [(-23, -14), (-20, -19), (20, -19), (23, -14), (4, 24), (-4, 24)]
        for sign in [-1, 1]:
            cap = z.at((32 * sign, 0, 0), ry(sign * pi / 2))
            cap.slab(end, 0, 9, SHADOW)
            cap.pipe([(x, y, 8) for x, y in end + end[:1]], 1.4, ZINC)
            cap.disc(0, 0, 9, 9, 16, BLACK, 4)
            cap.bolt(-14, -11, 9, 3, BRASS)
        z.box(0, -18, 0, 66, 3, 40, ENAMEL)
        z.at((0, 3, -13), rx(0.45)).box(0, 0, 0, 66, 46, 3, ENAMEL)
    # Show the breaker just below the fan in section, in line with the cam.
    installed = "i" in q
    points = q.at((0, -52, 96)) if installed else z.at((0, -47, 7))
    phase = q.t - 1.2
    opening = max(0, sin(phase))
    if "e" in q:
        if "d" in q:
            if installed:
                q.pipe(
                    [(-13, 73, 95), (-61, 59, 99), (-72, -24, 98), (-51, -52, 98), (-28, -52, 98)],
                    2.3,
                    RUBBER,
                )
            else:
                z.pipe([(0, -9, 0), (0, -19, 5), (0, -31, 6)], 2.8, RUBBER)
        points.casting(0, 0, 0, 65, 39, 13, ENAMEL)
        points.box(20, 0, 11, 10, 11, 10, TIN)
        points.at((-11, 0, 7), rz(phase)).disc(2.5, 0, 0, 7.5, 8, IRON)
        points.disc(-11, 0, 14, 3, 2, BRASS)
    if "f" in q:
        blade = points.at((-24, 10, 16), rz(0.19 * opening))
        blade.strip(0, 0, 0, 47, 5, 0, ZINC)
        blade.box(44, -4, 0, 7, 5, 5, TIN)
        points.bolt(-24, 10, 17)
    if "g" in q:
        points.disc(31, -6, 9, 10, 29, TIN, axis=X)
        points.pipe([(35, -6, 12), (29, -11, 15), (22, -10, 15), (20, -4, 15)], 1.7, RUBBER)
    if "h" in q:
        for sign in [-1, 1] if "d" in q else [1]:
            lead = z.at(rot=np.diag([sign, 1, 1]))
            lead.pipe([(53, 0, 0), (84, 0, 0), (121, -16, -31), (155, -58, -67), (155, -78, -75)], 4, BLACK)
            lead.disc(155, -110, -75, 7, 33, CREAM, axis=UP)
            lead.disc(155, -118, -75, 9, 13, BRASS, 0, 6, UP)
            if installed:
                # Section through the head just behind each plug gap.
                lead.box(155, -126, -80, 32, 26, 4, SHADOW)
                lead.disc(155, -135, -75, 14, 6, IRON, axis=UP)
                lead.rod((155, -132, -75), (155, -132, -94), 7, IRON)
                if 0 < phase < 1.65:
                    lead.pipe(
                        [(155, -118, -71), (144, -126, -71), (165, -123, -71), (155, -131, -71)], 4.2, SPARK
                    )
                    lead.rod((155, -119, -67), (155, -130, -67), 1.7, CREAM)


def mount_clutch(q):
    # The first frame matches the completed assembly on the next bench.
    # Cut to the bare flange and seat the three groups in turn. Keep the
    # separate working clutch loop on the earlier, close-up drawing.
    if not q.t:
        clutch(q)
        return
    ignition(type(q)("abcdefghi", 0, q.data, q.rot @ ry(pi), q.org))
    tick = round(40 * q.t / tau)
    for group, start, travel in [("ab", 2, 52), ("cd", 15, 48), ("efgh", 28, 13)]:
        if tick < start:
            continue
        u = min((tick - start) / 12, 1)
        offset = travel * (1 + cos(pi * u)) / 2
        p = q.at((0, 0, 45 + offset))
        clutch(type(q)(group, 0, q.data, p.rot, p.org))


def clutch(q):
    if "i" in q:
        ignition(type(q)("abcdefghi", 0, q.data, q.rot @ ry(pi), q.org))
    z = q.at((0, 0, 45)) if "i" in q else q
    if "a" in q:
        z.disc(0, 0, 0, 62, 15, IRON, 10)
        z.bolts(0, 0, 15, 19, 6)
        z.disc(0, 0, 15, 55, 1.6, ZINC, 36)
        z.disc(0, 0, 15, 27, 3, SHADOW, 23)
        z.ink([polar(0, 0, 54, t, 17) for t in np.linspace(0.5, 2.6, 35)], 0.8)
    if "b" in q:
        z.gear(0, 0, 0, 73, 8, 48, TIN, 0, 58)
        z.disc(0, 0, 0, 64, 9, BRASS, 59)
    if "c" in q:
        z.disc(0, 0, 18, 52, 4, ZINC, 9)
        z.disc(0, 0, 13, 14, 18, BRASS, 7)
        for t in grid(8):
            z.at(rot=rz(t)).box(7, 0, 23, 3, 2, 17, BRASS)
        z.bolts(0, 0, 22, 25, 8, 2)
    if "d" in q:
        z.disc(0, 0, 15, 53, 3, LEATHER, 34)
        z.disc(0, 0, 22, 53, 4, LEATHER, 34)
        z.bolts(0, 0, 26, 45, 10, 2.6, TIN)
        for t in grid(10) + 0.21:
            strip = z.at(rot=rz(t))
            strip.ink([(35, 0, 26.3), (51, 5, 26.3)], 0.74, BLACK)
    # Slow the ends of the throw. Leave time to see daylight between the plates.
    lift = 5 * (1 - cos(q.t))
    if "e" in q:
        # The near side is sectioned to expose the opening beside the lining.
        arc = np.linspace(-1.18, 1.96, 64)
        z.skin(
            [radial(r, arc, edge) for r, edge in [(54, 15), (60, 15), (60, 37), (54, 37), (54, 15)]],
            ENAMEL,
            False,
            False,
        )
        z.disc(0, 0, 58, 52, 4, ENAMEL, 43)
        for t in grid(6) + pi / 6:
            z.disc(*polar(0, 0, 41, t, 58), 9, 4, ENAMEL, 6)
        for t in grid(3):
            a = z.at(rot=rz(t))
            a.box(56, 0, 49, 7, 20, 27, ENAMEL)
            a.box(40, 0, 62, 35, 12, 5, ENAMEL)
            a.bolt(31, 0, 65)
    if "f" in q:
        for t in grid(6) + pi / 6 if "e" in q else [0]:
            z.coil(*polar(0, 0, 41, t, 33 + lift), 7, 28 - lift, 5, TIN, 1.55)
    if "g" in q:
        z.disc(0, 0, 26 + lift, 52, 7, TIN, 20)
        z.disc(0, 0, 33 + lift, 29, 2, IRON, 20)
        for t in grid(6) + pi / 6:
            z.disc(*polar(0, 0, 41, t, 33 + lift), 8, 1.5, SHADOW, 5)
    if "h" in q:
        for t in grid(3) if "e" in q else [0]:
            lever = z.at(rot=rz(t))
            lever.rod((49, 0, 63 + lift), (9, 0, 75 - lift * 11 / 9), 5, BRASS)
            lever.rod((49, 0, 33 + lift), (49, 0, 63 + lift), 3, TIN)
            lever.bolt(49, 0, 64 + lift)
        if "e" in q:
            z.disc(0, 0, 75 - lift * 11 / 9, 20, 4, IRON, 10)


motors += [tank, carb, gas, ignition, clutch]
