"""Induction, ignition and the transmission. Shafts are parallel in the open box."""

from math import acos, asin, atan2, cos, pi, sin, sqrt, tau

import numpy as np

from engine3d import PLUG_AXIS, PLUG_SEAT
from forge import alloy, blue, bronze, cut, forged, iron, slab, steel, turn
from motion import PRIMARY, crank_angle
from tools3d import (
    actions,
    arc,
    bar,
    block,
    bolt,
    coil,
    copper,
    finish,
    gear,
    joint,
    paint,
    part,
    path,
    polar,
    ring,
    rounded,
    rubber,
    tan,
    wheel,
    white,
)


def fuel(installed):
    base = joint(None, (-159, -25, 293) if installed else (0, 0, 0))
    if installed:
        base.scale = (0.91,) * 3
    # The front half of the throat and float bowl is cut away on this bench.
    g = part("body", parent=base)
    block(g, forged, (0, 20, 0), (139, 14, 52), 5)
    for s in (-1, 1):
        ring(g, alloy, (s * 69, 0, 0), 34, 19, 9, "x", 1.6)
        block(g, alloy, (s * 47, -5, 22), (42, 45, 8), 2)
        block(g, alloy, (s * 47, -5, -22), (42, 45, 8), 2)
        bolt(g, s * 47, -28, -20, 4.6)
        block(g, alloy, (s * 23, -5, 25), (10, 45, 92), 3)
    ring(g, alloy, (0, -5, 73), 30, 18, 9, "z", 1)
    wheel(g, blue, (0, -5, 83), 27, 10, "z")

    # A section through both seats leaves each needle visible on this
    # bench. The closed return uses the original casting.
    def section(parent, mat, centre, r, bore, length, bevel=0.55):
        obj = ring(parent, mat, centre, r, bore, length, "z", bevel, 0 if installed else 2.35)
        if not installed:
            obj.rotation_euler.z = -0.30

    section(g, alloy, (0, -5, -26), 19, 7.05, 18, 1)
    block(g, alloy, (32, 2, -30), (27, 45, 10), 2)
    if installed:
        block(g, alloy, (-32, 2, -30), (27, 45, 10), 2)
    else:
        # Cut the front lip away at the float valve.
        block(g, alloy, (-32, 13, -30), (27, 23, 10), 2)
        block(g, alloy, (-38, -9, -30), (15, 22, 10), 2)
    # The float arm turns on the body. Its bridge passes behind the needle jet.
    for y in [-19, 12]:
        block(g, alloy, (-36, y, -38), (12, 6, 10))
        ring(g, steel, (-36, y, -47), 6, 3, 6)
    section(g, bronze, (-24, -4, -35), 6, 3, 10)
    bowl = part("bowl", parent=base)
    block(bowl, alloy, (0, 20, -60), (102, 9, 48), 4)
    for x in [-47, 47]:
        block(bowl, alloy, (x, 0, -57), (9, 48, 45), 3)
        block(bowl, forged, (x, 0, -36), (13, 51, 4))
    block(bowl, alloy, (0, 0, -82), (102, 48, 10), 4)
    block(bowl, blue, (0, -21, -75), (86, 6, 5))
    wheel(bowl, bronze, (0, 0, -90), 10, 11, "z")
    g = part("float", parent=base)
    for x in [-24, 24]:
        block(g, bronze, (x, -4, -60), (28, 28, 20), 7)
        ring(g, bronze, (x, -4, -60), 11, 9, 29)
    wheel(g, steel, (-36, -4.5, -47), 2.98, 39)
    bolt(g, -36, -26, -47, 4)
    path(
        g,
        bronze,
        [(-36, -4, -47), (-24, -4, -47), (-19, 9, -47), (24, 9, -47), (24, -4, -47)],
        2,
    )
    for x in (-24, 24):
        bar(g, bronze, (x, -4, -47), (x, -4, -54), 3)
    bar(g, steel, (-24, -4, -47), (-24, -4, -33 if installed else -31), 2.9)
    g = part("jet", parent=base)
    section(g, bronze, (0, -5, -40), 7, 4, 56)
    section(g, bronze, (0, -5, -14), 10, 4, 6)
    for z in range(-64, -36, 5):
        section(g, forged, (0, -5, z), 7.3, 6.8, 1)
    slide = part("slide", parent=base)
    ring(slide, steel, (0, -5, 25), 17, 10, 49, "z")
    ring(slide, steel, (0, -5, 3), 11, 4, 5, "z")
    wheel(slide, blue, (0, -22, 31), 6, 1)
    needle = part("needle", parent=base)
    turn(
        needle,
        bronze,
        [(1, -52), (3.5, -11), (4, 5), (0.01, 5), (0.01, -52)],
        pos=(0, -5, 0),
        shaft=False,
        edge=0.14,
    )
    wheel(needle, bronze, (0, -5, 6), 5, 2, "z")
    if installed:
        # The cut across the VM24 is confined to chapter 6. The same casting
        # and bowl return with their near walls, drain and throttle adjuster.
        case = part("body", parent=base)
        ring(case, alloy, (0, 0, 0), 30, 19, 135, "x", 2)
        ring(case, alloy, (0, -5, 33), 29, 18, 72, "z", 2)
        wheel(case, steel, (0, -5, 94), 9, 14, "z")
        wheel(case, rubber, (0, -5, 103), 6, 8, "z")
        block(case, alloy, (0, -23, -23), (88, 23, 27), 6)
        block(bowl, alloy, (0, -20, -59), (100, 19, 51), 8)
        block(bowl, steel, (0, -32, -38), (106, 8, 6), 2)
        for x in [-44, 44]:
            bolt(bowl, x, -36, -46, 4)
        bolt(case, 0, -36, -15, 7, bronze)
        bar(case, bronze, (-35, -25, -19), (-40, -48, -8), 5)

        # Separate black filter housing on a frame bracket, with a removable
        # base held by the central stud. The bellows belongs to this housing.
        box = part("airbox")
        block(box, paint, (-313, -78, 221), (131, 95, 192), 19)
        block(box, paint, (-313, -77, 128), (132, 99, 14), 5)
        block(box, paint, (-316, -125, 240), (84, 5, 43), 2)
        # The mounting tongue is on the inboard face. Show this side
        # loose, then keep the same tongue behind the housing on the bike.
        block(box, steel, (-328, 58, 222), (36, 8, 90), 3)
        ring(box, alloy, (-328, 58, 277), 24, 11, 9)
        ring(box, iron, (-328, 63, 277), 15, 11, 4)
        wheel(box, steel, (-328, 65, 199), 10, 9)
        bolt(box, -314, -128, 142, 6)
        block(box, paint, (-297, 1, 221), (101, 107, 210), 14)
        block(box, paint, (-297, 1, 120), (104, 109, 14), 6)
        block(box, iron, (-297, 1, 129), (102, 108, 5), 2)
        wheel(box, steel, (-297, 1, 110), 12, 7, "z")
        for h in (159, 258):
            block(box, forged, (-350, 6, h), (20, 36, 25), 4)
            bolt(box, -349, -13, h, 8)
        ring(box, rubber, (-236, -25, 293), 32, 18, 28, "x")
        for x in [-245, -239, -233, -227]:
            ring(box, rubber, (x, -25, 293), 35, 30, 4, "x")
        ring(box, steel, (-225, -25, 293), 35, 31, 5, "x")
        bolt(box, -225, -60, 287, 4)

    def lift(k, keys, t):
        slide.location.z = needle.location.z = 13 * (1 - cos(t * tau))

    actions.append(lift)


