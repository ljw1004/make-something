"""Cycle parts and the assembled motorcycle in millimetres."""

from itertools import pairwise
from math import atan2, cos, pi, radians, sin, sqrt, tau

import bpy
import numpy as np
from mathutils import Vector

from forge import alloy, blue, bronze, forged, iron, mesh, slab, steel, turn
from motion import SECONDARY, brake_angles
from tools3d import (
    actions,
    arc,
    bar,
    block,
    bolt,
    coil,
    finish,
    glass,
    gold,
    joint,
    leather,
    paint,
    part,
    path,
    polar,
    red,
    ring,
    roots,
    rounded,
    rubber,
    tan,
    wheel,
    white,
)


def brake(c, section=False):
    """Twin leading shoes. The backplate separates the cams from their levers."""
    plate = part("brakeplate", c)
    ring(plate, alloy, (0, 0, 0), 95, 85, 8)
    ring(plate, steel, (0, 0, 0), 23, 12, 14)
    # Leave two windows on the brake bench to reveal the working faces.
    if section:
        for s in [-1, 1]:
            block(plate, alloy, (0, 0, s * 73), (53, 7, 29), 3)
            block(plate, alloy, (0, 0, s * 41), (12, 7, 45), 2)
    else:
        ring(plate, alloy, (0, 0, 0), 86, 22, 7, e=1.4)
    shoes, linings = part("shoe", c), part("lining", c)
    shafts = part("cam", c)
    pivots, levers, springs = [], [], []

    def pivot(group, x, z, moving):
        hinge = joint(group, (x, 0, z))
        moving.append(hinge)
        return joint(hinge, (-x, 0, -z))

    link = part("link", c)
    for s in [1, -1]:
        # One fixed heel and one flat-ended cam at each end of the plate.
        x, z = -s * 21, s * 70
        wheel(plate, bronze, (x, 11, z), 6.5, 26)
        bolt(plate, x, -5, z, 6)
        ring(plate, blue, (0, -3, z), 11, 6, 10)
        cams = pivot(shafts, 0, z, levers)
        wheel(cams, steel, (0, -2, z), 6, 25)
        block(cams, bronze, (0, 16, z), (20, 18, 19), 1)
        # Equal link radii turn both cams together. The lower arm takes the cable.
        bar(cams, steel, (0, -13, z), (47, -13, z - 6), 6)
        if s < 0:
            bar(cams, steel, (44, -13, z - 6), (85, -13, z - 11), 5)
            wheel(cams, bronze, (85, -13, z - 11), 8, 13)
        bolt(cams, 0, -18, z, 7)
        wheel(link, alloy, (47, -20, z - 6), 9, 10)
        bolt(link, 47, -26, z - 6, 6)
        # The iron abutment bears on the flat of the cam, with the pivot at
        # the other end. Springs are supplied on the pair of lined shoes.
        shoe = pivot(shoes, -x, -z, pivots)
        lining = pivot(linings, -x, -z, pivots)
        start = 0 if s > 0 else pi
        arc(shoe, alloy, (0, 16, 0), 81, 58, 18, start + 0.176, pi - 0.563)
        block(shoe, forged, (s * 16, 16, z), (12, 19, 18), 1)
        ring(shoe, steel, (-x, 16, -z), 10.5, 6.55, 19)
        arc(lining, tan, (0, 16, 0), 87.7, 81, 18, start + 0.22, pi - 0.50)
        for a in np.linspace(0.55, 2.60, 6):
            wheel(shoe, forged, polar((0, 6.6, 0), 68, a + start), 4, 1.5)
        spring = joint(shoes, (0, 0, s * 42))
        springs.append((spring, s * 42))
        coil(spring, steel, -31, 16, 0, 4, 62, 14, 1.55, "x")
        for end in [-1, 1]:
            bar(spring, steel, (end * 31, 20, 0), (end * 49, 19, 0), 2)
    bar(link, bronze, (47, -20, -76), (47, -20, 64), 3.8)

    def join(k, keys, t):
        moving = section and k == "frontbrake"
        arm, swing = brake_angles(t) if moving else (0, 0)
        for lever in levers:
            lever.rotation_euler.y = -arm
        # The link follows identical crank throws on the two parallel arms.
        link.location = Vector(c) + Vector(
            (
                47 * (cos(arm) - 1) + 6 * sin(arm),
                0,
                47 * sin(arm) - 6 * (cos(arm) - 1),
            )
        )
        for pivot_point in pivots:
            pivot_point.rotation_euler.y = swing
        for spring, z in springs:
            if t == 0:
                for o in spring.children:
                    o.hide_render = "shoe" not in keys or "lining" not in keys
            # Follow both anchors on the moving shoes.
            spring.location = (z * sin(swing), 0, z * cos(swing))
            dx = 21 + 28 * cos(swing) + 70 * sin(swing)
            dz = 70 * (cos(swing) - 1) - 28 * sin(swing)
            spring.scale.x = sqrt(dx**2 + dz**2) / 49
            spring.rotation_euler.y = -atan2(dz, dx)

    actions.append(join)


