"""Universal joints, a sliding spline and the MGB driveline between two flanges."""

from math import atan2, cos, degrees, hypot, sin, tau

import numpy as np

from later import ch14
from later.ch13 import PLANET_X
from later.workshop import m, r, slide, turn

PX = 1.37
EYE = (-4.5, -8, 6)
ROAD_PX = 0.132
SHAFT_PX = 0.40
AXLE_CENTER = (-1806, 0, -365)
GEARBOX_ORIGIN = (-277, 0, -251)
# The annulus flange extends 1 mm behind its bolt heads.
GEAR_FLANGE = GEARBOX_ORIGIN[0] + PLANET_X - 133
AXLE_FLANGE = AXLE_CENTER[0] + ch14.PINION_FLANGE
FORK_DEPTH = 36
FRONT = (GEAR_FLANGE - FORK_DEPTH, 0, GEARBOX_ORIGIN[2])
REAR = (AXLE_FLANGE + FORK_DEPTH, 0, AXLE_CENTER[2])
DX = FRONT[0] - REAR[0]
DROP = FRONT[2] - REAR[2]
LENGTH = hypot(DX, DROP)
SLOPE = degrees(atan2(DROP, DX))
PROP_MOTION = {
    "_Tube shaft", "_Front sliding fork", "_Front flange", "_Rear flange",
    "_Front cross", "_Rear cross",
}
CROSS = "Joint cross"
FLANGE = "Flange fork"
SLIDER = "Sliding fork"
TUBE = "Drive shaft tube"
CUP = "Roller-lined bearing cup"
UNCAPPED = "Uncapped cross joint"
FLANGE_JOINT = "Flange joint"
CROSS_SLIDE = "Cross awaiting its second fork"
BARE_SHAFT = "Shaft with one bare end"
BARE_JOINT = "Sliding joint without bearing cups"
CAPPED = "Capped sliding fork"
OPEN_FLANGE = "Sliding joint with open flange ears"
SLIDING_JOINT = "Sliding end joint"
PROP = "Propeller shaft"
POWER = "Power unit awaiting its drive shaft"
READY = "Drive shaft ready to couple"
DRIVE = "Drivetrain"

SOURCE = """
# The cross trunnions run in Y and Z; the fork mounting faces are on X.
_joint_cross_arm = revolve([(0,-25),(6,-25),(7,-23),(7,-11),(9,-7),
  (9,7),(7,11),(7,23),(6,25),(0,25)],segs=44)
joint_cross = metal(_joint_cross_arm | add(_joint_cross_arm | rot(90,0,0)))
def fork_tab() = extrude2d([(-13,-9),(-13,7),(-8,13),(4,14),(13,10),
  (26,9),(28,-10),(12,-12),(2,-14),(-8,-13)],-4.5,4.5,
  holes=[[(10*cos(i*pi/36),10*sin(i*pi/36)) for i in range(72)]])
_mount_flange = revolve([(14,24),(29,24),(35,28),(42,29),
  (43,31),(43,34),(41,36),(14,36),(14,24)],segs=80)
def flange_hole(i) = cyl(4.8,17,z0=22,segs=30,at=(33*cos(i*pi/2+pi/4),33*sin(i*pi/2+pi/4),0))
mount_flange = metal((_mount_flange | cut(flange_hole(0)) | cut(flange_hole(1))
  | cut(flange_hole(2)) | cut(flange_hole(3))) | rot(0,90,0))
flange_ear = metal(fork_tab() | rot(90,0,0))
shaft_ear = metal(fork_tab() | rot(0,0,180))
flange_bolt = metal(revolve([(0,-5),(6,-5),(6,0),(3.9,1),(3.9,12),(0,12)],segs=12)
  | rot(0,90,0))
joint_witness = ivory(box(4,7,2,at=(31,0,42)))
shaft_joint_boss = metal(revolve([(0,-45),(25,-45),(27,-41),(24,-32),(19,-25),
  (17,-23),(0,-23)],segs=68) | rot(0,90,0))
sliding_sleeve = metal(revolve([(18.2,-122),(24,-122),(26,-118),(26,-108),(23,-104),
  (23,-40),(25,-36),(23,-27),(19,-23),(0,-23),(0,-31),(18.2,-31),(18.2,-122)],segs=76)
  | cut(box(75,42,63,at=(4,-17,-99))) | rot(0,90,0))
sleeve_spline = metal(box(2.2,2,76,at=(18.2,0,-81)))
bearing_cup = metal(revolve([(7.9,-8),(9.85,-8),(9.85,7),(8.8,8.5),
  (0,8.5),(0,6.7),(7.9,6.7),(7.9,-8)],segs=56))
needle_roller = metal(cyl(.58,12,z0=-6.3,segs=14))
shaft_witness = ivory(box(33,4,2,at=(-65,0,27)))
"""
SOURCE += f"""
drive_tube = metal(revolve([(22,{-LENGTH + 160}),(25,{-LENGTH + 160}),
  (28,{-LENGTH + 166}),(28,-50),(25,-44),(22,-44),(22,{-LENGTH + 160})],segs=72)
  | rot(0,90,0))
sliding_spigot = metal(revolve([(0,{-LENGTH + 73}),(15.6,{-LENGTH + 73}),
  (17,{-LENGTH + 76}),(17,{-LENGTH + 161}),(23,{-LENGTH + 165}),
  (24,{-LENGTH + 174}),(0,{-LENGTH + 174})],segs=68) | rot(0,90,0))
"""
SOURCE += "male_spline = metal(box(2.1,2.0,82,at=(17,0,-.5)))\n"
# Both spline strips follow the sleeve's axial orientation.
SOURCE += "\n".join(
    f"male_spline_{i} = male_spline | rot(0,0,{30 * i}) | rot(0,90,0)" for i in range(12)
)
SOURCE += "\n" + "\n".join(
    f"sleeve_spline_{i} = sleeve_spline | rot(0,0,{30 * i}) | rot(0,90,0)"
    for i in (2, 3, 4, 5, 6, 7, 8, 9)
)