def ignition(installed):
    pos = (-128, -101, 276)
    insulation = finish("Winding insulation", (0.235, 0.022, 0.011), 0.39, 0.028)
    coilbody = joint(None)
    g = part("core", parent=coilbody)
    if installed:
        # A sealed coil and a separate round contact-breaker cover.
        wheel(part("fine", parent=coilbody), paint, (-79, 0, 0), 44, 147, "z", 5)
        ring(part("thick", parent=coilbody), steel, (-79, 0, -5), 47, 43, 21, "z")
        block(g, blue, (-79, 54, -5), (50, 34, 21), 4)
        wheel(g, iron, (-79, 0, 75), 45, 12, "z")
        wheel(g, rubber, (-79, 0, 88), 15, 24, "z")
        for x in [-107, -51]:
            wheel(g, bronze, (x, 0, 86), 6, 14, "z")
        point_group = g = part("points", parent=coilbody)
        wheel(g, alloy, (32, 1, -67), 43, 38, e=4)
        wheel(g, alloy, (32, -25, -67), 45, 21, e=6)
        # A shallow spun cap sits over the contact breaker.
        rounded(g, alloy, (32, -33, -67), (43, 17, 43))
        link = path(
            g,
            rubber,
            [(-51, 0, 91), (-16, 0, 72), (-19, 0, -48), (-8, 0, -68)],
            4,
            True,
        )
    else:
        for i in range(7):
            block(g, iron, (-97 + i * 6, 0, 0), (5.4, 26, 134))
        for name, m, r, h, count, wire in [
            ("fine", copper, 30, 106, 28, 1.76),
            ("thick", insulation, 37, 71, 8, 3.65),
        ]:
            g = part(name, parent=coilbody)
            coil(g, m, -79, 0, -h / 2, r, h, count, wire)
        # Workshop supply shown only when the breaker and plug are both
        # fitted. The two high-current leads end at coil and breaker plate.
        supply = part("points")
        block(supply, rubber, (-178, 8, -16), (86, 70, 94), 5)
        block(supply, paint, (-178, 8, 31), (90, 73, 14), 4)
        block(supply, white, (-178, -28, -15), (58, 3, 21), 2)
        for x, material in [(-201, blue), (-155, insulation)]:
            wheel(supply, steel, (x, 8, 44), 7, 16, "z")
            wheel(supply, material, (x, 8, 51), 10, 7, "z")
        # Red side and black side carry matching polarity marks.
        for x, material in [(-199, blue), (-157, insulation)]:
            block(supply, material, (x, -31, -15), (14, 2, 4), 0.5)
        block(supply, insulation, (-157, -31, -15), (4, 2, 14), 0.5)
        positive = [(-155, 8, 52), (-146, 4, 77), (-121, 0, 78), (-115, 0, 64)]
        negative = [
            (-201, 8, 52), (-220, 10, 58), (-231, 13, -16),
            (-206, 13, -83), (-23, 12, -84), (4, 5, -78),
        ]
        path(supply, insulation, positive, 3, True)
        path(supply, rubber, negative, 3.5, True)
        # Bond the plug shell to the test circuit as well.
        bond = [(55, 5, -77), (103, 6, -72), (108, 5, -4), (97, 2, 5)]
        path(supply, rubber, bond, 2.7, True)
        # Binding post and insulated supply wire. The moving point connects to
        # the other end of the primary, the fixed point to the earthed plate.
        path(g, insulation, [(-42, 0, 35.5), (-61, -28, 48), (-115, 0, 62)], 3.4, True)
        wheel(g, rubber, (-115, 0, 57), 8, 10, "z")
        wheel(g, bronze, (-115, 0, 63), 6, 8, "z")
        g = part("points", parent=coilbody)
        path(g, insulation, [(-42, 0, -35.5), (-29, -20, -49), (3, -21, -39)], 3, True)[
            "connected"
        ] = True
        wheel(g, alloy, (32, 1, -67), 39, 14)
        wheel(g, rubber, (3, -12, -39), 8, 21)
        cam = joint(g, (32, -21, -67))
        wheel(cam, bronze, (0, 0, 0), 18, 11)
        wheel(cam, bronze, (0, 0, 13), 11, 10)
        wheel(cam, steel, (0, 9, 0), 7, 14)
        bolt(cam, 0, -7, 0, 7)
        arm = joint(g, (3, -21, -39))
        block(arm, steel, (29, 0, 2), (64, 14, 7), 2)
        wheel(arm, blue, (29, 0, -5), 5, 12)
        wheel(arm, bronze, (55, 0, -5), 5, 8, "z")
        bolt(arm, 0, -7, 0, 6)
        block(g, iron, (58, -13, -57), (13, 24, 10))
        wheel(g, steel, (58, -21, -50), 5, 4, "z")
    tip = joint(None)
    g = part("lead", parent=tip)
    loose_lead = [
        (-79, 0, 98 if installed else 65),
        (-67, 0, 109 if installed else 94),
        (-5, 0, 107),
        (58, 0, 98),
        (86, 0, 65),
    ]
    # The cable is in world coordinates, independent of the plug inclination.
    cable = part("lead")
    lead = path(cable, rubber, loose_lead, 6, True)
    wheel(g, rubber, (0, 0, 63), 14, 30, "z", 3)
    g = part("plug", parent=tip)
    wheel(g, white, (0, 0, 35), 9, 45, "z")
    for z in range(19, 46, 6):
        wheel(g, white, (0, 0, z), 12, 4, "z", 1.6)
    wheel(g, steel, (0, 0, 7), 16, 14, "z")
    wheel(g, forged, (0, 0, -10), 9, 21, "z")
    coil(g, alloy, 0, 0, -19, 9.5, 18, 7, 1.1)
    bar(g, bronze, (0, 0, -17), (0, 0, -27), 3)
    path(g, steel, [(8, 0, -16), (8, 0, -36), (0, 0, -36)], 2.1)
    flash = finish("Arc", (0.22, 0.72, 1), 0.2)
    bs = flash.node_tree.nodes.get("Principled BSDF")
    bs.inputs["Emission Color"].default_value = (0.19, 0.59, 1, 1)
    bs.inputs["Emission Strength"].default_value = 12
    spark = path(
        g, flash, [(0, -2, -25), (-4, -4, -30), (4, -4, -30), (0, -2, -36)], 2.1
    )
    fitted_lead = [
        (-170, -101, 328),
        (-166, -103, 348),
        (-141, -116, 362),
        (-70, -110, 357),
        PLUG_SEAT + PLUG_AXIS * 39,
    ]
    if installed:
        bracket = part("core")
        support = path(
            bracket, paint, [(-170, -73, 273), (-205, -67, 364), (-220, -4, 370)], 8
        )
        earth = path(
            cable,
            rubber,
            [
                (-109, -178, 149),
                (-109, -113, 221),
                (-138, -117, 274),
                (-155, -101, 324),
            ],
            3,
            True,
        )

    def fire(k, keys, t):
        if not installed:
            for obj in supply.children:
                obj.hide_render = k != "spark"
        mounted = installed and "framebare" in keys
        if installed:
            support.hide_render = not mounted or "core" not in keys
            earth.hide_render = not mounted or "lead" not in keys
            link.hide_render = mounted or "points" not in keys
            point_group.location = (-22, -154, -146) if mounted else (0, 0, 0)
            point_group.scale = (1.69, 1, 1.69) if mounted else (1, 1, 1)
        coilbody.location = pos if mounted else (0, 0, 0)
        coilbody.scale = (0.53 if mounted else 1,) * 3
        tip.location = PLUG_SEAT if mounted else (86, 0, 0)
        tip.scale = (0.6 if mounted else 1,) * 3
        tip.rotation_euler = (
            PLUG_AXIS.to_track_quat("Z", "Y").to_euler() if mounted else (0, 0, 0)
        )
        for pt, co in zip(
            lead.data.splines[0].bezier_points, fitted_lead if mounted else loose_lead
        ):
            pt.co = co
        spark.hide_render = k != "spark" or installed or not 0 < t < 0.12
        if installed:
            return
        # At first contact the two circles are 11 + 5 mm apart. Follow the
        # lobe with the roller; the points touch only when the roller is down.
        a = t * tau - acos((23**2 + 13**2 - 16**2) / (2 * 23 * 13))
        cam.rotation_euler.y = a
        low, high = 0, 0.35
        for _ in range(18):
            angle = (low + high) / 2
            x = 29 * cos(angle) + 5 * sin(angle) - 29 - 13 * sin(a)
            z = 29 * sin(angle) - 5 * cos(angle) + 28 - 13 * cos(a)
            if x * x + z * z < 16**2:
                low = angle
            else:
                high = angle
        arm.rotation_euler.y = -low

    actions.append(fire)


