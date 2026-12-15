"""Electrical equipment, dashboard and hand controls."""

from math import atan2, cos, pi, sin, sqrt

import numpy as np
from metal import (
    BLACK,
    BRASS,
    COPPER,
    CREAM,
    ENAMEL,
    GREY,
    INK,
    IRON,
    RED,
    RUBBER,
    SHADOW,
    TIN,
    UP,
    ZINC,
    X,
    radial,
    rx,
    rz,
)
from motor import armature


def accumulator(q):
    q.box(0, 0, 0, 87, 59, 48, SHADOW)
    q.box(0, 29, 0, 94, 8, 52, RUBBER)
    for x in [-34, 34]:
        q.disc(x, 32, 0, 6, 8, RED if x < 0 else BLACK, axis=UP)
    for x in [-20, 0, 20]:
        q.disc(x, 32, 0, 5, 6, BRASS, axis=UP)
    q.box(0, 0, 25, 60, 23, 2, CREAM)
    q.pen(-24, -6, 26, 42, 13, 0.1)


def starter(q):
    # Show the pinion and commutator at opposite ends of the same shaft.
    z = q.at((-54, 0, 0), X)
    if "a" in q:
        z.disc(0, 0, -28, 26, 46, ENAMEL, 20)
        for y in [18, -18]:
            z.box(0, y, -9, 55, 8, 42, IRON)
            for x in [-23, 23]:
                z.bolt(x, y, 13)
        z.disc(0, 0, -38, 22, 11, SHADOW, 5)
    if "b" in q:
        armature(z, start=-68)
    if "c" in q:
        z.disc(0, 0, 18, 25, 6, IRON, 15)
        for x in [-14, 14]:
            z.box(x, 0, 24, 11, 9, 8, BLACK)
        z.bolts(0, 0, 23, 19, 4, 2, BRASS, 0.8)
    if "d" in q:
        z.gear(0, 0, -66, 13, 12, 9, TIN, 0, 4)
        z.disc(0, 0, -52, 9, 12, IRON, 4)
        z.disc(0, 0, -49, 12, 4, ZINC, 5)
    if "h" in q:
        z.disc(0, 31, -8, 12, 24, IRON, 4)
        z.box(0, 22, 2, 19, 9, 21, ENAMEL)
        z.disc(0, 32, 10, 4, 17, BRASS)
        z.bolt(0, 32, 26)
        z.pipe([(0, 32, -8), (0, 38, -30), (0, 14, -47)], 2.5, IRON)
        for x in [-9, 9]:
            z.rod((0, 14, -47), (x, 0, -47), 2, ZINC)
    p = q.at((48, 0, 0))
    if "e" in q:
        p.box(0, 0, -18, 86, 58, 13, SHADOW)
        p.box(0, -23, 0, 91, 12, 48, RUBBER)
        for x in [-41, 41]:
            p.box(x, 0, 1, 5, 57, 45, SHADOW)
        p.box(0, 21, 22, 83, 5, 4, ENAMEL)
        for x in (-12.5, 12.5):
            p.box(x, 0, 0, 2, 51, 40, RUBBER)
    if "f" in q:
        for x in [-25, 0, 25] if "e" in q else [0]:
            p.box(x, 2, 3, 22, 47, 31, IRON)
            for j in range(-7, 10, 4):
                p.box(x + j, 3, 19, 2, 39, 3, TIN)
            p.box(x, 26, 2, 24, 7, 36, SHADOW)
            p.disc(x, 29, 8, 5, 6, BRASS, axis=UP)
            for dx in (-7, 7):
                terminal = RED if x + dx == -32 else BLACK if x + dx == 32 else TIN
                p.disc(x + dx, 29, -7, 4.5, 9, terminal, axis=UP)
    if "g" in q:
        # Two short intercell straps. The two free end posts stay separate.
        for x in [-12.5, 12.5] if "f" in q else [0]:
            p.box(x, 37, -7, 12, 4, 6, ZINC)
            for dx in (-5.5, 5.5):
                p.disc(x + dx, 34, -7, 5, 6, ZINC, 2, axis=UP)
    if "i" in q:
        p.pipe([(-32, 37, -7), (-42, 49, -7), (-66, 50, 1), (-79, 34, 0)], 4, RUBBER)
        p.disc(-32, 35, -7, 7, 5, COPPER, 4, axis=UP)
        p.disc(-80, 32, 0, 7, 5, BRASS, 4, axis=X)