def drilled_band(g, radius, depth, width, holes, side=0):
    """Pierce one hole per angular sector in a web or a rim well.

    A sector is a rectangle unrolled into circumferential and axial (or
    radial) coordinates. Join the hole to its perimeter on both faces.
    """
    vertices, faces = [], []
    count = len(holes)
    for i, (a, offset, bore) in enumerate(holes):
        left = (holes[i - 1][0] - (tau if i == 0 else 0) - a) * radius * 0.5
        right = (
            (holes[(i + 1) % count][0] + (tau if i == count - 1 else 0) - a)
            * radius
            * 0.5
        )
        perimeter = [(left, -width), (right, -width), (right, width), (left, width)]
        index = len(vertices)
        for d in [-depth, depth]:
            for outer in [True, False]:
                for j in range(24):
                    start, end = perimeter[j // 6], perimeter[(j // 6 + 1) % 4]
                    u, v = (b + (e - b) * (j % 6) / 6 for b, e in zip(start, end))
                    if not outer:
                        t = (j - 3) * tau / 24 - pi / 2
                        u, v = bore * cos(t), offset + bore * sin(t)
                    if side:
                        pos = polar((0, side * 50 + d, 0), radius + v, a + u / radius)
                    else:
                        pos = polar((0, v, 0), radius + d, a + u / radius)
                    vertices.append(pos)
        for j in range(24):
            k = index + j
            m = index + (j + 1) % 24
            faces.extend(
                [
                    (k, m, m + 24, k + 24),
                    (k + 48, k + 72, m + 72, m + 48),
                    (k + 24, m + 24, m + 72, k + 72),
                ]
            )
            if j // 6 in (0, 2):
                faces.append((k, k + 48, m + 48, m))
    if not side:
        faces = [f[::-1] for f in faces]
    mesh(g, alloy, vertices, faces, (0, 0, 0), 0)


def mounted_fittings(parent, key):
    # Put long cables and rods in place only when the wheel meets the
    # chassis. They have no destinations on the returned wheel alone.
    def show(k, keys, t):
        for obj in parent.children:
            obj.hide_render = key not in keys or "framebare" not in keys

    actions.append(show)


def rear_drive(group, hub, c, n):
    from drive3d import rear_sprocket

    ring(hub, alloy, (0, -72, 0), 84, 77, 34)
    ring(hub, steel, (0, -72, 0), 27, 13, 34)
    pad, drum = part("rubber", parent=group), part("toothed", parent=group)
    slot = finish("Moulded rubber", (0.095, 0.085, 0.073), 0.47)
    for i in range(4):
        a = i * pi / 2
        arc(hub, alloy, (0, -72, 0), 78, 26, 34, a - 0.09, 0.18)
        # Each block has one slot cut in from the sprocket side. The vane
        # can slide axially out of the slot without disturbing the wheel.
        for y, d, start, span in [
            (-59, 8, 0.09, pi / 2 - 0.18),
            (-76, 26, 0.09, pi / 4 - 0.19),
            (-76, 26, pi / 4 + 0.10, pi / 4 - 0.19),
        ]:
            arc(
                pad,
                slot if y == -59 else rubber,
                (0, y, 0),
                76.7,
                27.3,
                d,
                a + start,
                span,
            )["repeat"] = bool(i)
        arc(drum, forged, (0, -77, 0), 74, 30, 26, a + pi / 4 - 0.10, 0.2)
    # Show the vanes on the back of the loose drum. Turn it round to
    # receive the brake plate, so both mating faces get their own view.
    if n == 14:

        def face(k, keys, t):
            drum.rotation_euler.z = pi if k == "toothed" else 0

        actions.append(face)
    rear_sprocket(drum)
    ring(drum, forged, (0, -93, 0), 76, 13, 6)
    ring(drum, alloy, (0, -121, 0), 74, 70, 50)
    ring(drum, steel, (0, -121, 0), 23, 13, 50)
    # The rotating drum slides over the stationary pair of rear shoes.
    fixed = part("rearplate", c)
    ring(fixed, steel, (0, -152, 0), 72, 13, 9, e=2)
    ring(fixed, forged, (0, -157, 0), 68, 64, 4)
    for i in range(2):
        arc(fixed, forged, (0, -122, 0), 64, 48, 27, i * pi + 0.1, pi - 0.2)
        arc(fixed, tan, (0, -122, 0), 69, 64, 27, i * pi + 0.2, pi - 0.4)
    ring(fixed, blue, (0, -160, 0), 25, 13, 14)
    wheel(fixed, steel, (0, -132, 57), 8, 53)
    wheel(fixed, steel, (0, -140, -57), 7, 65)
    path(fixed, bronze, [(0, -165, -57), (29, -166, -76), (69, -166, -79)], 6, True)
    bolt(fixed, 0, -171, -57, 9)
    bolt(fixed, 69, -171, -79, 7)
    bolt(fixed, 0, -161, 57, 8)
    if n >= 18:
        fixed = part("rearplate", c)
        mounted_fittings(fixed, "rearplate")
        wheel(fixed, steel, (0, -35, 0), 12.7, 356)
        bolt(fixed, 0, -212, 0, 15)
        # A separate torque anchor and pull rod. The drum can spin without
        # rotating either the brake plate or the pedal with it.
        bar(fixed, steel, (0, -165, 57), (65, -185, 9), 8)
        wheel(fixed, steel, (65, -189, 9), 10, 25)
        path(fixed, steel, [(69, -171, -79), (120, -184, -79), (385, -198, -46)], 4)
        bar(fixed, forged, (365, -199, -19), (385, -198, -46), 9)
        # The swept brake pedal passes below the chaincase and rises to
        # a tread just ahead of the rider's left footrest.
        path(
            fixed,
            steel,
            [
                (365, -199, -19),
                (332, -220, -45),
                (350, -333, -40),
                (525, -342, -37),
                (641, -353, 32),
            ],
            9,
            True,
        )
        block(fixed, forged, (644, -353, 36), (43, 60, 13), 4)
        for i in range(-2, 3):
            block(fixed, steel, (644 + i * 8, -353, 43), (4, 56, 3))
        bar(fixed, alloy, (365, -200, -19), (365, -86, -19), 10)


def roadwheel(front, c, n):
    group = joint(None, c)
    hub = part("hub" if front else "rearhub", parent=group)
    radius = 104 if front else 93
    ring(hub, forged, (0, 0, 0), 78 if front else 72, 13, 94, e=4)
    for s in (-1, 1):
        ring(hub, alloy, (0, s * 50, 0), radius - 8, 13, 10, e=2)
        holes = [(tau * (2 * i + int(s > 0)) / 40, 0, 3.2) for i in range(20)]
        drilled_band(hub, radius, 5, 8, holes, s)
    if front:
        ring(hub, alloy, (0, -69, 0), 95, 88.9, 28)
        ring(hub, steel, (0, -68, 0), 24, 13, 26)
        brake((c[0], c[1] - 88, c[2]))
        if n >= 18:
            axle = part("brakeplate", c)
            mounted_fittings(axle, "brakeplate")
            wheel(axle, steel, (0, 0, 0), 11.9, 338)
            bolt(axle, 0, -167, 0, 16)
            # The plate reacts against the lower slider, while the drum turns.
            bar(axle, forged, (-33, -92, 53), (-49, -137, 25), 9)
            path(
                axle,
                rubber,
                [
                    (-263, -76, 605),
                    (-153, -164, 450),
                    (-44, -184, 248),
                    (78, -144, 54),
                    (85, -101, -81),
                ],
                4,
                True,
            )
            path(
                axle,
                rubber,
                [(-300, 76, 637), (-170, 151, 412), (-63, 179, 145), (0, 76, 0)],
                4,
                True,
            )
    else:
        rear_drive(group, hub, c, n)
    rim = part("rim" if front else "hoop", parent=group)
    # Open channels on either side of the pierced well locate the beads.
    for s in (-1, 1):
        ring(rim, steel, (0, s * 26, 0), 245, 231, 7, e=1)
        ring(rim, alloy, (0, s * 31, 0), 255, 239, 5, e=2)
    holes = []
    for i in range(40):
        a = tau * i / 40
        s = 1 if i % 2 else -1
        outer = i % 4 < 2
        # Opposite tangential senses on each flange. The bends alternate
        # inside and outside to keep the crossing spokes on distinct paths.
        angle = a + (-1 if outer else 1) * tau * 4 / 40
        start = polar((0, s * (43 if outer else 57), 0), radius, angle)
        elbow = polar((0, s * (62 if outer else 38), 0), radius, angle)
        end = polar((0, s * 10, 0), 234, a)
        wire = part("spoke" if front else "wires", parent=group)
        path(wire, steel, [start, elbow, end], 2)
        wheel(wire, bronze, start, 4, 4)
        t = Vector(end).lerp(Vector(elbow), 0.105)
        bar(wire, bronze, tuple(t), end, 3.4)
        if i:
            for o in wire.children:
                o["repeat"] = True
        holes.append((a, s * 10, 5.8))
    valve = pi + tau / 80
    drilled_band(rim, 233, 2, 23, sorted(holes + [(valve, 0, 5.6)]))
    tyre = part("tyre" if front else "backtyre", parent=group)
    # The casing is hollow where the tube sits, with an open inner lip.
    turn(
        tyre,
        rubber,
        [
            (245, -26),
            (260, -29),
            (273, -44),
            (302, -45),
            (324, -33),
            (333, -14),
            (333, 14),
            (324, 33),
            (302, 45),
            (273, 44),
            (260, 29),
            (245, 26),
            (245, 20),
            (271, 35),
            (301, 35),
            (322, 12),
            (322, -12),
            (301, -35),
            (271, -35),
            (245, -20),
        ],
        edge=1,
    )
    for s in [-1, 1]:
        for r in [275, 286, 305]:
            ring(tyre, leather, (0, s * 44, 0), r, r - 4, 4, e=1)
    tube = part("tube", parent=group) if front else tyre
    turn(
        tube,
        rubber,
        [(277 + 40 * cos(t), 28 * sin(t)) for t in np.arange(40) * tau / 40],
        edge=0,
    )
    bar(tube, bronze, polar((0, 0, 0), 239, valve), polar((0, 0, 0), 201, valve), 4.4)
    if front:
        for i in range(-2, 3):
            r = 338 - 3 * i * i
            ring(tyre, rubber, (0, i * 13, 0), r, r - 7, 9, e=2)
    else:
        for a in np.arange(64) * tau / 64:
            for side in [-1, 1]:
                t = a + side * 0.017
                b = block(
                    tyre, rubber, polar((0, side * 15, 0), 329, t), (23, 33, 16), 3
                )
                b.rotation_euler.y = t
                b.rotation_euler.z = side * 0.21

    def spin(k, keys, t):
        # Equal rolling radii. The axles and brake plates stay on the frame.
        if k == "running":
            group.rotation_euler.y = t * tau

    actions.append(spin)


def chassis(n):
    if n in (19, 22, 23):
        tank(n)
    if n in (19, 20, 22, 23):
        from saddle import saddle

        saddle(n)
    reveal = installation(n) if n >= 20 else None
    if n in (15, 18, 21, 22, 23):
        suspension(n)
    if n in (16, 18, 21, 22, 23):
        frame(n)
    if n in (17, 18, 21, 22, 23):
        lamp(n)
    if n == 12:
        brake((0, 0, 0), section=True)
    if n in (13, 18, 21, 22, 23):
        roadwheel(True, (600, 0, -90) if n != 13 else (0, 0, 0), n)
    if n in (14, 18, 21, 22, 23):
        roadwheel(False, (-730, 0, -90) if n != 14 else (0, 0, 0), n)
    if n in (16, 18, 21, 22, 23):
        # The brake benches show the working faces. On the bike, both drums,
        # the rear chain and the longer end of each axle face the rider's left.
        left = joint(None)
        left.scale.y = -1
        for key in (
            "hub",
            "brakeplate",
            "cam",
            "shoe",
            "lining",
            "link",
            "rearhub",
            "rearplate",
            "arm",
            "damper",
            "springback",
            "stand",
        ):
            for node in roots.get(key, ()):
                while node.parent and node.parent != left:
                    node = node.parent
                node.parent = left
    return reveal


def indicator_pair(g, x, z, stem_y, forward):
    amber = finish("Amber lens", (0.64, 0.18, 0.018), 0.26, 0.07, 0.17)
    for side in (-1, 1):
        y = side * 191
        bar(g, rubber, (x, side * stem_y, z), (x, y, z), 10)
        wheel(g, paint, (x, y, z), 32, 62, "x", 12)
        wheel(g, steel, (x + forward * 28, y, z), 31, 6, "x", 2)
        wheel(g, amber, (x + forward * 37, y, z), 29, 17, "x", 6)


def mudguard(g, r, start, end, rear=False):
    # Rolled edges and curved cross-section over each tyre.
    verts = []
    faces = []
    for i, a in enumerate(np.linspace(start, end, 73)):
        for j, v in enumerate(np.linspace(-1.38, 1.38, 15)):
            verts.append(polar((0, 62 * sin(v), 0), r + 48 * cos(v), a))
            if i and j:
                k = i * 15 + j
                faces.append((k - 16, k - 1, k, k - 15))
    skin = mesh(g, paint, verts, faces, (0, 0, 0), 0)
    skin.modifiers.new("Rolled sheet", "SOLIDIFY").thickness = 5
    for f in skin.data.polygons:
        f.use_smooth = True
    for s in (-1, 1):
        path(
            g,
            alloy,
            [polar((0, 61 * s, 0), r + 10, a) for a in np.linspace(start, end, 70)],
            3,
        )
        path(
            g,
            gold,
            [polar((0, 58 * s, 0), r + 18, a) for a in np.linspace(start, end, 70)],
            1.6,
        )
        if rear:
            # Rear stays go up to the fixed seat rails, never to the hub.
            for a, end_x, end_z in [(-1.43, -142, 349), (0.90, 112, 402)]:
                bar(
                    g,
                    steel,
                    (end_x, s * 102, end_z),
                    polar((0, s * 60, 0), r + 15, a),
                    6,
                )
            bar(g, alloy, (0, s * 101, 408), (0, s * 42, 397), 6)
        else:
            for a in [start + 0.15, end - 0.18]:
                bar(g, steel, (0, s * FORK_Y, 0), polar((0, s * 60, 0), r + 15, a), 5)
    if rear:
        indicator_pair(g, -385, 46, 55, -1)
        block(g, paint, (-392, 0, 28), (42, 155, 122), 10).rotation_euler.y = -0.26
        block(g, red, (-422, 0, 68), (37, 115, 61), 14)
        block(g, iron, (-418, 0, -3), (12, 142, 58), 5)


# Shared datums for the two ends of the suspension and the steering head.
RAKE = -0.475
FORK_Y = 141
HEAD_Z = 677
STEM_X = -46
HEAD = (
    600 + STEM_X * cos(RAKE) + HEAD_Z * sin(RAKE),
    0,
    -90 + HEAD_Z * cos(RAKE) - STEM_X * sin(RAKE),
)


def suspension(n):
    x, z = (600, -90) if n != 15 else (0, 0)
    assembly = joint(None, (x, 0, z), RAKE)
    sliding = joint(assembly)
    # The plunger is attached to the lower slider. Its spring seat travels
    # inside the hollow stanchion, below a fixed seat in the top cap.
    for side in [-1, 1]:
        y = side * FORK_Y
        lower = part("sliderleg", (0, y, 0), sliding)
        if n == 15:
            # Expose only a short lower section, below the upper tube even
            # at maximum compression. The oil lies around the damper rod.
            slit = ring(lower, alloy, (0, 0, 93), 31, 21.6, 64, "z", 1, 1.80)
            slit.rotation_euler.z = 0.48
            ring(lower, alloy, (0, 0, 210), 31, 21.6, 170, "z", 1)
            oil = finish("Amber fork oil", (0.78, 0.235, 0.023), 0.19, 0.001)
            ring(lower, oil, (0, 0, 93.5), 21.5, 8.1, 65, "z", 0.1)
        else:
            ring(lower, alloy, (0, 0, 172), 31, 21.6, 246, "z", 2)
        wheel(lower, alloy, (0, 0, 46), 31, 30, "z", 3)
        ring(lower, blue, (0, 0, 295), 34, 21.6, 23, "z")
        ring(lower, steel, (0, 0, 310), 33, 21.6, 9, "z")
        ring(lower, forged, (0, 0, 0), 37, 12, 46, e=4)
        bar(lower, forged, (0, 0, 56), (0, 0, 290), 8)
        ring(lower, bronze, (0, 0, 290), 17.3, 5, 10, "z")
        for h in [37, 216]:
            block(lower, alloy, (-33, 0, h), (20, 36, 25), 6)
            bolt(lower, -31, -20, h, 7)
        tube = part("stanchion", (0, y, 0), assembly)
        gap = 2.25 if n == 15 else 0
        for m, h, radius, bore, length, opening in [
            (steel, 312, 21, 17.9, 226, 0),
            (steel, 530, 21, 17.9, 210, gap),
            (paint, 538, 34, 21.4, 224, gap),
        ]:
            top = ring(tube, m, (0, 0, h), radius, bore, length, "z", 1, opening)
            top.rotation_euler.z = 0.48
        for h in [432, 448, 639]:
            ring(tube, alloy, (0, 0, h), 36, 21, 8, "z")
        wheel(tube, forged, (0, 0, 640), 21.4, 10, "z")
        spring = part("coilleg", (0, y, 298.5), assembly)
        coil(spring, steel, 0, 0, 0, 13.4, 333, 24, 3.5)
    yoke = part("crown", parent=assembly)
    # Two through sockets rather than a solid bridge through the tubes.
    block(yoke, paint, (-11, 0, 561), (79, 210, 44), 10)
    ring(yoke, steel, (STEM_X, 0, 663), 23, 12, 226, "z")
    ring(yoke, steel, (STEM_X, 0, 579), 39, 23, 16, "z")
    for side in [-1, 1]:
        ring(yoke, alloy, (0, side * FORK_Y, 561), 45, 34.5, 49, "z")
        bolt(yoke, 11, side * FORK_Y - 38, 561, 9)
    fork = part("guard", parent=sliding, angle=-RAKE)
    mudguard(fork, 340, -1.56, 1.13)

    def bounce(k, keys, t):
        h = 36 * (1 - cos(t * tau)) if n == 15 else 0
        sliding.location.z = h
        for g in roots["coilleg"]:
            g.location.z = 298.5 + h
            # Scale from the lower end face of the spring.
            g.scale.z = 1 - h / 340
            g.location.z -= 3.5 * h / 340

    actions.append(bounce)


def steering(g):
    """Both sets of 19 balls share an axis with the fork stem."""
    neck = joint(g, HEAD, RAKE)
    ring(neck, paint, (0, 0, 0), 42, 26, 138, "z", 4)
    for side in [-1, 1]:
        race = part("race", HEAD, angle=RAKE)
        for z in [72, 88]:
            ring(race, steel, (0, 0, side * z), 45, 23.4, 6, "z")
        for i in range(19):
            a = i * tau / 19
            rounded(race, steel, (35 * cos(a), 35 * sin(a), side * 80), (5, 5, 5))
        # One bearing represents the pair on the bench. Fit both on the frame.
        if side < 0:
            for obj in race.children:
                obj["repeat"] = True


def frame(n):
    g = part("framebare")
    passenger_pegs(g)
    # Horn bracket clamps to the single front down tube.
    bar(g, paint, (182, 0, 201), (144, -51, 180), 9)
    wheel(g, paint, (143, -53, 180), 46, 37, e=9)
    ring(g, steel, (143, -73, 180), 42, 39, 6)
    wheel(g, iron, (143, -73, 180), 34, 8, e=3)
    bolt(g, 143, -80, 180, 7)
    # The engine and mounting plates complete the open lower loop.
    path(g, paint, [(184, 0, 504), (-70, 0, 412), (-326, 0, 349), (-382, 0, 0)], 26)
    path(
        g, paint, [(221, 0, 439), (168, 0, 125), (145, 0, -54), (114, 0, -79)], 21, True
    )
    bar(g, steel, (106, -33, -72), (106, 33, -72), 16)
    block(g, blue, (-353, 0, -45), (86, 31, 103), 7)
    for position in [(187, 0, 508), (223, 0, 439)]:
        rounded(g, paint, position, (21, 23, 19))
    steering(g)
    axle = (-730, -90)
    top = (-618, 312)
    for side in [-1, 1]:
        y = side * 102
        path(
            g, paint, [(-230, 0, 371), (-353, y, 352), (-638, y, 325), (-380, y, 0)], 16
        )
        path(g, paint, [(-638, y, 325), (-753, y, 317), (-872, y, 259)], 13)
        block(g, paint, (-381, y, -38), (85, 26, 138), 9).rotation_euler.y = -0.3
        bar(g, forged, (-381, 0, -35), (-381, y, -35), 17)
        # Each eye runs on a stud extending from the frame or the arm.
        # No rigid link runs from the main frame to the moving rear axle.
        rail_y = side * (194 if side < 0 else 111)
        shock_y = rail_y + side * 39
        arm = part("arm")
        bar(arm, paint, (-381, rail_y, -50), (-709, rail_y, -88), 18)
        ring(arm, steel, (-730, rail_y, -90), 31, 13, 36)
        ring(arm, alloy, (-381, rail_y, -50), 29, 14, 37)
        if side == -1:
            bar(arm, blue, (-381, -218, -50), (-381, 138, -50), 14)
            ring(arm, blue, (-381, 0, -50), 25, 14, 174)
        for (x, z), mount, start in [(top, g, y), (axle, arm, rail_y)]:
            # The frame is already oriented for the right view. The arm
            # and its lower studs turn over with the chain and both shocks.
            orient = -1 if mount == g else 1
            bar(
                mount,
                steel,
                (x, orient * start, z),
                (x, orient * (shock_y + side * 23), z),
                10.8,
            )
            bolt(mount, x, orient * (shock_y + side * 22), z, 13)
        dx, dz = top[0] - axle[0], top[1] - axle[1]
        length = sqrt(dx * dx + dz * dz)
        for key in ["damper", "springback"]:
            shock = part(key, (axle[0], shock_y, axle[1]), angle=atan2(dx, dz))
            if key == "damper":
                for h in [0, length]:
                    ring(shock, alloy, (0, 0, h), 25, 11, 39)
                ring(shock, steel, (0, 0, 145), 22, 12.4, 250, "z")
                wheel(shock, alloy, (0, 0, 309), 12, 192, "z")
                ring(shock, paint, (0, 0, 351), 40, 12, 92, "z", 5)
                for h in [63, 305]:
                    ring(shock, steel, (0, 0, h), 41, 12, 13, "z")
            else:
                coil(shock, steel, 0, 0, 76.5, 32, 215, 11, 7)
            if side > 0:
                for o in shock.children:
                    o["repeat"] = True
        # Swing both legs and the foot lever back around the frame pivot
        # for the ride. The parked bike still rests on the centre stand.
        stand = part("stand", (-302, 0, -102), angle=radians(55) if n == 23 else 0)
        path(
            stand,
            iron,
            [(0, 0, 0), (0, y, 0), (-63, y, -304), (-116, y, -323)],
            16,
        )
        block(stand, blue, (-93, y, -320), (95, 41, 12), 4)
        if side < 0:
            path(
                stand,
                steel,
                [(-88, y, -318), (-153, -223, -290), (-171, -231, -249)],
                9,
                True,
            )
    block(g, forged, (-319, 0, -99), (55, 84, 38), 6)
    guard = part("backguard", (-730, 0, -90))
    mudguard(guard, 367, -1.6, 1.33, True)


def instrument(g, centre, r, sweep, face):
    dial = joint(g, centre)
    wheel(dial, forged, (0, 0, -8), r - 5, 12, "z")
    ring(dial, steel, (0, 0, 0), r, r - 6, 10, "z", 2)
    wheel(dial, face, (0, 0, 0), r - 5, 3, "z")
    for i, a in enumerate(np.linspace(-2.28, 2.28, 19)):
        bar(
            dial,
            white,
            ((r - 9) * sin(a), (r - 9) * cos(a), 2),
            (
                (r - (16 if i % 3 == 0 else 12)) * sin(a),
                (r - (16 if i % 3 == 0 else 12)) * cos(a),
                2,
            ),
            1.25,
        )
    bar(dial, red, (0, 0, 3), ((r - 9) * sin(sweep), (r - 9) * cos(sweep), 3), 2.2)
    wheel(dial, bronze, (0, 0, 4), 4.2, 3.5, "z")


def lamp(n):
    base = joint(None, (362, 0, 568) if n != 17 else (0, 0, 0), -0.08)
    g = part("casque", parent=base)
    indicator_pair(g, 3, -45, 64, 1)
    # A hollow shell seats the reflector and a pair of pilot lamps.
    shell = turn(
        g,
        paint,
        [
            (31, -81),
            (66, -60),
            (96, -23),
            (107, 20),
            (105, 82),
            (94, 82),
            (98, 43),
            (90, -11),
            (62, -48),
            (26, -68),
        ],
        shaft=False,
        edge=3,
    )
    shell.rotation_euler.y = pi / 2
    ring(g, forged, (82, 0, 0), 106, 93, 8, "x", 1)
    for s in [-1, 1]:
        wheel(g, paint, (-17, s * 103, 53), 29, 107, "x", 7)
        wheel(g, alloy, (38, s * 103, 53), 25, 12, "x")
        rounded(g, glass, (44, s * 103, 53), (15, 22, 22))
        block(g, paint, (-75, s * 86, 5), (90, 43, 96), 13)
        bar(g, paint, (-84, s * 86, -5), (-63, s * FORK_Y, -64), 24)
    # Fork crown and steering stem support the rear bridge of the casting.
    block(g, paint, (-118, 0, 43), (100, 179, 42), 12)
    ring(g, steel, (-150, 0, 22), 27, 12, 30, "z")
    ring(g, paint, (-62, 0, 71), 56, 41, 59, "z", 3)
    ring(g, steel, (-62, 0, 101), 51, 41, 10, "z")
    wheel(g, paint, (-58, -82, 75), 35, 36, "z")
    instrument(g, (-58, -82, 95), 30, 0.0, forged)
    g = part("mirror", parent=base)
    cup = turn(
        g,
        steel,
        [
            (18, 18),
            (56, 35),
            (84, 64),
            (93, 88),
            (91, 94),
            (86, 90),
            (79, 66),
            (50, 40),
            (15, 26),
        ],
        shaft=False,
    )
    cup.rotation_euler.y = pi / 2
    ring(g, blue, (16, 0, 0), 25, 15, 24, "x")
    ring(g, forged, (89, 0, 0), 98, 91, 7, "x")
    # Dark ribs on the back of the bowl remain visible behind the lens.
    for a in np.arange(12) * tau / 12:
        path(
            g,
            blue,
            [
                (x, r * cos(a), r * sin(a))
                for r, x in [(26, 19), (56, 35), (84, 64), (93, 88)]
            ],
            2.5,
        )
    # A translucent globe lets the player see the filament and the bowl
    # behind the lens. The clear shell tints the transmitted light.
    clear = finish("Lamp glass", (0.19, 0.41, 0.51), 0.13, 0.02, 0.24)
    tree = clear.node_tree
    mix = tree.nodes.new("ShaderNodeMixShader")
    mix.inputs[0].default_value = 0.19
    transparent = tree.nodes.new("ShaderNodeBsdfTransparent")
    tree.links.new(transparent.outputs[0], mix.inputs[1])
    tree.links.new(tree.nodes["Principled BSDF"].outputs[0], mix.inputs[2])
    tree.links.new(mix.outputs[0], tree.nodes["Material Output"].inputs["Surface"])
    g = part("bulb", parent=base)
    wheel(g, bronze, (22, 0, 0), 14.9, 43, "x")
    for x in [6, 15, 24]:
        ring(g, forged, (x, 0, 0), 15, 13, 2, "x")
    ring(g, bronze, (34, 0, 0), 20, 13, 5, "x")
    rounded(g, clear, (64, 0, 0), (28, 24, 24))
    for s in [-1, 1]:
        bar(g, blue, (39, s * 5, 0), (69, s * 10, 0), 1.6)
    path(g, bronze, [(69, -10, 0), (71, -4, 5), (71, 4, -5), (69, 10, 0)], 2)
    g = part("lens", parent=base)
    ring(g, steel, (102, 0, 0), 103, 86, 18, "x", 3)
    ring(g, paint, (111, 0, 0), 98, 88, 4, "x", 1)
    rounded(g, clear, (105, 0, 0), (12, 87, 87))
    for y in range(-80, 81, 10):
        scale = sqrt(1 - (y / 87) ** 2)
        path(
            g,
            clear,
            [
                (105 + 12 * scale * cos(a), y, 87 * scale * sin(a))
                for a in np.linspace(-pi / 2, pi / 2, 25)
            ],
            1.8,
        )
    g = part("speedo", parent=base)
    instrument(g, (-62, 0, 111), 44, -2.12, iron)
    g = part("handle", parent=base)
    for s in [-1, 1]:
        path(
            g,
            steel,
            [
                (-127, 0, 82),
                (-125, s * 104, 83),
                (-167, s * 165, 157),
                (-221, s * 362, 176),
            ],
            12,
            True,
        )
        block(g, alloy, (-124, s * 63, 85), (46, 37, 39), 6)
        bar(g, rubber, (-192, s * 234, 163), (-228, s * 375, 176), 20)
        block(g, iron, (-195, s * 230, 165), (63, 45, 50), 7)
        # Both round mirrors are carried on the lever perches.
        path(
            g,
            steel,
            [
                (-188, s * 229, 178),
                (-182, s * 232, 235),
                (-170, s * 326, 308),
                (-162, s * 343, 341),
            ],
            6,
            True,
        )
        wheel(g, rubber, (-188, s * 229, 197), 10, 26, "z", 3)
        mirror = joint(g, (-162, s * 343, 350))
        mirror.rotation_euler.z = 0.23 * s
        wheel(mirror, paint, (0, 0, 0), 54, 22, "x", 10)
        wheel(mirror, steel, (-10, 0, 0), 52, 6, "x", 2)
        wheel(mirror, glass, (-14, 0, 0), 48, 3, "x", 1)
        path(
            g,
            alloy,
            [(-174, s * 222, 177), (-134, s * 254, 167), (-147, s * 353, 166)],
            6,
            True,
        )
        rounded(g, steel, (-147, s * 353, 166), (9, 9, 9))
        path(
            g,
            rubber,
            [(-176, s * 232, 163), (-30, s * 147, 164), (-29, s * 76, -51)],
            5,
            True,
        )


def tank(n):
    base = joint(
        None, (-100, 0, 511) if n != 19 else (0, 0, 0), -0.08 if n != 19 else 0
    )
    g = part("tankbody", parent=base)

    # Form the tank and lay the two gold lines on that same compound curve.
    def point(a, b):
        x = 253 * cos(a)
        u = sin(a) ** 0.86
        return (
            x,
            150 * u * (1 + 0.25 * cos(a)) * sin(b),
            123 * u * (1 + 0.34 * cos(a)) * cos(b) + 8 * cos(a),
        )

    verts = []
    faces = []
    for i, a in enumerate(np.linspace(0.002, pi - 0.002, 81)):
        for j in range(96):
            verts.append(point(a, tau * j / 96))
            if i:
                k = i * 96 + j
                l = i * 96 + (j + 1) % 96
                faces.append((k - 96, l - 96, l, k))
    faces.extend([tuple(range(96)), tuple(reversed(range(80 * 96, 81 * 96)))])
    o = mesh(g, paint, verts, faces, (0, 0, 0), 0)
    for p in o.data.polygons:
        p.use_smooth = True
    # Form an open tunnel above the sloping backbone. It must run out
    # through both ends of the lower face to allow fitting from above.
    tunnel = slab(
        g,
        paint,
        [(-270, -185), (270, -185), (270, 6), (15, -66), (-270, -124)],
        38,
        0,
        6,
    )
    tunnel.display_type = "WIRE"
    tunnel.hide_render = True
    forming = o.modifiers.new("Pressed tunnel", "BOOLEAN")
    forming.object = tunnel
    forming.operation = "DIFFERENCE"
    for side in [-1, 1]:
        for length, depth, r in [(1.235, 0.84, 3.2), (1.146, 0.69, 1.58)]:
            line = []
            for a in np.linspace(0, tau, 151)[:-1]:
                x, y, z = point(1.57 - length * cos(a), side * (1.59 + depth * sin(a)))
                line.append((x, y + side * 1.3, z))
            path(g, gold, line, r, closed=True)
    ring(g, forged, (78, 0, 130), 37, 27, 11, "z")
    ring(g, steel, (-161, -62, -72), 20, 14.6, 37, "z", 2)
    ring(g, forged, (-161, -62, -89), 20, 14.6, 6, "z")
    g = part("lid", parent=base)
    wheel(g, steel, (78, 0, 142), 41, 15, "z", 4)
    rounded(g, alloy, (78, 0, 149), (37, 37, 9))
    block(g, forged, (78, 0, 158), (29, 5, 2))
    g = part("tap", (-161, -62, -94), base)
    wheel(g, bronze, (0, 0, -13), 14.5, 51, "z")
    coil(g, steel, 0, 0, -28, 15, 24, 5, 1.9)
    path(g, bronze, [(0, 0, -26), (0, 0, -54), (28, 0, -59)], 6, True)
    bar(g, steel, (0, 0, -32), (-46, -13, -14), 6)
    bolt(g, 0, -17, -31, 10)
    for side in [-1, 1]:
        g = part("badge", (48, side * 155, 2), base)
        if side == 1:
            g.rotation_euler.z = pi
        for s in [-1, 1]:
            for j in range(3):
                w = 110 - j * 18
                z = 30 - j * 17
                slab(
                    g,
                    gold,
                    [
                        (s * 25, z - 14),
                        (s * w, z + 1),
                        (s * (w + 8), z + 15),
                        (s * 24, z + 1),
                    ][::s],
                    5,
                    0,
                    2,
                )
        rounded(g, gold, (0, -3, 0), (53, 10, 46))
        rounded(g, red, (0, -9, 0), (46, 10, 38))
        for r in [31, 35]:
            ring(g, gold, (0, -16, 0), r, r - 1.8, 3)
        # A small raised monogram on the enamel medallion.
        data = bpy.data.curves.new("Tank monogram", "FONT")
        data.body = "RE"
        data.size = 31
        data.align_x = "CENTER"
        data.align_y = "CENTER"
        data.extrude = 0.9
        data.bevel_depth = 0.5
        o = bpy.data.objects.new("Badge type", data)
        bpy.context.scene.collection.objects.link(o)
        o.parent = g
        o.location = (0, -20, 0)
        o.rotation_euler.x = pi / 2
        data.materials.append(gold)
        if side == 1:
            for o in g.children:
                o["repeat"] = True


def footrests():
    # Crossbar below the rear of the case. The pillion pegs have separate
    # folding pivots on the rear plates, clear of the swinging arm.
    g = part("rests")
    wheel(g, forged, (-174, 0, -101), 12, 525)
    for s in (-1, 1):
        slab(
            g,
            forged,
            [(-202, -67), (-146, -67), (-153, -125), (-194, -125)],
            7,
            87 * s,
            4,
        )
        bolt(g, -174, 87 * s - 7, -92, 10)
    for sign in [-1, 1]:
        y = sign * 258
        wheel(g, steel, (-174, y, -101), 22, 22)
        path(
            g,
            paint,
            [(-174, y, -101), (-189, y, -92), (-199, y, -69), (-199, sign * 272, -69)],
            14,
            True,
        )
        bolt(g, -174, y - 11, -113, 12)
        peg(g, sign, -199, 270, -69, 103)


def passenger_pegs(rear):
    # The pillion pivots are bolted to the fixed rear plates. The guard
    # mounts on the moving arm, inboard of the left peg bracket.
    for sign in (-1, 1):
        path(
            rear,
            paint,
            [(-384, sign * 102, 18), (-411, sign * 231, 62), (-474, sign * 229, -21)],
            12,
        )
        wheel(rear, forged, (-474, sign * 234, -21), 18, 43)
        peg(rear, sign, -474, 251, -21, 86)


def peg(mount, sign, x, inner, z, length):
    wheel(mount, steel, (x, sign * (inner + length / 2), z), 11, length + 9)
    wheel(mount, rubber, (x, sign * (inner + length / 2), z), 19, length, e=4)
    for i in range(4, length - 3, 9):
        wheel(mount, rubber, (x, sign * (inner + i), z), 22, 5, e=1.8)
    wheel(mount, steel, (x, sign * (inner + length + 2), z), 13, 4)
    bolt(mount, x, sign * (inner + length + 4), z, 8)


def chain_guard():
    # Channel over the top strand, rolled round the rear sprocket.
    g = part("chainguard")
    g["outer"] = True
    g.scale.y = -1
    rim = [
        (-730 - 111 * sin(t), -90 + 111 * cos(t)) for t in np.linspace(1.21, 0.10, 18)
    ]
    spine = rim + [(-393, 56)]
    for y in [-163, -107]:
        bottom = [(x + 12, z - 36) for x, z in reversed(spine)]
        slab(g, paint, spine + bottom, 2.5, y, 1.3)
        path(g, paint, [(x, y, z - 7) for x, z in spine], 3)
    for (x, z), (u, h) in pairwise(spine):
        block(
            g,
            paint,
            ((x + u) / 2, -135, (z + h) / 2),
            (sqrt((u - x) ** 2 + (h - z) ** 2) + 2, 59, 5),
            1,
        ).rotation_euler.y = -atan2(h - z, u - x)
    for x, z, h in [(-635, 6, -80), (-426, 36, -54)]:
        block(g, paint, (x, -180, (z + h) / 2), (19, 6, z - h), 2)
        wheel(g, steel, (x, -173, z), 7, 21)
        bolt(g, x, -184, z, 8)
        wheel(g, steel, (x, -196, h), 6, 35)
        bolt(g, x, -213, h, 8)


def electrical():
    # Earlier 12 V carrier, retaining strap and rubber terminal protection.
    # The later locking plated lid does not belong on a 2000 Standard.
    b = part("battery", (-333, -128, 201))
    block(b, paint, (0, 0, 0), (116, 100, 142), 9)
    block(b, paint, (0, 0, 64), (121, 104, 20), 5)
    block(b, paint, (0, 0, -74), (132, 114, 12), 4)
    block(b, paint, (0, 55, 0), (122, 8, 152), 3)
    for x in (-44, 44):
        bolt(b, x, -54, -63, 6)
    block(b, rubber, (0, -53, 0), (26, 9, 148), 4)
    block(b, steel, (0, -59, 0), (28, 6, 19), 3)
    block(b, rubber, (0, -63, 0), (20, 3, 11))
    for s in (-1, 1):
        wheel(b, red if s > 0 else alloy, (s * 38, 0, 78), 10, 12, "z")
        wheel(b, rubber, (s * 38, 0, 90), 13, 16, "z", 4)
    # A flexible cap hugs the top and turns down over the terminal ends.
    block(b, rubber, (0, 0, 95), (123, 108, 16), 7)
    for x in [-56, 56]:
        block(b, rubber, (x, 0, 83), (12, 100, 25), 5)
    block(b, rubber, (0, -48, 82), (118, 15, 21), 5)
    block(b, rubber, (0, -54, 81), (26, 8, 34), 3)
    block(b, rubber, (0, 0, 103), (26, 103, 6), 2)
    for z in (-47, 40):
        block(b, paint, (-13, 93, z), (65, 82, 17), 5)
    # The charging leads share a sleeved run down the rear mounting plate.
    earth = path(
        b,
        rubber,
        [(-38, 0, 91), (-49, 32, 107), (-31, 75, 87), (-24, 127, 13)],
        5,
        True,
    )
    live = path(
        b, rubber, [(38, 0, 90), (56, 30, 117), (99, 37, 134), (149, 27, 124)], 4, True
    )
    block(b, forged, (0, 66, -48), (77, 21, 41), 4)
    for h in range(-65, -30, 7):
        block(b, alloy, (0, 67, h), (78, 25, 3))
    charger = path(
        b,
        rubber,
        [
            (38, 0, 90),
            (47, 52, 48),
            (41, 72, -48),
            (56, 56, -116),
            (79, 34, -138),
            (173, 31, -155),
            (258, 47, -165),
            (310, 39, -145),
        ],
        5,
        True,
    )
    loom = path(
        b,
        rubber,
        [
            (38, 0, 90),
            (55, 36, 123),
            (112, 77, 175),
            (200, 100, 189),
            (315, 92, 226),
            (474, 93, 289),
            (535, 75, 347),
        ],
        6,
        True,
    )
    return earth, live, charger, loom


def installation(n):
    from drive3d import final_drive
    from exterior import cylinder_head, exhaust, outer, shell, timing_side

    output = final_drive()
    output["chain_plane"] = True
    footrests()
    chain_guard()
    earth, live, charger, loom = electrical()

    # Expose the two frame attachments during installation. The air cleaner
    # hangs from the rounded studs. The battery tray uses the tapped holes.
    intake_seat = part("framebare")
    block(intake_seat, forged, (-342, 11, 243), (53, 38, 115), 5)
    for height in (199, 277):
        wheel(intake_seat, alloy, (-328, 40, height), 23, 31)
        wheel(intake_seat, steel, (-328, 59, height), 10, 17)
        bolt(intake_seat, -328, -12, height, 13)
    battery_seat = part("framebare")
    block(battery_seat, steel, (-311, 61, 190), (97, 17, 35), 4)
    block(battery_seat, forged, (-285, 60, 217), (42, 19, 99), 5)
    for height in (189, 248):
        ring(battery_seat, alloy, (-285, 42, height), 18, 8, 23)

    exhaust()
    timing_side()
    cylinder_head()
    g = outer("barrel")
    for x in [-26, 26]:
        bar(g, alloy, (x, -70, 102), (x, -71, 303), 11)
    # The end arcs and tangents match the inner case. The primary cover
    # is an open-backed pressing, clear of both chains and the clutch cap.
    primary_cover = g = outer("covers")
    outline = []
    a = np.arcsin((108 - 76) / 274)
    for x, radius, start, end in [(-274, 108, a, -pi - a), (0, 76, pi - a, a)]:
        outline.extend(
            (x + radius * sin(t), radius * cos(t)) for t in np.linspace(start, end, 36)
        )
    m = len(outline)
    vertices = [(x, y, z) for y in [-167, -270, -285] for x, z in outline]
    faces = [
        (i + j, i + (j + 1) % m, i + (j + 1) % m + m, i + j + m)
        for i in [0, m]
        for j in range(m)
    ]
    faces.append(tuple(reversed(range(2 * m, 3 * m))))
    cover = mesh(g, alloy, vertices, faces, (0, 0, 0), 0)
    wall = cover.modifiers.new("Case wall", "SOLIDIFY")
    wall.thickness = 5
    lip = cover.modifiers.new("Rounded edge", "BEVEL")
    lip.width, lip.segments = 2, 3
    for y in [-171, -278]:
        path(g, steel, [(x, y, z) for x, z in outline], 3, closed=True)
    # Single central retaining nut and inspection plug (plate 04-65).

    shell(
        g,
        [
            (-318, -57),
            (-220, -75),
            (9, -49),
            (50, -9),
            (32, 46),
            (-135, 69),
            (-274, 82),
            (-340, 39),
        ],
        [(-284, 0), (-296, 4), (-305, 16), (-307, 25)],
    )
    bolt(g, -142, -309, 0, 16)
    wheel(g, steel, (-174, -309, 46), 14, 6, e=2)
    bar(g, iron, (-184, -313, 46), (-164, -313, 46), 2)
    # Keep the gearbox casting behind the primary. Close the inspection
    # face and give the oil reservoir and distributor their outside forms.
    g = outer("gearcase")
    block(g, alloy, (-335, 0, -33), (17, 239, 179), 7)
    block(g, alloy, (-268, 0, 60), (144, 208, 24), 9)
    wheel(g, forged, (-297, -58, 78), 22, 17, "z", 3)
    for x in (-322, -222):
        bolt(g, x, -119, 43, 8)
    # The returning unit still has the section used on the chain bench.
    # Restore the uncut casting with the covers. Its distributor seat
    # remains visible behind the moving drive in the final cutaway.
    casting = g = part("case")
    block(g, alloy, (-148, 0, 48), (98, 174, 109), 14)
    block(g, alloy, (-149, 0, 103), (104, 181, 14), 6)
    wheel(g, forged, (-166, -45, 120), 19, 24, "z")
    wheel(g, alloy, (-166, -45, 133), 23, 12, "z", 3)
    block(g, alloy, (-111, -68, 115), (51, 59, 67), 9)
    wheel(g, alloy, (-111, -95, 139), 26, 22)
    for x, z in [(-184, 93), (-109, 81), (-137, 44)]:
        bolt(g, x, -88, z, 6)
    mounts = part("framebare")
    for s in [-1, 1]:
        slab(
            mounts,
            paint,
            [(73, -83), (116, -108), (151, -69), (147, 15), (112, 43), (83, 10)],
            5,
            s * 63,
            4,
        )
        for x, z in [(102, -58), (113, 2), (132, -63)]:
            bolt(mounts, x, s * 63 - 6, z, 10)
    for o in mounts.children:
        o["installed"] = True
    throttle = path(
        part("body"),
        rubber,
        [
            (-159, -30, 385),
            (-146, -33, 392),
            (0, -45, 423),
            (155, -61, 476),
            (195, -66, 570),
            (215, -174, 675),
            (154, -230, 717),
        ],
        4,
        True,
    )
    fuel = path(
        part("body"),
        rubber,
        [(-195, -69, 286), (-211, -80, 285), (-224, -78, 320), (-220, -62, 348)],
        5,
        True,
    )
    # Screen the hidden internals without introducing new game items.
    internal = {
        "small",
        "push",
        "outcam",
        "incam",
        "release",
        "inlet",
        "exhaust",
        "spring",
        "rocker",
        "piston",
        "wrist",
        "bush",
        "rod",
        "rings",
        "fly",
        "pin",
        "bearing",
        "chest",
        "shaft",
        "feed",
        "return",
        "filter",
        "primary",
        "basket",
        "friction",
        "centre",
        "steel",
        "plate",
        "cap",
        "rotor",
        "sprocket",
        "duplex",
        "ratchet",
        "main",
        "lay",
        "slider",
        "fork",
    }
    outer = []
    inner = []
    for key, groups in roots.items():
        for group in groups:
            if group.get("outer", False):
                outer.extend(
                    (key, o)
                    for o in group.children_recursive
                    if o.type in ("MESH", "CURVE")
                )
            elif key in internal:
                inner.extend(
                    (key, o)
                    for o in group.children_recursive
                    if o.type in ("MESH", "CURVE") and o.display_type != "WIRE"
                )

    def reveal(k, keys, t, cut=False):
        mounted = "framebare" in keys or (n == 21 and k == "enclosed")
        # The workshop presents the open primary to the player. Once
        # mounted, that whole face sits on the far side of the engine.
        primary_cover.scale.y = -1 if mounted else 1
        covered = "covers" in keys
        capped = "rockercap" in keys
        for o in casting.children:
            o.hide_render = not covered or "case" not in keys
        for key, o in outer:
            o.hide_render = (
                cut
                or key not in keys
                or (key in {"barrel", "casting", "base", "rockercap"} and not capped)
                or (key == "rockercap" and k == "rockercap" and o.get("repeat"))
                or (
                    key not in {"barrel", "casting", "base", "rockercap", "chainguard"}
                    and not covered
                )
                or (key in {"case", "chest", "gearcase"} and not mounted)
                or (k == "enclosed" and o.get("cable", False))
            )
        for key, o in inner:
            if key == "chest" and o.get("installed", False):
                o.hide_render = key not in keys
                continue
            o.hide_render = (
                key not in keys
                or (
                    not cut
                    and (
                        capped
                        if key
                        in {
                            "spring",
                            "rocker",
                            "inlet",
                            "exhaust",
                            "release",
                            "push",
                            "piston",
                            "rings",
                            "wrist",
                        }
                        else covered
                    )
                )
                or (
                    cut
                    and key
                    in {
                        "primary",
                        "rotor",
                        "chest",
                        "shaft",
                        "feed",
                        "return",
                        "filter",
                        "ratchet",
                        "cap",
                        "plate",
                    }
                )
            )
        # Open the right end with the gearbox. Otherwise the projected
        # clutch would have to turn through the kick crank and heel lever.
        for control in ("kick", "change", "neutral"):
            for obj in roots[control][0].children:
                obj.hide_render = control not in keys or cut
        for seat, item in ((intake_seat, "airbox"), (battery_seat, "battery")):
            for obj in seat.children:
                obj.hide_render = n != 21 or "chainguard" not in keys or item in keys
        carrier = roots["battery"][0]
        carrier.location.y = 128 if mounted else -128
        carrier.scale.y = -1 if mounted else 1
        throttle.hide_render = not mounted or "body" not in keys
        earth.hide_render = charger.hide_render = loom.hide_render = (
            not mounted or "battery" not in keys
        )
        live.hide_render = "battery" not in keys or "core" not in keys
        fuel.hide_render = "body" not in keys or "tap" not in keys
        output.rotation_euler.y = t * tau * SECONDARY
        # Project both drives onto the exposed side for the demonstration.
        output.location.y = -135 if cut else 135
        for group in roots["finalchain"]:
            group.scale.y = 1 if cut or not mounted else -1
        for group in roots.get("toothed", ()):
            for child in group.children:
                if child.get("chain_plane"):
                    child.location.y = 135 if cut else -135

    actions.append(reveal)
    return reveal