class Chain:
    """Pitch lines shared by both sprockets and by the roller animation."""

    def __init__(self, large, small, teeth, pinion, count, depth, rows=1):
        self.large, self.small = large, small
        self.teeth, self.pinion, self.count = teeth, pinion, count
        self.depth, self.rows = depth, rows
        dx, dz = small[0] - large[0], small[1] - large[1]
        distance = sqrt(dx * dx + dz * dz)
        tilt = atan2(dz, dx)
        # Solve for a whole even number of links in the illustrative wheelbase.
        # The workshop rear chain has 94 pitches. This drawing compresses the
        # distance between centres, so the radii and pitches shrink together.
        pitch = 2 * distance / (count - (teeth + pinion) / 2)
        for _ in range(32):
            r, R = pitch * teeth / tau, pitch * pinion / tau
            ang = asin((r - R) / distance)
            self.u, self.v = ang - tilt, pi - ang - tilt
            self.line = sqrt(distance**2 - (r - R) ** 2)
            self.short = R * (self.v - self.u)
            self.total = 2 * self.line + self.short + r * (tau + self.u - self.v)
            pitch = self.total / count
        self.pitch = pitch
        self.r, self.R = r, R

    def point(self, s):
        s %= self.total
        x, z = self.large
        X, Z = self.small
        y, r, R, u, v = self.depth, self.r, self.R, self.u, self.v
        if s < self.line:
            return (x + r * sin(u) + s * cos(u), y, z + r * cos(u) - s * sin(u))
        s -= self.line
        if s < self.short:
            return polar((X, y, Z), R, u + s / R)
        s -= self.short
        if s < self.line:
            return (X + R * sin(v) + s * cos(v), y, Z + R * cos(v) - s * sin(v))
        return polar((x, y, z), r, v + (s - self.line) / r)

    def sprocket(self, parent, material, bore, small=False):
        n, radius = (self.pinion, self.R) if small else (self.teeth, self.r)
        step = self.pitch
        # A roller at travel zero sits between teeth on the large sprocket.
        # Offset the other sprocket by the fractional pitch of the top run.
        phase = self.u + pi / n - (self.line / radius if small else 0)
        for row in range(self.rows):
            y = (row - (self.rows - 1) / 2) * step
            ring(
                parent,
                material,
                (0, y, 0),
                radius - step * 0.30,
                bore,
                step * 0.50,
                e=0.4,
            )
            for i in range(n):
                a = phase + i * tau / n
                block(
                    parent,
                    material,
                    polar((0, y, 0), radius - step * 0.05, a),
                    (step * 0.32, step * 0.50, step * 0.57),
                    0.65,
                ).rotation_euler.y = a

    def links(self, g, rear=False):
        step, count = self.pitch, self.count
        split = round((self.line * 1.5 + self.short) / step)
        links, connector = [], []
        half = step * (self.rows - 1) / 2
        for i in range(count):
            obj = joint(g)
            for side in (-1, 1):
                y = side * (half + step * (0.37 + 0.09 * (i % 2)))
                plate = block(
                    obj,
                    blue,
                    (step / 2, y, 0),
                    (step * 1.17, step * 0.10, step * 0.59),
                    0.45,
                )
                if i == split:
                    connector.append(plate)
            if self.rows == 2:
                block(
                    obj,
                    forged,
                    (step / 2, 0, 0),
                    (step * 1.1, step * 0.12, step * 0.60),
                    0.45,
                )
            wheel(obj, forged, (0, 0, 0), step * 0.30, 2 * half + step * 0.65)
            wheel(obj, steel, (0, -half - step * 0.44, 0), step * 0.215, step * 0.34)
            links.append(obj)

        def move(k, keys, t):
            phase = t * self.teeth if rear else crank_angle(k, t) * self.pinion / tau
            points = [self.point((i + phase) * step) for i in range(count)]
            if rear:
                for side in connector:
                    side.hide_render = "finalchain" not in keys or k == "finalchain"
            if rear and k == "finalchain":
                # Flex both loose ends about the last four pins, preserving pitch.
                for end, direction, bend in [(split, 1, 0.56), (split + 1, -1, 0.48)]:
                    for j in range(4):
                        idx = end - direction * (3 - j)
                        px, py, pz = points[idx - direction]
                        angle = self.v - bend * (j + 1) / 4
                        points[idx] = (
                            px + direction * step * cos(angle),
                            py,
                            pz - direction * step * sin(angle),
                        )
            for i, obj in enumerate(links):
                pos, nxt = points[i], points[(i + 1) % count]
                obj.location = pos
                obj.rotation_euler.y = atan2(pos[2] - nxt[2], nxt[0] - pos[0])

        actions.append(move)


