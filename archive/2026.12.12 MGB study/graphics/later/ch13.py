from math import cos, sin, tau

from later.ch09 import circle, tooth_profile
from later.ch11 import AXIS, helical, rotation
from later.ch12 import FIRST, HUB, LEVER_PARTS, LOW_HUB, SLEEVE, lever_pose, select_fourth
from later.workshop import m, r, slide, turn

PLANET_X = -611
CARRIER_X = -583
SUN_TEETH = 24
PLANET_TEETH = 36
RING_TEETH = SUN_TEETH + 2 * PLANET_TEETH
PLANET_OFFSET = 48
OD_FLANGE_X = PLANET_X - 133
PX = 0.59
EYE = (-5, -9, 7)
CARRIER = "Planet carrier"
PLANET = "Planet gear"
SUN = "Sun gear"
RING = "Outer ring gear"
GEARS = "Planetary gearset"
CONE = "Sliding cone"
BRAKE = "Fixed brake ring"
HOUSING = "Overdrive housing"
CONTROLS = "Overdrive controls"
UNIT = "Overdrive unit"
GEARBOX = "Gearbox"

RING_PROFILE = tooth_profile(RING_TEETH, 76.0, 78.6)
SOURCE = (
    f"""
# Keep a single inspection plane through the casing, annulus and sliding cone.
def od_window(p) = p | cut(box(193,246,199,at=(-102,0,5)) | rot(0,0,52))
annulus_teeth = metal(od_window(extrude2d({circle(79.5, 192)},-13,13,holes=[{RING_PROFILE}])))
annulus_rim = metal(od_window(pipe(86,79.45,26,z0=-13,segs=192)))
carrier_bush = metal(extrude2d({circle(14, 80)},-13,13,holes=[{tooth_profile(20, 10.8, 13.8)}]))
"""
    + """
carrier_plate = iron(revolve([(13,-13),(39,-13),(47,-10),(56,-7),(59,-1),(58,8),(51,13),
  (19,13),(13,7),(13,-13)],segs=86)
  | cut(cyl(16.5,26,z0=-13,segs=42,at=(0,-49,0)))
  | cut(cyl(16.5,26,z0=-13,segs=42,at=(42,24,0)))
  | cut(cyl(16.5,26,z0=-13,segs=42,at=(-42,24,0))))
planet_pin = metal(revolve([(0,-45),(7,-45),(7.5,-43),(7.5,9),(8.2,11),(6,14),(0,14)],segs=48))
sun_sleeve = metal(revolve([(13.2,-17),(17.9,-17),(17.9,-11),(16.8,-8),(16.8,39),
  (21,41),(21,49),(13.2,49),(13.2,-17)],segs=68))
annulus_back = iron(od_window(revolve([(17.6,-71),(23,-71),(28,-67),(28,-41),(34,-38),(54,-29),
  (78,-20),(84,-15),(86,-12),(83.5,-10),(74,-15),(53,-23),(31,-32),
  (22,-38),(17.6,-38),(17.6,-71)],segs=84)))
# Bolt holes match the front propeller-shaft flange.
def flange_hole(i) = cyl(4.2,15,z0=-135,segs=28,at=(33*cos(pi/4+i*pi/2),33*sin(pi/4+i*pi/2),0))
annulus_flange = metal(pipe(48,12,11,z0=-133,segs=72)
 | cut(flange_hole(0)) | cut(flange_hole(1)) | cut(flange_hole(2)) | cut(flange_hole(3))
 | add(pipe(18,12,70,z0=-126,segs=72)))
brake_ring = iron(od_window(revolve([(89,-14),(104,-14),(105,-11),(104,-5),(95,10),
  (86,14),(85,10),(88,4),(95,-6),(89,-14)],segs=88)))
lining = rubber(od_window(revolve([(85,-10),(92,-10),(94,-7),(90,1),
  (85,9),(82,8),(83,1),(85,-10)],segs=84)))
cone = iron(od_window(revolve([(21,-15),(39,-15),(60,-13),(82,-9),(85,-5),(89,3),(86,8),
  (79,6),(70,1),(34,-4),(23,-4),(21,-15)],segs=84)))
od_shell = alloy(od_window(revolve([(101,74),(110,74),(111,67),(108,62),(104,60),(102,43),(99,31),
  (96,18),(88,5),(81,-14),(64,-37),(53,-53),(45,-67),(35,-108),(34,-121),(23,-121),
  (23,-94),(38,-65),(45,-51),(57,-36),(76,-6),(84,1),(94,26),(97,43),(101,74)],segs=98)))
output_roller = metal(cyl(3.5,17,z0=-8.5,segs=32))
shell_rib = alloy(extrude2d([(43,-57),(51,-58),(85,-13),(103,27),(105,46),(98,46),
  (94,20),(77,-9),(44,-48)],-2.8,2.8) | rot(90,0,0))
valve_block = alloy(box(111,39,28) | cut(cyl(6.2,33,z0=-16,segs=36,at=(36,0,0)))
  | cut(cyl(6.2,33,z0=-16,segs=36,at=(-36,0,0))))
hydraulic_piston = metal(revolve([(0,-12),(7.8,-12),(8.2,-10),(8.2,-6),
  (5.8,-5),(5.8,17),(4.5,19),(0,19)],segs=48))
solenoid = black(revolve([(0,-37),(14,-37),(15,-33),(16,31),(14,33),
  (8,33),(8,38),(0,38)],segs=56))
control_bracket = metal(tube([(-626,-71,-43),(-626,-66,-73),(-626,-49,-87),(-626,-28,-87)],r=6))
solenoid_band = metal(pipe(17,15.3,12,z0=-6,segs=44))
solenoid_lever = metal(tube([(0,0,35),(0,0,52),(0,14,56),(0,26,55)],r=3.3))
control_wire = red(tube([(0,0,-36),(0,2,-45),(3,12,-51),(9,25,-42),(16,31,-30)],r=2.6))
input_mark = ivory(box(15,3.7,4))
output_mark = ivory(box(1,18,5))
"""
    + (helical("planet", PLANET_TEETH, 28.8, 23, 7.7, 0) + helical("sun", SUN_TEETH, 19.2, 23, 15.8, 0))
)