def lamp(q, codes="abcd"):
    if "a" in codes:
        q.turn(
            [
                (0, -34),
                (8, -33),
                (17, -28),
                (24, -17),
                (26, -8),
                (26, 0),
                (23, 0),
                (21, -14),
                (16, -20),
                (0, -26),
            ],
            GREY,
        )
        q.disc(0, -32, -14, 6, 13, IRON, axis=UP)
        q.bolt(0, -31, -9)
        q.ink([(21, 8, -19), (23, 9, -12), (24, 8, -4)], 0.63)
    if "b" in codes:
        q.turn([(6, -23), (12, -21), (21, -13), (25, 2), (23, 2), (15, -10), (6, -16), (6, -23)], TIN)
    if "c" in codes:
        q.disc(0, 0, -27, 6, 14, BRASS)
        q.ball(0, 0, -9, 8, CREAM)
        q.ink([(-3, 2, -2), (0, 4, 0), (3, 2, -2)], 0.63)
    if "d" in codes:
        q.disc(0, 0, 0, 27, 6, ZINC, 22)
        q.ball(0, 0, 4, 23, CREAM, 1, 0.29)
        for x in range(-18, 20, 4):
            a = sqrt(22**2 - x * x)
            q.pipe(
                [(x, y, 4 + sqrt(23**2 - y * y - x * x) * 0.3) for y in np.linspace(-a, a, 9)], 0.35, TIN, 5
            )
        q.ink([(-13, 4, 9), (-9, 9, 10), (-3, 13, 10)], 1.45)
        q.bolt(0, -24, 4, 1.8)


def lamps(q, codes=None):
    """Tilt the forks and lever about the tube, with the screw held at the dashboard."""
    codes = q if codes is None else codes
    # Keep the lever on the driver’s side of the same full-width bar.
    spacing, foot, length, lever_x = 123, 98, 169, 70
    a = 0.19 * sin(q.t)
    pivot = q.at((0, -33, -14))
    moving = pivot.at(rot=rx(a))
    if "e" in codes:
        moving.disc(-spacing - 12, 0, 0, 4, 2 * spacing + 24, IRON, axis=X)
        for x in [-foot, foot]:
            pivot.disc(x - 6, 0, 0, 6, 12, SHADOW, 4, axis=X)
            pivot.box(x, -9, 0, 11, 12, 8, ENAMEL)
            pivot.box(x, -15, 0, 17, 3, 11, IRON)
            pivot.bolt(x, -9, 4)
    pivot = pivot.at((lever_x, 0, 0))
    lever = moving.at((lever_x, 0, 0))
    if "f" in codes:
        lever.box(0, -8, 0, 8, 17, 6, BRASS)
        for x in (-6, 4):
            lever.disc(x, -21, 0, 3.2, 2, BRASS, axis=X)
            lever.box(x + 1, -17, 0, 2, 8, 4, BRASS)
        lever.bolt(0, -6, 3, 1.8)
    # The trunnion travels with the lever. Its bore stays aligned to the
    # long screw, which turns in a fixed guide at the dash.
    rise, reach = 21 * (1 - cos(a)), length - 21 * sin(a)
    lean = -atan2(rise, reach)
    advance = length - sqrt(rise**2 + reach**2)
    screw = pivot.at((0, -21, -length), rx(lean) @ rz(advance * pi / 3))
    if "f" in codes:
        pivot.at((0, -21 + rise, -21 * sin(a)), rx(lean)).disc(0, 0, -6, 5, 12, COPPER, 2.8)
    if "g" in codes:
        screw.disc(0, 0, 0, 2.25, length + 13, ZINC)
        screw.coil(0, 0, length - 17, 2.4, 30, 5, IRON, 0.65)
    if "h" in codes:
        screw.disc(0, 0, -5, 9, 9, RUBBER)
        for t in np.arange(12) * pi / 6:
            screw.disc(8.6 * cos(t), 8.6 * sin(t), -4, 1.2, 7, SHADOW, n=8)
    for x in [-spacing, spacing] if "e" in codes else [0]:
        lamp(moving.at((x, 33, 14)), codes)


