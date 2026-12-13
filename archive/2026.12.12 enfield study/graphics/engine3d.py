"""Sectioned Bullet. Distances in mm, with the crankshaft on the Y axis."""

from math import acos, asin, atan2, cos, pi, sin, sqrt, tau

import numpy as np
from mathutils import Vector

import forge as f
from forge import alloy, blue, bronze, forged, iron, slab, steel, turn
from motion import CAM_BASE, CAM_NOSE, CAM_OFFSET, cam_lift, crank_angle, crank_pose
from tools3d import (
    actions,
    arc,
    bar,
    block,
    bolt,
    coil,
    copper,
    cream,
    joint,
    part,
    path,
    polar,
    ring,
    tan,
    wheel,
    white,
)

# Centre distances are the sums of the pitch radii. Keep the inlet wheel
# well above the crank so that it meshes only with the exhaust wheel.
EXHAUST = (43, sqrt(60**2 - 43**2))
INLET = (-32, EXHAUST[1] + sqrt(80**2 - 75**2))
CAM_Y = -84
FOOT_Y = -102
STEM_X = 17
STEM_Y = -8
PIVOT_X = 39
PUSH_X = 61
PUSH_Y = -66
ARM = PIVOT_X - STEM_X
SEAT_Z = 271
CAM_SIDES = ((1, EXHAUST), (-1, INLET))

# Keep the fitted ignition clear of the inlet pushrod throughout its stroke.
PLUG_SEAT = Vector((-41, -44, 304))
PLUG_AXIS = Vector((0, -0.8, 0.6))