PRIMARY_DRIVE = Chain((-274, 0), (0, 0), 56, 25, 100, -197, rows=2)
REAR_DRIVE = Chain((-730, -90), (-274, 0), 38, 16, 94, -135)


def rear_sprocket(group):
    plane = joint(group, (0, REAR_DRIVE.depth, 0))
    plane["chain_plane"] = True
    REAR_DRIVE.sprocket(plane, forged, 74)


def final_drive():
    output = part("case", (-274, REAR_DRIVE.depth, 0))
    REAR_DRIVE.sprocket(output, steel, 16, small=True)
    REAR_DRIVE.links(part("finalchain"), rear=True)
    return output


def clutch(n, axle):
    # A representative friction/steel pair shows both load paths. The spring
    # cap stays open between its bosses to reveal the six helical springs.
    drum = joint(axle)
    hub = joint(axle)
    g = part("basket", parent=drum)
    PRIMARY_DRIVE.sprocket(g, forged, 21)
    ring(g, iron, (0, -10, 0), 77, 21, 6)
    ring(g, steel, (0, -10, 0), 21, 13, 6)
    # Two teeth per slot make the freely turning basket periodic after
    # 50 pitches, while the disengaged hub stands still on the chain bench.
    for i in range(28):
        a = i * tau / 28
        block(g, alloy, polar((0, -26, 0), 75, a), (8, 30, 8), 1.2).rotation_euler.y = a
    g = part("friction", parent=drum)
    ring(g, forged, (0, -19, 0), 69, 40, 8)
    for i in range(28):
        a = i * tau / 28
        arc(g, tan, (0, -25, 0), 69, 40, 4, a, tau / 28 - 0.024)
        tab = a + pi / 28
        block(
            g, tan, polar((0, -21, 0), 73, tab), (6, 11, 11), 0.8
        ).rotation_euler.y = tab
    g = part("centre", parent=hub)
    ring(g, blue, (0, -27, 0), 29, 13, 27)
    for i in range(12):
        a = i * tau / 12
        block(
            g, blue, polar((0, -27, 0), 31.5, a), (7, 27, 8), 0.7
        ).rotation_euler.y = a
    ring(g, steel, (0, -41, 0), 26, 13, 3)
    g = part("steel", parent=hub)
    # One open sector shows the cork faces directly below the steel disc.
    ring(g, steel, (0, -30, 0), 60, 36, 6, gap=pi / 3)
    for i in range(12):
        a = (i + 0.5) * tau / 12
        if abs(a - (pi / 2 - 0.94)) > pi / 6:
            block(
                g, steel, polar((0, -30, 0), 33.5, a), (6, 6, 8), 0.6
            ).rotation_euler.y = a
    pressure = joint(hub)
    g = part("plate", parent=pressure)
    ring(g, alloy, (0, -37, 0), 62, 36, 8)
    wheel(g, steel, (0, -44, 0), 51, 6)
    for i in range(6):
        ring(g, iron, polar((0, -48, 0), 36, i * tau / 6), 11, 7, 3)
    g = part("cap", parent=hub)
    ring(g, alloy, (0, -70, 0), 45, 29, 5, e=1)
    for i in range(6):
        a = i * tau / 6
        x, y, z = polar((0, -49, 0), 36, a)
        spring = joint(g, (x, y, z))
        spring.rotation_euler.x = pi / 2
        coil(spring, bronze, 0, 0, 0, 8, 18, 4, 1.9)
        wheel(g, steel, (x, -58, z), 3, 29)
        bolt(g, x, -73, z, 6)
        if i % 2 == 0:
            block(
                g, alloy, polar((0, -70, 0), 19, a), (8, 5, 29), 1
            ).rotation_euler.y = a
    bolt(g, 0, -73, 0, 10)

    def rotate(k, keys, t):
        drum.rotation_euler.y = crank_angle(k, t) / PRIMARY
        hub.rotation_euler.y = 0 if k == "chain" else drum.rotation_euler.y
        pressure.location.y = -1.5 if k == "chain" else 0

    actions.append(rotate)