def face(q):
    # Join the circular edge to the rectangular odometer aperture. The
    # counters must belong to the mechanism, never to the loose dial.
    t = np.linspace(0, 2 * pi, 96, endpoint=False)
    x, y = np.cos(t), np.sin(t)
    # Split at y = -6 to leave both the centre bearing and the window open.
    window = 1 / np.maximum(np.abs(x) / 14.8, np.abs(y) / 4.5)
    for cy, hole in ((0, 2.5), (-14, window)):
        radius = -cy * y + np.sqrt(32**2 - (cy * x) ** 2)
        split = (-6 - cy) / np.where(np.abs(y) < 1e-9, 1e-9, y)
        radius = np.where(split > 0, np.minimum(radius, split), radius)
        edges = [(hole, 14), (radius, 14), (radius, 17), (hole, 17), (hole, 14)]
        p = q.at((0, cy, 0))
        p.skin([radial(r, t, z) for r, z in edges], CREAM, smooth=False)
    q.disc(0, 0, 13, 34, 7, IRON, 31)
    for j, t in enumerate(np.linspace(-0.59, pi + 0.59, 31)):
        d = q.at(rot=rz(t))
        d.box(27, 0, 17.5, 6 if j % 3 == 0 else 3, 1.3, 0.8, INK)
        if j % 6 == 0:
            d.disc(21, 0, 17, 1.45, 1, RED if j else INK, 0, 10)
    q.ink([(-8, -21, 17.6), (6, -21, 17.6)], 0.44, INK)


def mileage(q):
    q.box(0, -14, 7, 34, 10, 3, SHADOW)
    for sign in (-1, 1):
        q.box(sign * 21, -14, 7, 12, 4, 3, IRON)
        q.box(sign * 16, -14, 10, 3, 8, 7, SHADOW)
    q.disc(-17, -14, 11, 1.5, 34, ZINC, axis=X)
    for i in range(-2, 3):
        x = 5.7 * i
        q.disc(x - 2.6, -14, 11, 4.5, 5.2, TIN if i != 2 else RED, 1.5, 14, X)
        q.disc(x, -14, 15.4, 1.4, 0.5, INK, 0.75, 10)


DIAL_KMH = 90
CRUISE_KMH = 16  # About 10 mph.
# Teaching ratio. The same slow shaft drives the dial and both blades.
WORM_STARTS = 6
WHEEL_TEETH = 18
CABLE_TURNS = WHEEL_TEETH // WORM_STARTS
PINION_TEETH = 12
DRIVE_FRAMES = 180


def pointer(q, speed):
    angle = pi + 0.59 - 4.32 * speed / DIAL_KMH
    q.strip(0, 0, 21, 26, 2.4, angle, RED, 1.8)
    q.bolt(0, 0, 20, 3)


def road_motion(t):
    # Accelerate, cruise, coast to a stop. Integrating the same speed curve
    # drives the cable and one complete wiper cycle without reversing the shaft.
    ramp = 2 * pi / 3
    if ramp <= t <= 2 * ramp:
        return CRUISE_KMH, 1.5 * (t - ramp / 2)
    u = min(t, 2 * pi - t) * pi / ramp
    speed = CRUISE_KMH * (1 - cos(u)) / 2
    phase = (u - sin(u)) / 2
    return speed, phase if t < ramp else 2 * pi - phase


def bend(q, points, radius, paint):
    pts = np.array(points, float)
    for _ in range(3):
        a, b = pts[:-1], pts[1:]
        pts = np.vstack(
            (pts[0], np.stack((0.75 * a + 0.25 * b, 0.25 * a + 0.75 * b), 1).reshape(-1, 3), pts[-1])
        )
    # No coordinate axis stays clear of both bends. A diagonal reference
    # keeps the wire and sheath circular through both right angles.
    tangent = np.gradient(pts, axis=0)
    side = np.cross(tangent, [1, -1, 1])
    up = np.cross(tangent, side)
    side /= np.linalg.norm(side, axis=1)[:, None]
    up /= np.linalg.norm(up, axis=1)[:, None]
    angle = np.arange(16) * pi / 8
    q.skin(pts[:, None] + radius * (side[:, None] * np.cos(angle)[:, None]
                                   + up[:, None] * np.sin(angle)[:, None]), paint)


