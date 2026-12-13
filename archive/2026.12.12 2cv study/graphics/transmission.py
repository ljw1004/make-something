"""Transaxle, inboard drums and the paths to each front wheel."""

from math import cos, pi, sin, tau

import numpy as np
from metal import (
    BLACK,
    BRASS,
    ENAMEL,
    IRON,
    LEATHER,
    RED,
    WHITE,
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


def casing(q):
    q.box(0, 1, -56, 117, 93, 10, ENAMEL)
    q.box(0, -46, 0, 120, 10, 119, IRON)
    for s in [-1, 1]:
        q.box(s * 55, -5, 0, 9, 83, 111, IRON)
        q.box(s * 54, 35, 0, 15, 6, 123, ZINC)
        for y in [-33, 21]:
            q.bolt(s * 55, y, 56, 4)
        for z in range(-42, 55, 21):
            q.box(s * 60, -5, z, 4, 77, 4, ZINC)
    # Preserve the seats when cutting away the end cover. In particular the
    # reverse idler can go into the empty casting before either shaft.
    for x, y, r in [(-12, 18, 9), (-12, -23, 8)]:
        q.disc(x, y, -52, r + 5, 12, IRON, r)
    q.disc(23, -15, 49, 12, 11, ENAMEL, 6)
    q.box(40, -15, 53, 24, 13, 9, IRON)
    q.disc(-12, -23, 50, 18, 8, ENAMEL, 14, 72)
    q.box(-36, -32, 54, 22, 13, 8, IRON)


def gearbox(q, output=None, slide=0):
    # Fourfold symmetry of the input side closes the loop after three
    # quarters of an input turn and one complete output turn.
    theta = 0.75 * q.t if output is None else q.t
    train = -theta * 20 / 15
    if output is None:
        output = train
    if "h" in q:
        casing(q)
    if "a" in q:
        q.disc(-12, 18, -69, 8, 162, IRON)
        for t in grid(4):
            q.at((-12, 18, 93), rz(theta + t)).strip(2, 0, 0, 5, 2.4, 0, WHITE, 0.5)
        for j in grid(8):
            q.disc(*polar(-12, 18, 8, j + theta, 65), 1.4, 26, TIN, 0, 6)
    if "b" in q:
        q.gear(-12, 18, -29, 25, 15, 20, TIN, theta, 9, holes=4)
    if "i" in q:
        q.at((-12, 18, -15)).turn([(9, 0), (20, 0), (15, 10), (9, 10), (9, 0)], BRASS)
    if "c" in q:
        q.gear(-12, 18, -4, 17, 34, 12, IRON, theta, 8)
    if "d" in q:
        q.disc(-12, 18, 2 + slide, 19, 20, ENAMEL, 17)
        for z in [2, 18]:
            q.disc(-12, 18, z + slide, 23, 4, ZINC, 17)
    if "e" in q:
        # A 344-01 is one piece from the gears to the eight bevel teeth.
        shaft = q.at((-12, -23, 116), rz(output) @ ry(pi))
        bevel(shaft, 8, 46 * 8 / 31, 46, 0, ZINC,
              shank=[(5, 49), (5, 67), (7, 67), (7, 170), (0, 170)])
        shaft.disc(0, 0, 46 * 0.72 - 0.2, 6.8, 0.25, RED, 3.1)
        for z, r, teeth in [(-29, 19, 15), (2, 16, 18)]:
            q.gear(-12, -23, z, r, 12, teeth, ZINC, train + 0.17, 7, holes=6)
        q.gear(-12, -23, 33, 16, 12, 16, ZINC, output + 0.17, 7)
    if "f" in q:
        # The journal and bearing travel with the gearbox from this bench on.
        p = q.at((-12, -23, 50))
        p.disc(0, 0, 0, 14, 8, IRON, 11.5 / cos(pi / 72), 72)
        p.disc(0, 0, 0, 7.5, 8, ZINC, 5, 72)
        for angle in grid(12):
            p.ball(*polar(0, 0, 9.5, angle, 4), 2, TIN)
    if "g" in q:
        q.gear(23, -15, 33, 22, 12, 16, BRASS, theta, 6, holes=4)
        q.disc(23, -15, 28, 6, 35, IRON)


def gearbox_lid(q):
    # Leave an inspection opening over the sliding rail and its fork.
    for x in [-49, 49]:
        q.box(x, 47, 0, 13, 19, 109, ENAMEL)
        for z in [-44, 43]:
            q.at((x, 57, z), UP).bolt(0, 0, 0, 4)
    for z in [-46, 46]:
        q.box(0, 63, z, 108, 14, 14, ENAMEL)
        q.disc(-12, 54, z - 7, 9, 14, IRON, 5)
    q.box(26, 63, 0, 33, 9, 89, IRON)
    q.box(-12, 69, 6, 50, 5, 10, TIN)


def complete(q, draw, keys):
    # Carry the section into the next bench with exactly the same seats.
    draw(Plate(keys, 0, q.data, q.rot, q.org))


def selector_travel(t):
    # Pause in each position so the ends of the stroke are legible.
    u = np.clip(0.5 - 0.78 * cos(t), 0, 1)
    return 8 * u * u * (3 - 2 * u)


def selector(q, output=0):
    # The ball at the fixed pivot reverses the throw of the dashboard rod.
    slide = selector_travel(q.t)
    if "i" in q:
        gearbox(Plate("abcdefghi", 0, q.data, q.rot, q.org), output, slide)
    p = q.at((-12, 0, slide))
    if "a" in q:
        p.disc(0, 54, -55, 5, 113, ZINC)
        for z in (17, 27, 37):
            p.disc(0, 54, z, 5.2, 2, SHADOW)
    if "b" in q:
        p.disc(0, 54, 6, 9, 12, BRASS, 5)
        p.box(0, 44, 12, 9, 11, 7, BRASS)
        p.pipe(radial(21, np.linspace(-0.18, pi + 0.18, 27), 12) + [0, 18, 0], 2, BRASS)
        p.bolt(0, 60, 13, 3)
    if "c" in q:
        gearbox_lid(q)
    p = q.at((-12, 0, 0))
    if "d" in q:
        p.ball(0, 62, 34, 4, TIN)
        p.coil(0, 64, 34, 4, 14, 4, TIN, 1.2, UP)
        p.disc(0, 77, 34, 8, 4, BRASS, 0, 6, UP)
        p.box(0, 75, 41, 9, 12, 5, IRON)
    if "e" in q:
        p.at((0, 0, -2 * slide)).pipe([(0, 105, 16), (0, 104, -109), (0, 124, -134), (0, 125, -151)], 4, ZINC)
    if "f" in q:
        p.ball(0, 125, -151 - 2 * slide, 11, RUBBER, 1, 1.5)
    if "g" in q:
        p.port(0, 104, -96, 7, 46, IRON)
        p.box(0, 104, -74, 24, 21, 5, ENAMEL)
    if "h" in q:
        lever = p.at((0, 71, 7), rx(-np.arctan(slide / 17)))
        lever.disc(0, -10, 0, 4, 45, IRON, axis=UP)
        lever.ball(0, 34, 0, 10, BRASS)
        p.ball(0, 71, 7, 8, SHADOW)


def transaxle(q):
    # Keep the fork, rod and open cage. Centre the differential on the two
    # inboard brake flanges, then bring its outputs out to those flanges.
    unit = q.at((7.8, 8.95, -4.4), s=0.65)
    complete(unit, differential, "abcdegh")
    for s in [-1, 1]:
        end = q.at((s * 34, -6, 71), ry(s * pi / 2))
        end.disc(0, 0, 0, 12, 37, IRON, 5)
        end.disc(0, 0, 26, 32, 10, ZINC, 10)
        end.bolts(0, 0, 36, 24, 6, 3)


def bevel(q, teeth, radius, depth, hole, metal, phase=0, shank=None):
    # The bevels share an apex at the axle intersection. Both pitch radii
    # taper together. Leave a tooth space opposite each mating crest.
    pitch = tau / teeth
    angles = np.array([-0.36, -0.15, 0.15, 0.36])
    a = ((np.arange(teeth)[:, None] + angles) * pitch).ravel() + phase
    # Cut the tooth normal to the pitch cone, leaving root clearance.
    height = np.tile([-1.75, 1.25, 1.25, -1.75], teeth)
    tip = height / np.hypot(radius, depth)
    ring = [radial((radius + depth * tip) * scale, a, (depth - radius * tip) * scale) for scale in (0.72, 1)]
    back = depth + 3
    q.skin(
        [
            radial(hole, a, depth * 0.72),
            *ring,
            radial(radius - 1.8, a, back),
            *[radial(r, a, z) for r, z in (shank or [(hole, back)])],
            radial(hole, a, depth * 0.72),
        ],
        metal,
        True,
        False,
        True,
    )


def pinion_turn(cage):
    # On the bench, turn both wheel shafts together in neutral.
    # One turn of the 31-tooth crown passes 31 teeth of the eight-tooth pinion.
    return -cage * 31 / 8


def differential(q):
    # On a straight road both sides turn with the cage. On the earlier
    # loose differential the cage is held and the two sides counterrotate.
    driving = q.has("abcdegh")
    pinion = pinion_turn(q.t) if driving else 0
    if "h" in q:
        selector(Plate("abcdefghi", 0, q.data, q.rot, q.org), pinion)
    if "g" in q:
        # The open section keeps both side seats of the differential housing.
        q.box(0, -44.5, 61, 115, 9, 12, IRON)
        for s in [-1, 1]:
            q.pipe([(53 * s, -38, 60), (52 * s, -35, 87), (-12 + 47 * s, -30, 116)], 6, IRON)
            q.disc(-12 + 42 * s, -23, 116, 16, 10, ENAMEL, 9, axis=ry(s * pi / 2))
    centre = q.at((-12, -23, 116))
    p = centre.at(rot=rx(-pinion * 8 / 31))
    spin = 0 if driving else q.t
    if "a" in q:
        for s in [-1, 1]:
            p.disc(21 * s, 0, 0, 29, 7, ENAMEL, 9, axis=ry(s * pi / 2))
            p.disc(28 * s, 0, 0, 13, 14, ZINC, 9, axis=ry(s * pi / 2))
            # Two cheek webs flank the open drill for the cross pin.
            p.box(0, s * 29, -7, 52, 6, 4, IRON)
            for end in (-1, 1):
                p.box(end * 16, s * 29, 7, 20, 6, 4, IRON)
            # Section the front of each bush so the pin can be followed into its bore.
            bush = p.at((0, s * 26, 0), rx(-s * pi / 2))
            arc = np.linspace(s * pi / 2 - 2.33, s * pi / 2 + 2.33, 49)
            bush.skin([radial(r, arc, z) for r, z in [(4, 0), (9, 0), (9, 8), (4, 8), (4, 0)]], IRON, False)
        # A painted stripe follows the visible end of the rotating cage.
        mark = p.at((28, 0, 0), X @ rz(pi))
        mark.strip(13, 0, 0, 15, 9, 0, RED, 0.6)
        mark.strip(14, 0, 0.32, 13, 2, 0, WHITE, 0.15)
    if "b" in q:
        for s in [1, -1] if "a" in q else [1]:
            # The local positive axes point outwards. Equal local turns
            # therefore counterrotate the outputs in a stationary cage.
            side = p.at(rot=ry(s * pi / 2) @ rz(spin))
            bevel(side, 16, 21, 13.125, 7, BRASS)
            side.disc(0, 0, 16, 15, 5, TIN, 7)
            side.disc(0, 0, 10, 7, 45, IRON, 4)
            side.disc(0, 0, 21, 9, 32, ZINC, 7)
    if "c" in q:
        for s in [1, -1] if "a" in q else [1]:
            planet = p.at(rot=rx(-s * pi / 2) @ rz(-spin * 16 / 10))
            bevel(planet, 10, 13.125, 21, 4, ZINC, pi / 10)
            planet.disc(0, 0, 24, 11, 2, BRASS, 4)
    if "d" in q:
        # Bright ground steel can be seen through the two cage windows.
        p.disc(0, -35, 0, 3.95, 70, TIN, axis=UP)
        p.disc(0, 34.85, 0, 3, 0.3, IRON, axis=UP)
    if "e" in q:
        ring = p.at(rot=ry(-pi / 2))
        bevel(ring, 31, 46, 46 * 8 / 31, 31, IRON)
        ring.disc(0, 0, 14, 43, 5, IRON, 30)
        ring.disc(0, 0, 19, 41, 9, ENAMEL, 28)
        ring.disc(0, 0, 28, 35, 3, ZINC, 14)
        ring.bolts(0, 0, 31, 25, 8, 3)


def brake(q):
    d = 4.4 * (1 - cos(q.t))
    if "f" in q:
        q.disc(0, 0, -8, 62, 7, ENAMEL, 13)
        q.disc(0, 0, -1, 62, 3, ZINC, 56)
        q.pen(-11, -49, 0, 18, 11)
        for x in [-22, 22]:
            q.bolt(x, -39, -1, 4)
        q.disc(0, 0, -1, 20, 6, IRON, 11)
        q.bolts(0, 0, 4, 16, 5, 2.2)
    if "a" in q:
        q.disc(-21, 38, 10, 10, 42, IRON, 6, axis=X)
        q.port(0, 41, 10, 4, 14, BRASS, UP)
    for j, s in enumerate([1, -1]):
        if j and "f" not in q and "a" not in q:
            break
        if "d" in q or "e" in q:
            # Pivot about the heel, keeping the lower anchor stationary.
            p = q.at((s * 22, -39, 0), rz(-s * d / 80)).at((-s * 22, 39, 0))
            for k, r, w, m in [("d", 44, 6, TIN), ("e", 50, 5, LEATHER)]:
                if k not in q:
                    continue
                a = np.linspace(-1.14, 1.14, 36)
                p.skin(
                    [
                        radial(s * x, a, h) * [1, s, 1]
                        for x, h in [(r, 0), (r + w, 0), (r + w, 20), (r, 20), (r, 0)]
                    ],
                    m,
                    False,
                    False,
                )
            if "d" in q:
                for y in [-39, 39]:
                    p.bolt(s * 22, y, 20.5, 4)
        if "b" in q:
            q.disc((15 + d) * s, 38, 10, 7.6, 12, TIN, axis=ry(s * pi / 2))
        if "c" in q:
            for step in range(3):
                q.disc((17 + step * (3 + d / 3)) * s, 38, 10, 10.5, 2.8, BLACK, 7, axis=ry(s * pi / 2))
            q.disc((17 + d) * s, 38, 10, 9, 8, RUBBER, 7, axis=ry(s * pi / 2))
    if "g" in q:
        # Wire hooks follow the shoes, above the hub and below the actuator.
        span = 28 + d * 0.76
        q.coil(-span, 25, 24, 3.3, 2 * span, 13, BRASS, 1.15, X)
        for side in [-1, 1]:
            tip = side * (39 + d * 0.79)
            q.pipe([(side * span, 25, 24), (tip, 25, 24), (tip, 25, 17)], 1.4, BRASS)
    if "h" in q:
        q.disc(0, 0, 2.5, 66, 26, SHADOW, 60.3)
        q.disc(0, 0, 29, 68, 4, IRON, 60)
        q.disc(0, 0, 7, 68, 3, IRON, 65)
        q.ink([polar(0, 0, 65, t, 33.4) for t in np.linspace(1.2, 2.8, 18)], 1)


def shafts(q):
    if "i" in q:
        transaxle(q)
    for j in range(2 if "i" in q else 1):
        p = q.at((0, -6, 71), ry(j * pi)) if "i" in q else q
        if "h" in q:
            p.disc(70, 0, 0, 39, 21, SHADOW, 8, axis=X)
            p.at((90, 0, 0), X).bolts(0, 0, 0, 28, 6)
        u = p.at((107, 0, 0)) if "i" in q else p
        if "a" in q:
            u.disc(0, -16, 0, 5, 32, TIN, axis=UP)
            u.disc(0, 0, -16, 5, 32, TIN)
        if "b" in q:
            for t in grid(4) if "a" in q else [0]:
                u.at(rot=rx(t)).disc(0, 0, 10, 7, 7, IRON, 4)
        for k in "cd":
            if k not in q:
                continue
            side = u.at(rot=eye if k == "c" else rz(pi) @ rx(pi / 2))
            side.disc(-25, 0, 0, 18, 9, ENAMEL, 6, axis=X)
            for z in [-14, 14]:
                side.box(-9, 0, z, 21, 14, 6, IRON)
                side.disc(0, 0, z - 3, 8, 6, IRON, 5)
            if k == "d":
                u.port(19, 0, 0, 9, 26, ZINC, X)
        if "e" in q:
            u.disc(32, 0, 0, 6, 79, IRON, axis=X)
            for t in grid(8):
                u.disc(35, 6 * cos(t), 6 * sin(t), 1, 23, ZINC, 0, 6, X)
        if "f" in q:
            # At the wheel a second pair of forks pivots about the same cross.
            u.disc(96, 0, 0, 11, 9, ENAMEL, 6, axis=X)
            u.disc(126, 0, 0, 11, 8, ENAMEL, axis=X)
            for side in (-1, 1):
                u.box(108, 0, side * 9, 20, 10, 5, IRON)
                u.box(123, side * 9, 0, 20, 5, 10, IRON)
            u.disc(115, 0, -13, 4, 26, BRASS)
            u.disc(115, -13, 0, 4, 26, ZINC, axis=UP)
            u.disc(133, 0, 0, 7, 22, ZINC, axis=X)
        if "g" in q:
            for x in range(6):
                u.disc(47 + x * 4, 0, 0, 13 - abs(x - 2), 4.3, BLACK, 5, axis=X)


def steering_angle(travel):
    # Solve for the steering arm around its kingpin. The ball moves on a
    # circle while the distance to the sliding rack joint stays constant.
    if travel == 0:
        return 0
    lo, hi = -0.6, 0.6
    for _ in range(32):
        angle = (lo + hi) / 2
        x = 102 + 13 * cos(angle) - 44 * sin(angle) - travel
        z = 61 - 13 * sin(angle) - 44 * cos(angle)
        if x*x + z*z > 115**2 + 17**2:
            lo = angle
        else:
            hi = angle
    return angle


def wheel(q, r):
    q.pipe(radial(r, np.linspace(0, tau, 49)), r * 0.095, BLACK)
    for a in [0, pi]:
        q.strip(0, 0, 0, r, r * 0.11, a, TIN)
    q.disc(0, 0, -4, r * 0.22, 9, IRON)
    q.bolt(0, 0, 5, r * 0.1)


def rack(q, connected=False, swing=None):
    # One cutaway, including the inclined column, from the loose rack to
    # the installed front axle. Only the outer ball constrains a fitted rod.
    dx = 14 * sin(q.t)
    face = q.at(rot=rx(0.72))
    if "a" in q:
        q.disc(-79 + dx, 0, 0, 6, 158, ZINC, axis=X)
        for x in np.arange(23.5, 60, 9):
            face.box(x + dx, 6, 0, 4.7, 6, 10, BRASS)
    if "b" in q:
        face.box(46, -8, 0, 33, 6, 15, BRASS)
        face.coil(46, -23, 0, 6, 13, 4, TIN, 1.2, UP)
        face.box(46, -24, 0, 16, 3, 16, IRON)
    if "c" in q:
        q.box(0, 3, -11, 166, 10, 10, ENAMEL)
        q.box(-31, -9, -11, 104, 14, 10, ENAMEL)
        q.box(73, -9, -11, 20, 14, 10, ENAMEL)
        for s in (-1, 1):
            end = q.at((s * 77, 0, 0), ry(s * pi / 2))
            end.disc(0, 0, 0, 15, 16, ENAMEL, 7)
            end.disc(0, 0, 12, 17, 6, ZINC, 7)
            end.disc(0, 0, 18, 7, 10, ZINC)
    p = face.at((46, 19, 0), rz(dx * tau / 63))
    if "d" in q:
        # Seven teeth at the rack's nine-unit pitch. Centre a tooth
        # in the gap between x=41.5 and x=50.5 at straight ahead.
        a = (np.arange(7)[:, None] + [-0.34, -0.13, 0.13, 0.34]).ravel() * tau / 7 - pi / 2
        teeth = np.tile([9.2, 12.3, 12.3, 9.2], 7)
        p.skin([radial(r, a, z) for r, z in [(4, -6), (teeth, -6), (teeth, 6), (4, 6), (4, -6)]],
               ZINC, True, False, True)
        p.disc(0, 0, 6, 7, 1.5, IRON, 4)
        p.disc(0, 0, -26, 7, 20, TIN, 4)
        p.disc(0, 0, -30, 9, 6, BRASS, 4, 6)
    if "e" in q:
        p.disc(0, 0, -162, 4, 168, IRON)
    if "f" in q:
        wheel(p.at((0, 0, -161)), 31)
    for s in [-1, 1] if "a" in q else [1]:
        joint = np.array([13 * s + dx, -6, 16])
        turn = steering_angle(s * dx) if connected else 0
        tip = ry(turn) @ [13, 0, -44] + [115, 10, 77]
        tip[0] *= s
        if swing:
            tip = swing[s] @ tip
        elif not connected:
            tip[0] += dx
        if "g" in q:
            # The ball stud projects from the rack through the rod's eye.
            q.ball(joint[0], -2, 4, 7, BRASS)
            q.rod((joint[0], -2, 4), joint + [0, -1, 9], 4, BRASS)
            q.at(joint).bolt(0, 0, 6, 5, TIN)
        if "h" in q:
            q.at(joint).disc(0, 0, -5, 8, 11, IRON, 4)
            v = (tip - joint) / np.linalg.norm(tip - joint)
            q.rod(joint + 6*v, tip - 8*v, 3.6, ZINC)
            q.rod(joint + 12*v, joint + 28*v, 5, IRON)
            q.rod(joint + 27*v, joint + 32*v, 5.8, BRASS, 6)
            q.at(tip).disc(0, -6, 0, 10, 12, IRON, 6.5, axis=UP)


def front(q, swing=None):
    if "h" in q:
        dx = 14 * sin(q.t)
        rack(Plate("abcdefgh", q.t, q.data, q.rot, q.org), connected="g" in q, swing=swing)
    for j in range(2 if "h" in q else 1):
        z = q.at((95 * (-1) ** j, 0, 0), np.diag([(-1) ** j, 1, 1])) if "h" in q else q
        if swing:
            z = z.at(rot=swing[(-1) ** j])
        if "i" in q:
            z.bearing(0, 0, 0, 20, X)
        if "d" in q:
            z.disc(-1, 0, 0, 23, 12, IRON, 20, axis=X)
            z.pipe([(5, 0, 6), (6, -16, 24), (13, -12, 72)], 10, ENAMEL)
            z.disc(20, -21, 77, 12, 19, IRON, 5, axis=UP)
        if "h" in q and dx:
            # The leading arm stays on the axle. Only the swivel, bearing,
            # hub and steering arm turn about the vertical pin.
            z = z.at((20, 0, 77), ry(steering_angle((-1)**j * dx))).at((-20, 0, -77))
        if "a" in q:
            for y in [-34, -2]:
                z.disc(20, y, 77, 12, 13, IRON, 8, axis=UP)
                z.box(31, y + 6, 77, 13, 12, 15, IRON)
            z.disc(32, -11, 77, 21, 13, ENAMEL, 17, axis=X)
        if "b" in q:
            for y in [-34, -2] if "a" in q else [-2]:
                z.disc(20, y, 77, 8, 14, BRASS, 5, axis=UP)
        if "c" in q:
            z.disc(20, -39, 77, 5, 56, ZINC, axis=UP)
        if "e" in q:
            z.disc(34, -11, 77, 6, 28, IRON, 4, axis=X)
            z.disc(61, -11, 77, 24, 6, ENAMEL, 4, axis=X)
            z.at((67, -11, 77), X).bolts(0, 0, 0, 17, 3, phase=(-1)**j * q.t)
        if "f" in q:
            z.bearing(37, -11, 77, 17, X)
        if "g" in q:
            z.pipe([(33, 6, 77), (33, 22, 63), (33, 22, 33)], 4.5, ZINC)
            z.disc(33, 10, 33, 3.5, 15, BRASS, axis=UP)
            z.ball(33, 10, 33, 6.5, BRASS)


def rear(q, swing=None):
    if "f" in q:
        q.disc(-100, 0, 0, 14, 200, ENAMEL, 9, axis=X)
    for j in range(2 if "f" in q else 1):
        p = q.at((93 * (-1) ** j, 0, 0), np.diag([(-1) ** j, 1, 1])) if "f" in q else q
        if swing:
            p = p.at(rot=swing[(-1) ** j])
        if "g" in q:
            p.bearing(-6, 0, 0, 18, X)
            p.disc(-10, 0, 0, 21, 8, SHADOW, 15, axis=X)
        if "a" in q:
            p.port(0, 0, 0, 21, 17, IRON, X)
            p.rod((8, 0, 0), (28, -13, -85), 11, ENAMEL)
            p.disc(20, -13, -85, 8, 50, ZINC, axis=X)
        if "h" in q:
            p.box(14, 10, -22, 18, 22, 16, RUBBER)
        r = p.at((31, -13, -85), X)
        if "b" in q:
            r.disc(0, 0, 0, 33, 7, IRON, 9)
            # The rear brake arrives complete. Keep its shoes visible until the drum fits.
            for side in [-1, 1]:
                arc = np.linspace(-1.04, 1.04, 24) + (pi if side < 0 else 0)
                r.skin(
                    [radial(radius, arc, z) for radius, z in [(24, 7), (29, 7), (29, 16), (24, 16), (24, 7)]],
                    LEATHER,
                    False,
                    False,
                )
                r.bolt(side * 14, -22, 15, 3)
            r.disc(-14, 22, 11, 5, 28, ZINC, axis=X)
            r.coil(-20, 15, 16, 2.2, 40, 8, BRASS, 0.9, X)
        if "c" in q:
            r.disc(0, 0, 7, 33, 13, SHADOW, 30)
            for z in (8, 13, 18):
                r.disc(0, 0, z, 35, 2, IRON, 32)
            r.disc(0, 0, 19, 33, 4, SHADOW, 10)
            r.disc(0, 0, 22, 18, 13, IRON, 9)
            r.bolts(0, 0, 23, 24, 3, 4)
        if "d" in q:
            r.bearing(0, 0, 33, 15)
        if "e" in q:
            r.disc(0, 0, 39, 12, 7, TIN)


drive = [gearbox, selector, differential, brake, shafts, rack, front, rear]