CUPS_FLANGE = [
    r(CUP, at=(0, -17, 0), rot=(90, 0, 0)),
    r(CUP, at=(0, 17, 0), rot=(-90, 0, 0)),
]
CUPS_TUBE = [
    r(CUP, at=(0, 0, -17), rot=(180, 0, 0)),
    r(CUP, at=(0, 0, 17)),
]
EAR_SPACING = 18.5
FASTENERS = [
    m("flange_bolt", at=(28, 33 * cos(tau * (i + 0.5) / 4), 33 * sin(tau * (i + 0.5) / 4)))
    for i in range(4)
]

ITEMS = {
    CROSS: [m("joint_cross")],
    FLANGE: [
        m("mount_flange"),
        m("joint_witness"),
        *(m("flange_ear", at=(0, y, 0)) for y in (-EAR_SPACING, EAR_SPACING)),
    ],
    "_Sliding yoke": [
        m("sliding_sleeve"),
        *(m(f"sleeve_spline_{i}") for i in (2, 3, 4, 5, 6, 7, 8, 9)),
        *(m("shaft_ear", at=(0, 0, z)) for z in (-EAR_SPACING, EAR_SPACING)),
    ],
    SLIDER: [r("_Sliding yoke")],
    "_Tube shaft": [
        m("drive_tube"),
        m("sliding_spigot"),
        m("shaft_joint_boss"),
        m("shaft_witness"),
        *(m(f"male_spline_{i}", at=(-LENGTH + 117, 0, 0)) for i in range(12)),
        *(m("shaft_ear", at=(0, 0, z)) for z in (-EAR_SPACING, EAR_SPACING)),
        *CUPS_TUBE,
    ],
    TUBE: [r("_Tube shaft", at=(-LENGTH, 0, 0), rot=(0, 180, 0))],
    CUP: [m("bearing_cup")]
    + [
        m("needle_roller", at=(7.75 * cos(tau * i / 16), 7.75 * sin(tau * i / 16), 0)) for i in range(16)
    ],
    UNCAPPED: [r(FLANGE), r(CROSS)],
    FLANGE_JOINT: [r(UNCAPPED), *CUPS_FLANGE],
    CROSS_SLIDE: [r(SLIDER), r(CROSS)],
    BARE_JOINT: [r(CROSS_SLIDE), r(FLANGE)],
    CAPPED: [r(CROSS_SLIDE), *CUPS_TUBE],
    OPEN_FLANGE: [r(CAPPED), r(FLANGE)],
    # Fit comparison counts existing cups first. Keep the sleeve pair
    # first so only the flange pair is blue on the two-stage route.
    SLIDING_JOINT: [r(OPEN_FLANGE), *CUPS_FLANGE],
    "_Rear flange": [r(FLANGE), *CUPS_FLANGE],
    "_Front flange": [r(FLANGE), *CUPS_FLANGE],
    "_Front sliding fork": [r(SLIDER), *CUPS_TUBE],
    "_Front cross": [r(CROSS)],
    "_Rear cross": [r(CROSS)],
    BARE_SHAFT: [
        r(TUBE),
        r("_Rear flange", at=(-LENGTH, 0, 0), rot=(0, SLOPE + 180, 0)),
        r("_Rear cross", at=(-LENGTH, 0, 0)),
    ],
    "_Front flange bolts": FASTENERS,
    "_Rear flange bolts": FASTENERS,
    "_Mounted propeller shaft": [
        r(PROP, at=FRONT, rot=(0, -SLOPE, 0)),
        r("_Rear flange bolts", at=REAR, rot=(0, 0, 180)),
    ],
    PROP: [
        r(BARE_SHAFT),
        r("_Front sliding fork"),
        r("_Front flange", rot=(0, SLOPE, 0)),
        r("_Front cross"),
    ],
    "_Engine on long leads": [r("10:Engine")],
    POWER: [r("_Engine on long leads"), r("13:Gearbox", at=GEARBOX_ORIGIN)],
    READY: [r("14:Rear axle", at=AXLE_CENTER), r("_Mounted propeller shaft")],
    DRIVE: [r(POWER), r(READY), r("_Front flange bolts", at=FRONT)],
}