def speed_cable(q, core, installed):
    # In the bench cutaway the pinion at the gearbox end is drawn out
    # below the dial. On the shelf the incoming run passes behind the panel.
    lower = [(-26, -37, 0), (-26, -71, 0), (-80, -71, 0), (-80, -71, 20)]
    tail = q
    if installed:
        # Unfold the cable behind the shelf. The original ferrule and
        # brass gear turn down to meet the output shaft at the rear of
        # the gearbox. The centre of the gear is 31.5 along its spindle.
        lower = [(-26, -37, 0), (-26, -54, -28), (68, -55, -28),
                 (104, -98, -27), (104, -133, 21), (104, -217.5, 21)]
        tail = q.at((104, -229, 21), rx(pi / 2)).at((80, 71, -31.5))
    upper = [(-26, 26, 0), (-26, 48, 0), (-56, 48, 0), (-102, 20, 0),
             (-102, 0, 0), (-102, 0, 23)]
    for pts in (lower, upper):
        bend(q, pts, 2.6 if core else 4.6, TIN if core else RUBBER)
    if not core:
        # Section through the sleeve. Retain the rear lip between the
        # ferrules, leaving the rotating core and worm in full view.
        arc = np.linspace(0.57 * pi, 0.91 * pi, 12)
        lip = [(5.7, -32), (6.45, -32), (6.45, 24), (5.7, 24), (5.7, -32)]
        q.at((-26, 0, 0), UP).skin([radial(r, arc, y) for r, y in lip], IRON, False, False)
        for y in (-40, 24):
            q.disc(-26, y, 0, 6.6, 8, BRASS, 3, 6, UP)
        q.disc(-102, 0, 19, 7, 8, TIN, 3, 6)
        tail.disc(-80, -71, 15, 7, 8, IRON, 3, 6)
        return

    # A single rotating core is exposed between the two ferrules. The
    # wiper's hollow worm slips over this very shaft in the next chapter.
    _, phase = road_motion(q.t)
    turns = CABLE_TURNS * phase
    spindle = q.at((-26, -37, 0), UP @ rz(turns))
    spindle.disc(0, 0, 0, 2.6, 64, TIN)
    # The lay of the wire shows the core turning inside its stationary sheath.
    spindle.coil(0, 0, 4, 1.7, 58, 6, COPPER, 1.04)
    q.at((-102, 0, 26), rz(turns)).box(0, 0, 0, 4, 4, 10, IRON, 0.5)
    pinion = tail.at((-80, -71, 27), rz(-turns))
    pinion.disc(0, 0, -8, 3, 22, IRON)
    pinion.gear(0, 0, 0, 17, 9, PINION_TEETH, BRASS, hole=3)
    for angle in np.arange(3) * (2*pi/3):
        pinion.disc(9*cos(angle), 9*sin(angle), 10.7, 2.1, 0.4, SHADOW, n=14)
    pinion.disc(0, 0, 12, 4.5, 3, TIN, n=6)


def speedometer(q, installed=False):
    speed, phase = road_motion(q.t)
    if "h" in q:
        speed_cable(q, False, installed)
    if "g" in q:
        speed_cable(q, True, installed)
    q = q.at((-102, 0, 47))
    if "a" in q:
        q.disc(0, 0, -16, 34, 29, ENAMEL, 30)
        q.disc(0, 0, -18, 32, 4, IRON, 5)
        q.port(0, 0, -24, 9, 9, BRASS)
    if "b" in q:
        q.disc(0, 0, -20, 4, 14, IRON)
        rotor = q.at(rot=rz(CABLE_TURNS * phase))
        rotor.box(0, 0, -7, 30, 10, 7, RED)
        for x in (-17, 17):
            rotor.box(x, 0, -7, 4, 10, 7, TIN)
    if "c" in q:
        # Cut the front of the cup away on both sides of its central web.
        # Leave daylight around the rotor and a separate pointer spindle.
        q.disc(0, 0, -12, 28, 15, BRASS, 25)
        q.disc(0, 0, 3, 28, 1, COPPER, 25)
        q.box(0, 0, 2, 8, 52, 3, BRASS)
        q.disc(0, 0, 3, 6, 2, IRON)
        q.disc(0, 0, 5, 2, 16, ZINC)
        # A fixed bearing bridge carries the spindle above the rotor.
        q.disc(0, 0, 5, 4, 1.4, SHADOW, 2)
        for sign in (-1, 1):
            q.rod((sign * 3, 0, 5.7), (sign * 20, 23, 5.7), 0.92, IRON)
    if "d" in q:
        t = np.linspace(0, 6 * pi, 100)
        q.pipe(radial(2.5 + t * 0.36, t, 8), 0.68, ZINC)
        q.disc(0, 0, 6, 3, 4, IRON, 2)
        q.rod((9, 0, 8), (30, 0, 8), 1, ZINC)
        q.bolt(29, 0, 7, 1.8)
    if "i" in q:
        mileage(q)
    if "e" in q:
        face(q)
    if "f" in q:
        pointer(q, speed)