def ax(name, x, y=0, z=0):
    return m(name, at=(x, y, z), rot=AXIS)


def planet_stations():
    return [(PLANET_OFFSET * cos(i * tau / 3), PLANET_OFFSET * sin(i * tau / 3)) for i in range(3)]


ITEMS = {
    PLANET: [ax("planet", PLANET_X, *planet_stations()[0])],
    CARRIER: [ax("carrier_plate", CARRIER_X), ax("carrier_bush", CARRIER_X), m("input_mark", at=(CARRIER_X, 55, 6))]
    + [ax("planet_pin", CARRIER_X, y, z) for y, z in planet_stations()],
    SUN: [ax("sun", PLANET_X), ax("sun_sleeve", PLANET_X)],
    RING: [ax("annulus_teeth", PLANET_X), ax("annulus_rim", PLANET_X), ax("annulus_back", PLANET_X), r("_Overdrive output")],
    "_Overdrive output": [ax("annulus_flange", PLANET_X), m("output_mark", at=(OD_FLANGE_X, 38, 0))],
    BRAKE: [ax("brake_ring", -564)],
    HOUSING: [ax("od_shell", PLANET_X)]
    + [ax("shell_rib", PLANET_X) for _ in range(1)]
    + [ax("output_roller", -701, 27 * cos(i * tau / 12), 27 * sin(i * tau / 12)) for i in range(12)],
    CONE: [ax("cone", -570), ax("lining", -570)],
    CONTROLS: [
        m("control_bracket"),
        m("valve_block", at=(-602, -12, -87)),
        m("hydraulic_piston", at=(-638, -12, -87)),
        m("hydraulic_piston", at=(-566, -12, -87)),
        m("solenoid", at=(-626, -71, -29), rot=AXIS),
        m("solenoid_band", at=(-626, -71, -29), rot=AXIS),
        m("solenoid_lever", at=(-626, -71, -29), rot=AXIS),
        m("control_wire", at=(-626, -71, -29), rot=AXIS),
    ],
    "Planet gears with an empty centre": [r(CARRIER), r(PLANET)]
    + [ax("planet", PLANET_X, y, z) for y, z in planet_stations()[1:]],
    "Gears without their outer ring": [r("Planet gears with an empty centre"), r(SUN)],
    GEARS: [r("Gears without their outer ring"), r(RING)],
    "Empty overdrive housing": [r(HOUSING), r(BRAKE)],
    "Overdrive gearset": [r(GEARS), r(CONE)],
    "Overdrive without controls": [r("Empty overdrive housing"), r("Overdrive gearset")],
    UNIT: [r("Overdrive without controls"), r(CONTROLS)],
    GEARBOX: [r("12:Four-speed gearbox"), r(UNIT)],
}
SCALE = dict.fromkeys(
    (
        PLANET,
        CARRIER,
        SUN,
        RING,
        GEARS,
        "Planet gears with an empty centre",
        "Gears without their outer ring",
        BRAKE,
        HOUSING,
        CONE,
        CONTROLS,
        "Empty overdrive housing",
        "Overdrive gearset",
        "Overdrive without controls",
        UNIT,
    ),
    0.91,
)
SCALE[GEARBOX] = 0.50
HIGHLIGHTS = {
    "Gears without their outer ring": [SUN],
    "Empty overdrive housing": [BRAKE],
    "Overdrive gearset": [CONE],
}
# Five turns of 96 teeth would appear stationary over 48 frames.
REWARDS = {UNIT: 3.8, GEARBOX: 47 / 12}


def pose_part(reward, name, t, pose):
    if name == "planet" and t is not None:
        # Each planet orbits with the carrier and rolls on the fixed sun.
        orbit = -1440 * t
        return turn("X", orbit) @ pose @ turn("Z", orbit * SUN_TEETH / PLANET_TEETH)
    return select_fourth(name, pose) if t is not None else pose


def tooth_motion(angle):
    # Teeth repeat every pitch. Move just the inner band within half a
    # pitch of the cut plane, leaving the inspection rim stationary.
    pitch = 360 / RING_TEETH
    return turn("X", (angle + pitch / 2) % pitch - pitch / 2)


def motion(reward, name, t):
    angle = -1440 * t
    output = angle * (1 + SUN_TEETH / RING_TEETH)
    if name.startswith("11:"):
        return rotation(name[3:], angle, angle)
    if name in (CARRIER, HUB, FIRST, LOW_HUB, "baulk_teeth", "baulk_cone"):
        return turn("X", angle)
    if name in LEVER_PARTS:
        return lever_pose(1)
    if name == SLEEVE:
        return slide((13, 0, 0)) @ turn("X", angle)
    if name == "annulus_teeth":
        return tooth_motion(output)
    if name == "_Overdrive output":
        return turn("X", output)
    if name in ("hydraulic_piston", "cone", "lining"):
        return slide((4 * min(t * 8, (1 - t) * 8, 1), 0, 0))
