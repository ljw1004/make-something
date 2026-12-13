from math import cos, pi, sin

from later.ch09 import circle, tooth_profile
from later.ch11 import (
    AXIS,
    CASE,
    CLUSTER,
    INPUT,
    LOWER_FIXED,
    OUTPUT,
    REVERSE,
    SECOND,
    THIRD,
    helical,
    rotation,
)
from later.workshop import m, r, slide, turn

SYNCHRO_X = -240
FIRST_NEUTRAL = -402
GEARBOX = "Four-speed gearbox"
SELECTOR = "Selector assembly"
LOW_SELECTOR = "First and second gear selector"
SLEEVE = "Gear-changing sleeve"
HUB = "Synchroniser hub"
RING = "Brass speed-matching ring"
FORK = "Gear selector fork"
RODS = "Linked selector rods"
LOW_HUB = "Hub and steel ring for second"
FIRST = "Sliding first gear"
UP_SYNCHRO = "Third and fourth synchroniser"

SOURCE = (
    f"""
hub = metal(extrude2d({tooth_profile(32, 26.7, 29, phase=0.02)},-12,12,
  holes=[{tooth_profile(20, 14.2, 16.7)}]))
sleeve_teeth = iron(extrude2d({circle(33.5)},-11.5,11.5,
  holes=[{tooth_profile(32, 27.4, 29.6, phase=0.02)}]))
_teeth = extrude2d({tooth_profile(32, 28.5, 31)},-3.2,3.2,holes=[{circle(25.5)}])
baulk_teeth = brass(_teeth)
second_teeth = metal(_teeth)
"""
    + """
sleeve_groove = iron(revolve([(31.1,-13.5),(35.6,-13.5),(36.3,-12),(36.3,-6),
  (32.9,-5),(32.9,5),(36.3,6),(36.3,12),(35.6,13.5),(31.1,13.5),(31.1,-13.5)],segs=84))
_cone = revolve([(23,5.7),(27,5.7),(29.1,3),(29.1,-4),(26.3,-5),(25.6,-4),
  (23,5.7)],segs=72)
baulk_cone = brass(_cone)
second_cone = metal(_cone)
low_hub = metal(revolve([(15.8,-18),(24,-18),(26,-16),(27.3,-11),(27.3,12),
  (22,16),(15.8,16),(15.8,-18)],segs=76))
low_sleeve = iron(revolve([(25.3,-19),(42,-19),(42,-14),(35,-12),(35,-5),(42,-3),
  (43,0),(43,10),(25.3,10),(25.3,-19)],segs=72))
fork_prongs = brass(revolve([(32.9,-3.4),(41.8,-3.4),(43,-2.1),(43,2.1),(41.8,3.4),
  (32.9,3.4),(32.9,-3.4)],segs=88) | cut(box(100,48,14,at=(0,-26,0))))
fork_web = brass(extrude2d([(-5,35),(8,32),(19,42),(24,66),(15,73),(4,72),(-1,53)],-4,4)
 | cut(cyl(6.2,12,z0=-6,at=(16,66,0),segs=44)))
fork_eye = brass(pipe(11,6.2,11.5,z0=-5.75,segs=44))
fork_foot = brass(box(10,8,8))
rail = metal(cyl(5.9,317,z0=-158.5,segs=48) | cut(box(14,7,7,at=(0,-5,-68)))
  | cut(box(14,7,7,at=(0,-5,-43))) | cut(box(14,7,7,at=(0,-5,-18))))
rail_head = metal(box(17,17,20) | cut(box(9,20,6,at=(5,0,0))))
rail_brace = alloy(box(13,95,15))
interlock = brass(cyl(4.4,15,z0=-7.5,segs=24) | rot(90,0,0))
gear_tower = alloy(loft([(0,[(-36,-43),(39,-43),(41,43),(-34,43)]),
  (10,[(-28,-33),(31,-33),(26,36),(-23,36)]),(29,[(-19,-20),(18,-20),(18,20),(-19,20)])])
  | cut(cyl(12,38,z0=-4,segs=48)))
lever_ball = metal(sphere(11.8,segs=48))
gear_stick = metal(tube([(10,16,-35),(2,3,-20),(0,0,11),(2,0,34),(-8,1,66),(-33,2,122),
  (-48,3,172),(-52,3,183)],r=4.6))
gear_knob = black(revolve([(0,-14),(12,-14),(16,-11),(20,-4),(22,1),(21,8),(18,15),
  (13,19),(0,20)],segs=60))
gear_badge = ivory(cyl(11,1.4,z0=19.5,segs=36))
"""
    + helical("first_teeth", 54, 54, 17, 40.8, 0, material="iron")
)

PX = 0.59
EYE = (-5, -9, 7)
SCALE = {
    SLEEVE: 1.2,
    HUB: 1.2,
    RING: 1.2,
    "Hub awaiting brass rings": 1.2,
    UP_SYNCHRO: 1.2,
    FIRST: 0.79,
    LOW_HUB: 0.79,
    LOW_SELECTOR: 0.79,
}


def axial(mesh, x, flip=False):
    return m(mesh, at=(x, 0, 0), rot=(0, -90, 0) if flip else AXIS)