def wipers(q, codes=None, installed=False, hand=None):
    """The same cable, reduction and rocking arms on the shelf and on the bench."""
    codes = q if codes is None else codes
    _, phase = road_motion(q.t)
    span = 255
    if "h" in codes:
        instrument = q.at()
        instrument.keys = "abcdefghi"
        speedometer(instrument, installed)
    if "a" in codes:
        q.box(0, 0, -14, 71, 56, 10, ENAMEL)
        q.box(5, -26, 0, 58, 6, 31, IRON)
        q.disc(-26, -32, 0, 7, 10, IRON, 3.8, axis=UP)
        q.disc(0, 0, -11, 5, 17, ZINC)
        q.disc(-26, -23, 0, 3.6, 39, ZINC, 2.75, axis=UP)
        # Open up the lead so the worm stays in step with the wheel.
        drive = q.at((-26, -11, 0), UP @ rz(CABLE_TURNS * phase))
        for theta in np.arange(WORM_STARTS) * (2*pi/WORM_STARTS):
            drive.at(rot=rz(theta)).coil(0, 0, 0, 4.1, 22, 3 / WORM_STARTS, TIN, 1.4)
        for x in [-36, 32]:
            q.box(x, 0, 0, 6, 56, 27, IRON)
            for y in [-23, 23]:
                q.bolt(x, y, 14, 2)
        q.box(0, 28, 0, 13, 8, 26, IRON)
    # In the stationary cutaway the hand control is free of the worm
    # wheel. Only the eccentric, connecting rod and blades follow the knob.
    crank = phase if hand is None else hand
    x, y = 12 * cos(crank), 12 * sin(crank)
    if "b" in codes:
        q.gear(0, 0, -6, 23, 12, WHEEL_TEETH, BRASS, phase)
        if hand is None:
            q.disc(x, y, 6, 2.6, 10, TIN)
        else:
            q.rod((0, 0, 14), (x, y, 14), 2.7, BRASS)
            q.disc(x, y, 14, 2.6, 2, TIN)
    if "c" in codes:
        q.disc(0, 0, 8, 6, 5, IRON, 3)
        q.coil(31, -14, 14, 5, 27, 5, TIN, 1.4, UP)
        q.rod((31, 0, 14), (0, 0, 11), 2.5, IRON)
    if "d" in codes:
        q.disc(0, 0, 6, 3, 21, TIN)
        q.disc(0, 0, 25, 8, 9, RUBBER)
        if hand is None:
            q.ink([(-5, 0, 34), (5, 0, 34)], 0.65)
        else:
            # Enlarge the control face in this detail to make the turn legible.
            dial = q.at((0, 0, 33), rz(hand))
            dial.disc(0, 0, 0, 13, 6, RUBBER)
            dial.ink([(-9, 0, 6), (9, 0, 6)], 1.6)
            dial.disc(9, 0, 6, 2, 0.8, CREAM)
    dist = sqrt(x * x + (y - 30) ** 2)
    angle = atan2(y - 30, x) + np.arccos((dist**2 + 19**2 - 30**2) / (2 * dist * 19))
    u, v = 19 * cos(angle), 30 + 19 * sin(angle)
    if "b" in codes and "g" in codes:
        q.rod((x, y, 16), (u, v, 16), 2.6, IRON)
        q.bolt(x, y, 16, 2.4)
    if "g" in codes:
        q.rod((u, v, 20), (u + span, v, 20), 3.2, TIN)
        for j in (0, span):
            q.disc(u + j, v, 17, 5, 6, TIN, 2.7)
    for j in [0, span] if "g" in codes else [0]:
        # In the cabin the link stays inside the scuttle. The spindle
        # reaches through it to the blade on the sloping outer glass.
        # Keep the spindle above the reduction wheel and its outer end
        # at the base of the glass. Both arms sweep parallel to the pane.
        pivot = (j, 21.7, -24.5)
        p = q.at(pivot, rx(0.285) @ rz(angle + 0.14), 1.34)
        if "e" in codes:
            q.rod((j, 30, 4), pivot, 3, IRON)
            q.at(pivot, rx(0.285)).bolt(0, 0, 0, 6)
            if j:
                # The passenger spindle has its own foot beside the box.
                q.box(j, 13.6, 4.5, 13.6, 36.4, 13.6, IRON)
                q.disc(j, 30, 0, 8.2, 9.1, TIN)
            q.disc(j, 30, 4, 4.8, 20, IRON)
            q.rod((u + j, v, 24), (j, 30, 24), 3, SHADOW)
            q.disc(u + j, v, 16, 2.65, 9, IRON)
            q.bolt(u + j, v, 25)
            q.bolt(j, 30, 26)
            p.rod((0, 0, 0), (0, 74, 0), 2.8, ZINC)
        if "f" in codes:
            p.box(0, 74, 0, 12, 69, 6, BLACK)
            p.box(1, 74, 3, 4, 46, 2, IRON)
            p.bolt(0, 74, 5, 2)