SCALE = dict.fromkeys((TUBE, BARE_SHAFT, PROP), SHAFT_PX)
DISPLAY = {"10:Engine": "_Engine on long leads"}
SCALE.update(dict.fromkeys((POWER, READY, DRIVE, "10:Engine", "14:Rear axle"), ROAD_PX))
SCALE["13:Gearbox"] = ROAD_PX
VIEWS = dict.fromkeys((POWER, READY, DRIVE, "10:Engine", "14:Rear axle"), (2.5, -8, 5.5))
VIEWS.update(dict.fromkeys((TUBE, BARE_SHAFT, PROP), (2.5, -8, 5.5)))
INITIAL = {key: turn("Y", -SLOPE) for key in (TUBE, BARE_SHAFT, PROP)}
HIGHLIGHTS = {
    UNCAPPED: [CROSS],
    FLANGE_JOINT: [CUP],
    CROSS_SLIDE: [CROSS],
    BARE_JOINT: [FLANGE],
    CAPPED: [CUP],
    OPEN_FLANGE: [FLANGE],
    SLIDING_JOINT: [CUP],
    READY: ["_Mounted propeller shaft"],
}
REWARDS = {PROP: 4.0, DRIVE: 3.92}


def pose_part(reward, name, t, pose):
    from later.ch12 import select_fourth

    return select_fourth(name, pose) if t is not None else pose


def direct_drive(name, t):
    # Fourth gear, overdrive bypassed. Keep the inspection windows stationary.
    from later import ch10, ch11, ch12, ch13

    angle = -1440 * t
    if name in ("09:Toothed flywheel", ch10.DISC, ch10.PLATE, ch10.DIAPHRAGM):
        return turn("X", angle, ch10.CRANK_CENTER)
    if name == "annulus_teeth":
        return ch13.tooth_motion(angle)
    if name.startswith("11:"):
        return ch11.rotation(name[3:], angle, angle)
    if name in ch12.LEVER_PARTS:
        return ch12.lever_pose(1)
    if name == ch12.SLEEVE:
        return slide((13, 0, 0)) @ turn("X", angle)
    if name in (ch12.HUB, "baulk_teeth", "baulk_cone", ch12.LOW_HUB, ch12.FIRST,
                ch13.CARRIER, "planet", "sun", "_Overdrive output"):
        return turn("X", angle)


def prop_motion(name, lift, retract=0, shaft=0):
    """Solve both crosses in the shaft bench frame. The tube follows the axle."""
    if name not in PROP_MOTION:
        return None
    rear = (turn("Y", SLOPE) @ [-DX + retract, 0, -DROP + lift, 1])[:3]
    axis = -rear / np.linalg.norm(rear)
    flange = turn("Y", SLOPE) @ turn("X", shaft)
    # One trunnion follows the flange fork. The other must be square to
    # that first trunnion and the inclined tube, even as the axle rises.
    y = flange[:3, 1]
    z = np.cross(axis, y)
    z /= np.linalg.norm(z)
    if name.endswith("flange"):
        pose = flange @ turn("Y", -SLOPE)
    else:
        pose = np.eye(4)
        if name.endswith("cross"):
            pose[:3, :3] = np.column_stack((np.cross(y, z), y, z))
        else:
            pose[:3, :3] = np.column_stack((axis, np.cross(z, axis), z))
    if name.startswith("_Rear") or name == "_Tube shaft":
        return slide(rear) @ pose @ slide((LENGTH, 0, 0))
    return pose


def motion(reward, name, t, travel=1):
    # Drive the shaft through four revolutions for one crown-wheel revolution.
    shaft = -1440 * t
    if reward == DRIVE:
        spin = direct_drive(name, t)
        if spin is not None:
            return spin
    bump = travel * (1 - cos(tau * t)) / 2
    # Combine vertical travel with the rear axle's short fore-and-aft arc.
    lift = 88 * bump
    retract = 18 * bump
    if name in PROP_MOTION:
        return prop_motion(name, lift, retract, shaft)
    if name == "_Rear flange bolts":
        return slide((retract, 0, lift)) @ turn("X", shaft, pivot=REAR)
    if name == "_Front flange bolts":
        return turn("X", shaft, pivot=FRONT)
    if name == "14:Rear axle":
        return slide((retract, 0, lift))
    if name == ch14.PINION:
        return turn("X", shaft)
    if name in (ch14.DIFF, "_Near wheel shaft", "_Far wheel shaft"):
        return turn("Y", 360 * t)
    return ch14.bearing_motion(name, t)


SCALE[CUP] = 2.35
VIEWS[CUP] = (-3, -4, -9)