def primary():
    g = part("primary")
    # Make the two end arcs and their tangents one surface. Superimposed
    # slabs and discs used to leave two half-black circular faces.
    for m, y, d, r, R in [(alloy, -165, 18, 108, 76), (blue, -176, 4, 97, 65)]:
        a = asin((r - R) / 274)
        outline = []
        for x, radius, start, end in [(-274, r, a, a - pi - 2 * a), (0, R, pi - a, a)]:
            outline.extend(
                (x + radius * sin(t), radius * cos(t))
                for t in np.linspace(start, end, 36)
            )
        wall = slab(g, m, outline, d / 2, y, 1.5)
        for x in (-274, 0):
            cut(wall, 13.1, (x, y, 0))
    for x in [-274, 0]:
        ring(g, steel, (x, -181, 0), 21, 13.1, 6)
    # The shaft ends run right through the case, with a hollow clutch shaft.
    ring(g, steel, (-274, -190, 0), 12.95, 4, 94)
    wheel(g, bronze, (-274, -194, 0), 3.9, 102)
    crank = part("primary")
    wheel(crank, steel, (0, -199, 0), 12.5, 86)
    axle = joint(None, (-274, PRIMARY_DRIVE.depth, 0))
    clutch(11, axle)
    sprocket = part("sprocket", (0, PRIMARY_DRIVE.depth, 0))
    PRIMARY_DRIVE.sprocket(sprocket, bronze, 13, small=True)
    ring(sprocket, forged, (0, 0, 0), 21, 12.5, 24)
    wheel(sprocket, white, (0, -9, 25), 5, 4)
    PRIMARY_DRIVE.links(part("duplex"))
    rot = part("rotor")
    magnet = joint(rot)
    ring(rot, alloy, (0, -236, 0), 64, 43, 29)
    ring(magnet, steel, (0, -238, 0), 38, 12.5, 36)
    for a in np.arange(10) * tau / 10:
        block(
            rot, copper, polar((0, -251, 0), 52, a), (20, 16, 16), 4
        ).rotation_euler.y = a
    bolt(magnet, 0, -258, 0, 14)

    def roll(k, keys, t):
        crank.rotation_euler.y = sprocket.rotation_euler.y = magnet.rotation_euler.y = (
            crank_angle(k, t)
        )

    actions.append(roll)


