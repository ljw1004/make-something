"""Lengthwise rear springs with swinging shackles and lever-arm dampers."""

from math import acos, atan2, degrees, hypot, pi, sin
from pathlib import Path

import numpy as np

from later import ch14, ch15
from later.ch22 import AXLE, CASING_FRONT, SLEEVE, end_motion
from later.workshop import m, r, slide, turn

MODEL = Path(__file__).resolve().parents[1] / "models" / "rear-leaf-springs.sculta"
SOURCE = MODEL.read_text()
EYE = (-3, 6, 4)
PX = 0.127
SPRING_Y = 482
LEAF_Z = -62
DAMPER = (208, 0, 125)
DAMPER_LOWER = (0, 0, -97)
SPINNER_Y = ch14.HUB_STATION + 30

LONG_LEAF = [
    m("leaf_main"),
    *(m(p, at=(x, 0, 105)) for x in (-550, 550) for p in ("leaf_eye", "leaf_bush")),
]
CLAMP = [
    m("spring_saddle"),
    m("saddle_seat"),
    *(m("u_bolt", at=(0, y, 0)) for y in (-34, 34)),
    *(m("spring_nut", at=(x, y, -113)) for x in (-34, 34) for y in (-34, 34)),
]
DAMPER_BODY = [m("damper_case"), m("damper_cap", at=(-22, -14, 0))]
LINK = [
    m("damper_link"),
    *(m(p, at=(0, 0, z)) for z in (0, 162) for p in ("damper_link_ends", "damper_link_pin")),
]
SHACKLE_BODY = [
    *(m("shackle_cheek", at=(0, y, 0)) for y in (-29, 29)),
    m("shackle_pin"),
    m("shackle_bush"),
    m("shackle_pin", at=(32, 0, -72)),
]
FAR_AXLE = (AXLE[0], -SPRING_Y, AXLE[2])
NEAR_AXLE = (AXLE[0], SPRING_Y, AXLE[2])
FAR_WHEEL = (AXLE[0], -ch14.HUB_STATION, AXLE[2])
NEAR_WHEEL = (AXLE[0], ch14.HUB_STATION, AXLE[2])

ITEMS = {
    "Short spring leaf": [m("leaf_3")],
    "Long spring leaf": LONG_LEAF,
    "Spring shackle": SHACKLE_BODY,
    "Rear damper link": LINK,
    "Rear lever damper": [*DAMPER_BODY, m("damper_lever", at=(0, 51, 0))],
    "Axle clamp": CLAMP,
    "Stacked leaf spring": [
        r("Long spring leaf"),
        *(m(f"leaf_{i}") for i in range(1, 6)),
        m("leaf_clip", at=(-228, 0, 2)),
        m("leaf_clip", at=(228, 0, 2)),
    ],
    "Spring awaiting its axle clamp": [
        r("_Fitted leaf pack", at=(0, 0, LEAF_Z)),
        r("_Rear shackle", at=(-582, 0, 115)),
    ],
    "Rear damper assembly": [
        *DAMPER_BODY,
        r("_Moving rear damper arm", at=(0, 51, 0)),
        r("_Moving rear link", at=(-208, 51, -222)),
    ],
    "Rear leaf spring": [r("Spring awaiting its axle clamp"), r("_Moving rear saddle")],
    "_Fitted leaf pack": [r("Stacked leaf spring")],
    "_Rear shackle": [r("Spring shackle")],
    "_Moving rear saddle": [r("Axle clamp")],
    "_Moving rear damper arm": [m("damper_lever")],
    "_Moving rear link": LINK,
    "_Rear damper fitted": [r("Rear damper assembly", at=(DAMPER[0], -51, DAMPER[2]))],
    "_Far rear road wheel": [r("19:_Front far road wheel")],
    "_Near rear road wheel": [r("19:_Front near road wheel")],
    "_Far rear spinner": [r("19:_Front far spinner")],
    "_Near rear spinner": [r("19:_Front near spinner")],
    "One bare spring saddle": [r("22:Drivetrain"), r("Rear leaf spring", at=FAR_AXLE)],
    "Undamped rear axle": [r("One bare spring saddle"), r("_Near spring", at=NEAR_AXLE)],
    "Axle awaiting its wheels": [
        r("Undamped rear axle"),
        r("_Rear damper fitted", at=FAR_AXLE),
        r("_Rear damper fitted", at=NEAR_AXLE),
    ],
    "Axle with one bare hub": [
        r("Axle awaiting its wheels"),
        r("_Far rear road wheel", at=FAR_WHEEL),
    ],
    "Rear wheels awaiting spinners": [
        r("Axle with one bare hub"),
        r("_Near rear road wheel", at=NEAR_WHEEL),
    ],
    "Drivetrain": [
        r("Rear wheels awaiting spinners"),
        r("_Far rear spinner", at=(AXLE[0], -SPINNER_Y, AXLE[2])),
        r("_Near rear spinner", at=(AXLE[0], SPINNER_Y, AXLE[2])),
    ],
}
SCALE = dict.fromkeys(
    (
        "Short spring leaf",
        "Long spring leaf",
        "Stacked leaf spring",
        "Spring awaiting its axle clamp",
        "Rear leaf spring",
    ),
    0.258,
)
SCALE.update(
    dict.fromkeys(
        (
            "Spring shackle",
            "Rear damper link",
            "Rear lever damper",
            "Rear damper assembly",
            "Axle clamp",
        ),
        0.74,
    )
)
HIGHLIGHTS = {
    "Stacked leaf spring": [f"leaf_{i}" for i in range(1, 6)],
    "Spring awaiting its axle clamp": ["_Rear shackle"],
    "Rear damper assembly": ["_Moving rear link"],
    "Rear leaf spring": ["_Moving rear saddle"],
    "One bare spring saddle": ["Rear leaf spring"],
    "Undamped rear axle": ["_Near spring"],
    "Axle awaiting its wheels": ["_Rear damper fitted"],
}
REWARDS = {"Drivetrain": 4.4}