def bottom_end():
    # Only the load path of the second cheek is left in the cutaway.
    ring(f.fly, steel, (0, -28, 45), 17, 12.1, 17)
    block(f.fly, forged, (0, -28, 22), (25, 15, 19), 3)
    turn(
        f.fly,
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
    g = part("case")
    # Rear race sits beyond the flywheel rim (Y=53). The annular seat has
    # a shoulder behind the outer race and leaves the shaft end free.
    ring(g, alloy, (0, 83, 0), 123, 21, 15, e=3)
    ring(g, forged, (0, 69, 0), 108, 36, 13)
    ring(g, blue, (0, 65.5, 0), 38, 34.1, 20)
    arc(g, alloy, (0, 17, 0), 122, 108, 122, 0.59, tau - 1.18)
    arc(g, steel, (0, -43, 0), 127, 106, 7, 0.59, tau - 1.18)
    block(g, forged, (-151, 9, -12), (89, 92, 183), 22)
    block(g, alloy, (-152, -39, -12), (85, 16, 173), 7)
    for z in range(-74, 65, 29):
        block(g, forged, (-158, -49, z), (47, 6, 5))
    for s in [-1, 1]:
        block(g, alloy, (s * 74, 0, 106), (62, 102, 13), 3)
        block(g, alloy, (s * 78, 0, 93), (33, 92, 22), 3)
    for a in np.linspace(0.7, tau - 0.7, 10):
        x, y, z = polar((0, -48, 0), 117, a)
        wheel(g, alloy, (x, y, z), 10, 9)
        bolt(g, x, y - 5, z, 5.8)
    g = part("bearing")
    for r, b in [(34, 29), (21, 15.05)]:
        ring(g, steel, (0, 66, 0), r, b, 19)
    for a in np.arange(14) * tau / 14:
        wheel(g, steel, polar((0, 66, 0), 25, a), 3.99, 18)


def barrel(outer=False):
    # Two complementary sectors of the same cylinder. The engine is never
    # filled with a solid cylinder, even when the inspection opening closes.
    g = part("barrel")
    g["outer"] = outer
    gap = tau - 2.36 if outer else 2.36

    def sector(m, h, r, b, d, edge):
        o = ring(g, m, (0, 0, h), r, b, d, "z", edge, gap)
        o.rotation_euler.z = 0.94 - pi / 2 + (pi if outer else 0)

    for i in range(12):
        sector(iron, 122 + i * 11.6, 77, 38, 6, 1.2)
    sector(blue, 187, 48, 38, 136, 0.35)
    sector(steel, 187, 38, 35.1, 136, 0.35)
    sector(forged, 121, 84, 35.1, 7, 0.8)
    if not outer:
        for sign in [-1, 1]:
            bar(g, steel, (sign * 57, 18, 119), (sign * 57, 18, 258), 3.5)
    g = part("base")
    g["outer"] = outer
    sector(copper, 115, 83, 35.1, 5, 0.6)


def port(g, side, bore):
    """Hollow bend from a valve seat to its manifold, open towards the viewer.

    The longitudinal cut passes just behind the valve stem so the guide,
    seat and throat are visible together. The outlet has a full round flange.
    """
    rows = [(STEM_X, STEM_Y, 272, 0)]
    for a in np.linspace(0, pi / 2, 17):
        rows.append((STEM_X + 17 * (1 - cos(a)), STEM_Y, 276 + 17 * sin(a), a))
    rows.extend(
        [(44, STEM_Y, 293, pi / 2), (72, -25, 293, pi / 2), (85, -25, 293, pi / 2)]
    )
    verts, faces = [], []
    samples = np.linspace(-1.10, 1.10, 25)
    profile = [(bore, a) for a in samples] + [(bore + 4, a) for a in reversed(samples)]
    count = len(profile)
    for i, (x, y, z, angle) in enumerate(rows):
        for j, (r, a) in enumerate(profile):
            verts.append(
                (
                    side * (x + r * sin(a) * cos(angle)),
                    y + r * cos(a),
                    z - r * sin(a) * sin(angle),
                )
            )
            if i:
                p = i * count + j
                q = i * count + (j + 1) % count
                faces.append((p - count, q - count, q, p)[::side])
    end = (len(rows) - 1) * count
    faces.extend([tuple(range(count))[::-side], tuple(range(end, end + count))[::side]])
    f.mesh(g, iron, verts, faces, (0, 0, 0), 0.3)
    ring(g, alloy, (side * 82, -25, 293), 16.5, bore, 22, "x")
    ring(g, steel, (side * 90, -25, 293), 21, bore, 6, "x")
    # A bore right through the guide clears the sliding stem.
    ring(g, bronze, (side * STEM_X, STEM_Y, 309), 7.2, 3.95, 20, "z")


def casting(exterior):
    g = part("casting")
    # The head face and gasket are open above the crown at top dead centre.
    ring(g, copper, (0, 0, 256.5), 68, 35.3, 3, "z", gap=2.36).rotation_euler.z = (
        0.94 - pi / 2
    )
    ring(g, forged, (0, 0, 264), 56, 35.3, 12, "z", gap=2.36).rotation_euler.z = (
        0.94 - pi / 2
    )
    block(g, alloy, (0, 37, 290), (153, 32, 54), 10)
    for i in range(5):
        block(g, alloy, (0, 33, 265 + 12 * i), (187, 47, 5), 2)
    for s in (-1, 1):
        x = STEM_X * s
        r = 14.5 if s < 0 else 11.5
        port(g, s, r - 3)
        ring(g, steel, (x, STEM_Y, 274), r + 1.4, r - 3, 4, "z")
        block(g, forged, (x, 9, 313), (22, 25, 11), 2)
        ring(g, alloy, (x, STEM_Y, 314.5), 12.8, 7.3, 9, "z")
        # Rocker pedestal and fixed spindle reach the back of the lever.
        block(g, alloy, (s * PIVOT_X, 14, 333), (19, 23, 52), 4)
        wheel(g, steel, (s * PIVOT_X, 0, 353), 4, 34)
        ring(g, forged, (s * PIVOT_X, 4.7, 353), 10, 4.1, 8)
        wheel(g, bronze, (s * PIVOT_X, 14, 355), 7, 21, "x")
    # Bore for the plug inclined towards the combustion chamber.
    # The earlier open-head illustration exposes the bore at a steeper
    # angle. When the plug arrives it shares the seated angle and centre.
    axis = PLUG_AXIS if exterior else Vector((-0.5, -sqrt(0.5), 0.5))
    hole = PLUG_SEAT if exterior else Vector((-46, -44, 304))
    plug = ring(g, alloy, hole - 6.5 * axis, 11, 6.5, 13, "z")
    plug.rotation_euler = axis.to_track_quat("Z", "Y").to_euler()
    bar(g, alloy, (-54, -35, 299), (-59, 10, 306), 6)
    # Small decompressor seat and passage, ahead of the two valve seats.
    ring(g, alloy, (0, -26, 291), 7, 4.2, 42, "z")
    block(g, alloy, (0, 6, 313), (8, 39, 9), 2)
    bar(g, alloy, (0, -25, 306), (0, -10, 312), 5)
    if exterior:
        g = part("casting")
        g["outer"] = True
        for m, z, r, b, h in (
            (copper, 256.5, 68, 35.3, 3),
            (forged, 264, 56, 35.3, 12),
        ):
            o = ring(g, m, (0, 0, z), r, b, h, "z", gap=tau - 2.36)
            o.rotation_euler.z = 0.94 + pi / 2
        # Stop the fin on either side of the plug recess. The two lower
        # fins follow the full width beneath the tip of the plug.
        for i in range(5):
            strips = [(-79, 18), (29, 118)] if i >= 2 else [(0, 176)]
            for x, width in strips:
                block(g, alloy, (x, -53, 265 + 12 * i), (width, 10, 5), 1.7)
        block(g, alloy, (0, -43, 277), (148, 13, 19), 3)
        for x, width in [(-70, 15), (23, 104)]:
            block(g, alloy, (x, -43, 311), (width, 13, 48), 3)
        for x in (-77, 77):
            block(g, alloy, (x, -2, 317), (10, 64, 27), 4)


def valve_train(side):
    s = side
    x = s * STEM_X
    r = 14.5 if s < 0 else 11.5
    valve = part("inlet" if s < 0 else "exhaust", (x, STEM_Y, SEAT_Z))
    turn(
        valve,
        steel,
        [
            (r, -2.5),
            (r, 1),
            (r - 3.2, 1),
            (6, 5),
            (3.7, 10),
            (3.7, 78),
            (0.02, 78),
            (0.02, -2.5),
        ],
        shaft=False,
        edge=0.22,
    )
    spring = part("spring", (x, STEM_Y, 319))
    coil(spring, blue, 0, 0, 3, 9.5, 22, 4, 1.5)
    ring(spring, steel, (0, 0, 1), 12.6, 4, 2, "z")
    ring(spring, alloy, (0, 0, 27), 12.6, 3.8, 4, "z")
    rocker = part("rocker", (s * PIVOT_X, STEM_Y, 353))
    for sign in (-1, 1):
        slab(
            rocker,
            forged,
            [(sign * x, z) for x, z in [(7, -4), (22, -3), (22, 3), (8, 7)][::sign]],
            5.8,
            edge=1.5,
        )
        wheel(rocker, steel, (sign * ARM, 0, 0), 4, 12)
    ring(rocker, forged, (0, 0, 0), 10, 4.1, 17)
    ring(rocker, steel, (0, -8, 0), 8, 4.1, 3)
    bolt(rocker, 0, -10, 0, 5)
    # Outer end reaches forward over the fins to the exposed pushrod.
    wheel(rocker, forged, (s * ARM, (PUSH_Y - STEM_Y) / 2, 0), 4, STEM_Y - PUSH_Y)
    wheel(rocker, steel, (s * ARM, PUSH_Y - STEM_Y, 0), 5, 12)
    if s == 1:
        for p in [spring, rocker]:
            for o in p.children:
                o["repeat"] = True
    return valve, spring, rocker


def decompressor():
    g = part("release")
    wheel(g, steel, (0, -26, 269), 5.4, 2, "z")
    wheel(g, steel, (0, -26, 296), 3.6, 54, "z")
    ring(g, bronze, (0, -26, 324), 7, 3.8, 25, "z")
    coil(g, blue, 0, -26, 315, 7.5, 17, 5, 1)
    wheel(g, forged, (0, -26, 339), 9, 6, "z")
    path(g, forged, [(0, -26, 339), (0, -26, 356), (0, -47, 358), (13, -50, 358)], 3)


def timing_gear(g, material, radius, teeth, bore, phase=0):
    """A 20° involute above the base circle. A small backlash keeps the
    approaching tooth clear of its partner's root throughout the rotation."""
    pitch = tau / teeth
    module = 2 * radius / teeth
    base = radius * cos(pi / 9)
    root = radius - 1.26 * module
    tip = radius + 0.95 * module
    ring(g, material, (0, 0, 0), root, bore, 15, e=0.34)

    def flank(r):
        u = sqrt(max(0, (r / base) ** 2 - 1))
        return u - atan2(u, 1)

    for i in range(teeth):
        middle = phase + i * pitch
        radii = [root - 0.4, *np.linspace(base, tip, 8)]
        points = []
        for side in (1, -1):
            for r in radii[::side]:
                a = middle + side * (0.232 * pitch + flank(radius) - flank(r))
                points.append((r * sin(a), r * cos(a)))
        slab(g, material, points, 7.5, edge=0.10)


def marks(g, radius, angle, pair=False):
    for offset in (-3, 3) if pair else (0,):
        x, y, z = polar((0, -9, 0), radius, angle + offset / radius)
        wheel(g, white, (x, y, z), 2.6 if pair else 3.05, 4)


def timing():
    a1 = atan2(*EXHAUST)
    a2 = atan2(INLET[0] - EXHAUST[0], INLET[1] - EXHAUST[1])
    ph = 1.5 * a1 - pi / 32
    pinion = part("small", (0, CAM_Y, 0))
    timing_gear(pinion, steel, 20, 16, 9)
    block(pinion, blue, (0, -8, 12), (4, 3, 5))
    marks(pinion, 13, a1, True)
    cams = {}
    for s, (cx, h) in CAM_SIDES:
        # Two fixed spindles on the near case half, beyond the revolving web.
        g = part("case")
        bar(g, forged, (s * 90, -51, 79), (cx, -51, h), 10)
        wheel(g, steel, (cx, -72, h), 6, 48)
        cam = part("outcam" if s == 1 else "incam", (cx, CAM_Y, h))
        timing_gear(cam, forged, 40, 32, 6.1, ph if s == 1 else 2 * a2 - ph - pi / 32)
        ring(cam, steel, (0, -8, 0), 33, 30, 3)
        if s == 1:
            marks(cam, 33, a1 + pi, True)
            marks(cam, 33, a2)
        else:
            marks(cam, 33, a2 + pi)
        lobe = joint(cam, (0, FOOT_Y - CAM_Y, 0), -pi / 4)
        # Straight tangents between a circular base and circular nose.
        tangent = acos((CAM_BASE - CAM_NOSE) / CAM_OFFSET)
        shape = [
            (r * sin(a), z + r * cos(a))
            for z, r, angles in [
                (CAM_OFFSET, CAM_NOSE, np.linspace(tangent, -tangent, 24)),
                (0, CAM_BASE, np.linspace(-tangent, tangent - tau, 52)),
            ]
            for a in angles
        ]
        slab(lobe, bronze, shape, 6, edge=0.18)
        bolt(cam, 0, -22, 0, 6)
        push = part("push", (0, FOOT_Y, 0))
        block(push, alloy, (cx, 0, h + CAM_BASE + 3), (41, 10, 6), 1.1)
        wheel(push, steel, (cx, 0, h + 41), 4.7, 39, "z")
        wheel(push, bronze, (cx, 0, h + 61), 6.5, 7, "z")
        bar(push, steel, (cx, 0, h + 61), (s * PUSH_X, PUSH_Y - FOOT_Y, 345), 3.8)
        wheel(push, steel, (s * PUSH_X, PUSH_Y - FOOT_Y, 345), 6, 6, "z")
        cams[s] = (cam, push)
    return pinion, cams


def oil():
    g = part("chest")
    # Recessed spindle and round seats in the cut-away cover. A central
    # opening leaves the crank end free to carry its worm.
    shell = block(g, alloy, (-12, -120, 0), (279, 22, 150), 10)
    f.cut(shell, 14, (0, -119, 0))
    for s, x, r in [(-1, -104, 29), (1, 78, 35)]:
        ring(g, forged, (x, -134, 23), r + 6, r, 7)
        gap = pi / 2 if s < 0 else -pi / 2
        arc(g, steel, (x, -144, 23), r + 6, r, 17, gap + 0.24, tau - 0.48)
        wheel(g, blue, (x, -132, 23), r, 4)
        ring(g, bronze, (x, -135, 23), 8, 4, 5)
    for x in [-135, -38, 108]:
        for z in [-59, 56]:
            bolt(g, x, -133, z)
    # The delivery and drain lines disappear through the section wall.
    for route in [
        [(-104, -135, -5), (-104, -135, -44), (-78, -135, -44)],
        [(-27, -136, -44), (0, -137, -44), (0, -137, -12)],
        [(82, -134, -8), (82, -134, -39), (107, -134, -47), (107, -112, -47)],
    ]:
        path(g, copper, route, 3.6, True)
    # A forked external feed reaches the two rocker spindle fittings.
    branch = (80, 0, 355)
    for route in [
        [
            (100, -135, 47),
            (120, -122, 94),
            (105, -80, 218),
            (80, -79, 304),
            branch,
            (53.5, 14, 355),
        ],
        [branch, (64, 34, 363), (-57, 34, 363), (-67, 23, 355), (-53.5, 14, 355)],
    ]:
        path(g, bronze, route, 4, True)["installed"] = True
    for s in (-1, 1):
        wheel(g, steel, (s * 53.5, 14, 355), 7, 8, "x")["installed"] = True
    # The worm is keyed to the crank, perpendicular to the spindle.
    extension = joint(g)
    wheel(extension, steel, (0, -124, 0), 8, 62)
    wheel(extension, bronze, (0, -140, 0), 10, 22)
    path(
        extension,
        steel,
        [
            (10 * cos(a), -151 + 22 * a / (tau * 3), 10 * sin(a))
            for a in np.linspace(0, tau * 3, 97)
        ],
        1.7,
    )
    wheel(extension, steel, (0, -154, 0), 12.5, 4)

    def pump_drive(k, keys, t):
        extension.rotation_euler.y = crank_angle(k, t)

    actions.append(pump_drive)
    g = part("shaft")
    bar(g, steel, (-105, -143, 23), (80, -143, 23), 4.6)
    for x in (-104, 78):
        wheel(g, bronze, (x, -145, 23), 5, 7)
    wheel(g, bronze, (0, -143, 23), 10, 48, "x")
    coil(g, steel, -24, -143, 23, 10, 48, 7, 1.5, "x")
    for name, x, w, r in [("feed", -104, 9, 28.6), ("return", 78, 18, 34.6)]:
        g = part(name)
        wheel(g, alloy, (x, -154, 23), r, 11)
        wheel(g, forged, (x, -160, 23), r - 5, 3)
        block(g, bronze, (x, -164, 23), (w, 8, 2 * r - 9), 2)
        bolt(g, x, -169, 27, 6)
    g = part("filter")
    ring(g, cream, (-73, -148, -44), 16, 5, 96, "x", e=1.5)
    for x in [-120, -26]:
        ring(g, steel, (x, -148, -44), 18, 5, 8, "x")
    for x in [-107, -39]:
        ring(g, tan, (x, -148, -44), 16.5, 15.8, 4, "x")


def motor(n):
    def revolve(key, keys, t):
        a = crank_angle(key, t)
        x, z, height = crank_pose(a)
        for o in (f.rod, f.bush):
            o.location = (x, 0, z)
            o.rotation_euler.y = -asin(x / 175)
        for o in (f.piston, f.rings, f.wrist):
            o.location.z = height
        f.fly.rotation_euler.y = a
        f.pin.location = (x, 0, z)
        f.pin.rotation_euler.y = a

    actions.append(revolve)
    if n != 3:
        bottom_end()
        barrel()
        if n >= 20:
            barrel(outer=True)
    if n == 2:
        return
    casting(n >= 20)
    trains = {s: valve_train(s) for s in (-1, 1)}
    decompressor()
    if n == 3:
        return
    pinion, cams = timing()

    def cycle(key, keys, t):
        a = crank_angle(key, t)
        pinion.rotation_euler.y = a
        for s, (cam, push) in cams.items():
            valve, spring, rocker = trains[s]
            cam.rotation_euler.y = -s * a / 2
            lift = cam_lift(a, s)
            push.location.z = lift
            rocker.rotation_euler.y = -s * asin(lift / ARM)
            valve.location.z = SEAT_Z - lift
            spring.scale.z = 1 - lift / 27

    actions.append(cycle)
    if n >= 5:
        oil()