# Keep the subcomponents named independently through the operating reward.
GEAR_TRAIN = [
    r(f"11:{CASE}"),
    r(f"11:{LOWER_FIXED}"),
    r(f"11:{CLUSTER}"),
    r(f"11:{SECOND}"),
    r(f"11:{THIRD}"),
    r(f"11:{INPUT}"),
    r(f"11:{OUTPUT}"),
    r(f"11:{REVERSE}"),
]
ITEMS = {
    SLEEVE: [axial("sleeve_groove", SYNCHRO_X), axial("sleeve_teeth", SYNCHRO_X)],
    HUB: [axial("hub", SYNCHRO_X)],
    RING: [axial("baulk_teeth", SYNCHRO_X - 16), axial("baulk_cone", SYNCHRO_X - 16)],
    FORK: [
        m("fork_prongs", at=(SYNCHRO_X, 0, 0), rot=(90, 0, 90)),
        m("fork_web", at=(SYNCHRO_X, 0, 0), rot=(90, 0, 90)),
        m("fork_eye", at=(SYNCHRO_X, 16, 66), rot=AXIS),
        m("fork_foot", at=(SYNCHRO_X, -35, 9)),
        m("fork_foot", at=(SYNCHRO_X, 35, 9)),
    ],
    RODS: [m("rail", at=(-355, y, 66), rot=AXIS) for y in (-18, 16, 50)]
    + [m("rail_head", at=(-500, y, 66)) for y in (-18, 16, 50)]
    + [m("rail_brace", at=(x, 15, 67)) for x in (-523, -211)]
    + [m("interlock", at=(-492, y, 66)) for y in (-1, 33)],
    LOW_HUB: [
        axial("low_hub", FIRST_NEUTRAL),
        axial("second_cone", -374, True),
        axial("second_teeth", -374, True),
    ],
    FIRST: [axial("first_teeth", FIRST_NEUTRAL), axial("low_sleeve", FIRST_NEUTRAL)],
    "Gear lever": [
        m("gear_tower", at=(-510, 0, 76)),
        m("lever_ball", at=(-510, 0, 101)),
        m("gear_stick", at=(-510, 0, 101)),
        m("gear_knob", at=(-562, 3, 283)),
        m("gear_badge", at=(-562, 3, 283)),
    ],
    "Hub awaiting brass rings": [r(HUB), r(SLEEVE)],
    UP_SYNCHRO: [
        r("Hub awaiting brass rings"),
        r(RING),
        axial("baulk_teeth", SYNCHRO_X + 16, True),
        axial("baulk_cone", SYNCHRO_X + 16, True),
    ],
    LOW_SELECTOR: [r(FIRST), r(LOW_HUB)],
    SELECTOR: [
        r(RODS),
        r(FORK),
        # The low fork reaches the near rail, with its tips in the
        # groove behind the first-gear teeth. The far rail is reverse.
        r(FORK, at=(FIRST_NEUTRAL - 8.5 + SYNCHRO_X, -2, 0), rot=(0, 0, 180)),
        m("fork_eye", at=(-462, 50, 66), rot=AXIS),
    ],
    "Gearbox awaiting its upper synchroniser": [*GEAR_TRAIN, r(LOW_SELECTOR)],
    "Gearbox awaiting selector forks": [r("Gearbox awaiting its upper synchroniser"), r(UP_SYNCHRO)],
    "Gearbox without a lever": [r("Gearbox awaiting selector forks"), r(SELECTOR)],
    GEARBOX: [r("Gearbox without a lever"), r("Gear lever")],
}
HIGHLIGHTS = {
    UP_SYNCHRO: [RING, "baulk_teeth", "baulk_cone"],
    LOW_SELECTOR: [LOW_HUB],
    SELECTOR: [FORK],
    "Gearbox awaiting selector forks": [UP_SYNCHRO],
    "Gearbox without a lever": [SELECTOR],
}
REWARDS = {"Gearbox awaiting its upper synchroniser": 3.4, GEARBOX: 4.0}


def low_gear_cycle(t):
    # Choose the neutral crossings so that five turns of the input give
    # exactly two output turns across both ratios, including the seam.
    first = 34 / 42 * 22 / 54
    second = 34 / 42 * 29 / 47
    change = (2 / 5 - first) / (second - first)
    if t < change:
        return second * t, 18 * sin(pi * t / change)
    return second * change + first * (t - change), -18 * sin(pi * (t - change) / (1 - change))


LEVER_PARTS = ("gear_stick", "gear_knob", "gear_badge")


def lever_pose(shift):
    # Pulling the knob rearward moves the lower tip forward into fourth.
    return turn("Y", -19 * shift, pivot=(-510, 0, 101))


def motion(reward, name, t):
    shift = (1 - cos(2 * pi * t)) / 2
    if reward == GEARBOX:
        angle = -1080 * t
        slip = 45 * sin(2 * pi * t) * max(0, 1 - shift / .75)
        shaft_angle, low_shift = angle - slip, 0
    else:
        angle = -1800 * t
        turns, low_shift = low_gear_cycle(t)
        shaft_angle = -1800 * turns
    if name.startswith("11:"):
        return rotation(name[3:], angle, shaft_angle)
    if name in LEVER_PARTS:
        return lever_pose(shift)
    if name in (HUB, SLEEVE, FIRST, LOW_HUB):
        distance = 13 * shift if name == SLEEVE else 0
        if name == FIRST and reward != GEARBOX:
            distance = low_shift
        return slide((distance, 0, 0)) @ turn("X", shaft_angle)
    if name in ("baulk_teeth", "baulk_cone") and reward == GEARBOX:
        return turn("X", angle - .6 * slip)


def select_fourth(name, pose, travel=13):
    # The interlock leaves both unselected rails and forks stationary.
    selected = (name == FORK and pose[0, 3] == 0) or (
        name in ("rail", "rail_head") and pose[1, 3] == 16
    )
    return slide((travel, 0, 0)) @ pose if selected else pose


def pose_part(reward, name, t, pose):
    if reward == GEARBOX and t is not None:
        return select_fourth(name, pose, 6.5 * (1 - cos(2 * pi * t)))
    return pose