def pinion(parent, material, x, z, count, bore, offset=0):
    # The two pitch radii of each pair sum to 66 mm. Leave room under
    # the mating tooth tip and taper each flank towards its tip.
    g = joint(parent, (x, 0, z))
    g.rotation_euler.z = -pi / 2
    r = count * 66 / 40
    ring(g, material, (0, 0, 0), r - 2.8, bore, 23)
    for j in range(count):
        a = (j + offset) * tau / count
        tooth = slab(
            g,
            material,
            [(-3, r - 3.6), (3, r - 3.6), (1.6, r + 2.4), (-1.6, r + 2.4)],
            11.5,
            edge=0.45,
        )
        tooth.rotation_euler.y = a


def gearbox(n):
    # Drawn from the open back. In the frame, the sleeve end points left
    # and the pedals and kick-start ratchet face the rider's right.
    box = joint(None)
    if n != 9:
        box.rotation_euler.z = -pi / 2
        box.location = (-274, 0, -33)
    if n >= 21:
        box.scale.x = -1
    g = part("gearcase", parent=box)
    block(g, alloy, (0, 62, 0), (238, 24, 181), 11)
    block(g, iron, (0, 49, 0), (208, 5, 158), 2)
    for s in (-1, 1):
        # Use a local Y axis through the bearings for the two bored walls.
        side = joint(g, (s * 108, 0, 0))
        side.rotation_euler.z = -pi / 2
        wall = block(side, alloy, (0, 0, 0), (111, 20, 175), 8)
        for h in (-33, 33):
            bore = 16 if s > 0 and h > 0 else 10
            cut(wall, 24, (0, 0, h))
            ring(side, steel, (0, 0, h), 24, bore, 27)
            ring(side, blue, (0, -s * 13.5, h), 20, bore + 3, 1)
        if s < 0:
            cut(wall, 6.1, (-46, 0, -54))
            cut(wall, 6.1, (35, 0, 10))
        for z in (-67, 67):
            bolt(g, s * 108, -57, z, 6)
        block(g, forged, (0, 0, s * 84), (208, 106, 12), 4)

    # Workshop manual, four-speed gearbox section. From the right end
    # the main gear has 15 teeth, the slider 18/21 and the sleeve 25.
    main = part("main", parent=box)
    ring(main, steel, (7, 0, 33), 9.96, 4, 272, "x")
    wheel(main, bronze, (7, 0, 33), 3.9, 276, "x")
    ring(main, forged, (107, 0, 33), 15.98, 10, 72, "x")
    pinion(main, alloy, -75, 33, 15, 10)
    pinion(main, alloy, 72, 33, 25, 16)
    for i in range(6):
        a = tau * i / 6
        bar(
            main,
            steel,
            (-63, 10 * sin(a), 33 + 10 * cos(a)),
            (59, 10 * sin(a), 33 + 10 * cos(a)),
            1.3,
        )
    lay = part("lay", parent=box)
    wheel(lay, steel, (-11, 0, -33), 9.98, 266, "x")
    for x, teeth in [(-75, 25), (-31, 22), (19, 19), (72, 15)]:
        pinion(lay, forged, x, -33, teeth, 10, 0.5 if teeth == 22 else 0)
    slider = part("slider", parent=box)
    ring(slider, blue, (-6, 0, 33), 17, 11, 54, "x")
    for x, teeth in [(-31, 18), (19, 21)]:
        pinion(slider, steel, x, 33, teeth, 11)
    for x in (-15, 3):
        ring(slider, blue, (x, 0, 33), 23, 17, 5, "x")
    fork = part("fork", parent=box)
    # The two pads run inside the groove on opposite sides of the sleeve.
    for side in (-1, 1):
        y = side * 21
        block(fork, bronze, (-6, y, 38), (12, 7, 19), 2)
        path(
            fork,
            bronze,
            [(-6, y, 39), (-6, y, 51), (-6, side * 12, 60), (-6, 0, 61)],
            5,
            True,
        )
    bar(fork, bronze, (-6, 0, 61), (-6, 0, 76), 6)
    wheel(fork, blue, (-6, 0, 73), 7, 106)
    bolt(fork, -6, -54, 73, 8)

    # Separate pivots attach to the right wall. The foot pads remain
    # the same rubber solids when the shorter heel lever is added.
    for name, y, z, end_y, end_z in [
        ("change", 46, -54, 144, -74),
        ("neutral", -35, 10, -100, -7),
    ]:
        g = part(name, parent=box)
        if n >= 21:
            # Sleeve through the closed gearbox end cover. Toe lever bends
            # outboard to the peg. The neutral finder stays close to the case.
            wheel(g, steel, (-165, y, z), 9, 83, "x")
            reach = -258 if name == "change" else -205
            end_y, end_z = (206, -47) if name == "change" else (-4, 2)
            path(
                g,
                steel,
                [
                    (-194, y, z),
                    (-210, y + 20, z + 21),
                    (reach, end_y - 29, end_z + 3),
                    (reach, end_y, end_z),
                ],
                8,
                True,
            )
            wheel(g, steel, (-197, y, z), 14, 19, "x", 3)
            block(g, rubber, (reach - 24, end_y, end_z), (59, 28, 19), 7)
            for u in range(-9, 10, 5):
                block(g, rubber, (reach - 24, end_y + u, end_z + 9), (54, 3, 3))
            continue
        ring(g, steel, (-128, y, z), 12, 6, 20, "x")
        wheel(g, bronze, (-133, y, z), 6, 40, "x")
        path(
            g,
            steel,
            [(-146, y, z), (-147, (y + end_y) / 2, end_z), (-148, end_y, end_z)],
            7,
            True,
        )
        wheel(g, steel, (-147, y, z), 12, 14, "x")
        block(g, rubber, (-165, end_y, end_z), (49, 30, 18), 6)
        for u in range(-10, 11, 5):
            block(g, rubber, (-165, end_y + u, end_z + 9), (43, 3, 3))

    if n == 9:
        return
    # The layshaft ends at Y=144. Its drive dog and the lever share this axis.
    g = part("ratchet", (-274, 134, -66))
    g.rotation_euler.z = pi
    gear(g, blue, (0, 0, 0), 30, 16, 17, 10)
    wheel(g, bronze, (0, -11, 0), 22, 7)
    block(g, alloy, (0, -16, 8), (12, 8, 36), 2).rotation_euler.y = 0.65
    wheel(g, steel, (0, -24, 0), 9, 24)
    g = part("kick")
    if n >= 21:
        g.scale.y = -1
        g.location.y = -52
        wheel(g, steel, (-274, 131, -66), 11, 86)
    path(
        g,
        steel,
        [(-274, 168, -66), (-309, 172, -16), (-292, 188, 89), (-307, 196, 112)],
        8,
        True,
    )
    wheel(g, steel, (-274, 170, -66), 14, 15)
    bar(g, rubber, (-307, 196, 112), (-307, 259, 112), 11)
    for y in range(199, 259, 7):
        wheel(g, rubber, (-307, y, 112), 12, 3)
    g = part("mount")
    for side in (-1, 1):
        y = 94 * side
        slab(g, blue, [(-217, -86), (-76, -75), (-78, 52), (-217, 38)], 6, y, 3)
        for x, z in [(-208, 18), (-97, 29), (-107, -59), (-208, -64)]:
            ring(g, alloy, (x, y + 6 * side, z), 11, 6, 6)
            wheel(g, steel, (x, y + 10 * side, z), 7, 11)
    for x, z in [(-208, 18), (-107, -59)]:
        bar(g, forged, (x, -94, z), (x, 94, z), 6)


def transmission(n):
    if n == 6 or n >= 18:
        fuel(n >= 18)
    if n == 7 or n >= 18:
        ignition(n >= 18)
    if n == 8:
        clutch(n, joint(None))
    if n in (9, 10, 11) or n >= 18:
        gearbox(n)
    if n == 11 or n >= 18:
        primary()