def suspension_motion(name, lift):
    if name == "_Rear shackle":
        return turn("Y", 29 * lift / 78, pivot=(-582, 0, 115))
    if name == "_Fitted leaf pack":
        # Fixed front eye, swinging rear eye, and a centre raised by the axle.
        end = (turn("Y", 29 * lift / 78) @ [32, 0, -72, 1])[:3]
        rear_dx, _, rear_dz = end - (32, 0, -72)
        pose = np.eye(4)
        pose[0, 0] = 1 - rear_dx / 1100
        pose[0, 2] = rear_dx / 210
        pose[2, 0] = -rear_dz / 1100
        pose[2, 2] = 1 - (lift - rear_dz / 2) / 105
        pose[2, 3] = lift
        return slide((0, 0, LEAF_Z)) @ pose @ slide((0, 0, -LEAF_Z))
    if name in ("_Moving rear damper arm", "_Moving rear link"):
        dx = DAMPER_LOWER[0] - DAMPER[0]
        dz = DAMPER_LOWER[2] + lift - DAMPER[2]
        distance = hypot(dx, dz)
        arm_length = hypot(-208, -60)
        arm_angle = atan2(dz, dx) - acos(
            (arm_length**2 + distance**2 - 162**2) / (2 * arm_length * distance),
        )
        rotation = degrees(atan2(-60, -208) - arm_angle)
        if name == "_Moving rear damper arm":
            return turn("Y", rotation)
        tip = (turn("Y", rotation) @ [-208, 0, -60, 1])[:3] + DAMPER
        link = end_motion(
            (0, 0, 0), (0, 0, 162), (0, 0, lift), (tip[0], tip[1], tip[2] - DAMPER_LOWER[2])
        )
        return slide((-208, 51, -222)) @ link @ slide((208, -51, 222))
    if name in ch15.PROP_MOTION:
        return ch15.prop_motion(name, lift)
    if name == "main_casing":
        pose = np.eye(4)
        pose[2, 0] = -lift / (CASING_FRONT[0] - SLEEVE[0])
        pose[2, 3] = -CASING_FRONT[0] * pose[2, 0]
        return pose
    if name in (
        "_Rear flange bolts",
        "balance_mount",
        "_Moving balance arm",
        "main_casing_rear_end",
        "primary_wire",
        "secondary_wire",
        "_Far clevis",
        "_Near clevis",
        "_Far rear road wheel",
        "_Near rear road wheel",
        "_Far rear spinner",
        "_Near rear spinner",
        "_Moving rear saddle",
        "_Far rear brake",
        "_Near rear brake",
        "14:Rear axle",
    ):
        return slide((0, 0, lift))
    return None


def motion(reward, name, t):
    return suspension_motion(name, 78 * sin(pi * t) ** 2)


SCALE["19:Wheel spinner"] = 0.56
INITIAL = {key: turn("X", -90) for key in ("19:Wheel spinner", "19:Road wheel")}

ITEMS["_Near spring"] = [r("Rear leaf spring")]
