"""Handbrake ratchet, Bowden cable and compensating lever on the rear axle."""

from math import atan2, ceil, cos, degrees, pi, sin, tau
from pathlib import Path

import numpy as np

from later.ch21 import LEVER, PLATE_Y, shoe_motion
from later.workshop import m, r, slide, stretch, turn

MODEL = Path(__file__).resolve().parents[1] / "models" / "parking-brake.sculta"
EYE = (-3, 6, 6)
PX = 0.127
AXLE = (-1806, 0, -365)
BENCH_PIVOT = (93, -153, 4)
BALANCE = (93, -153, -92)
ARM_ANGLE = -45
# Right-hand side of the transmission tunnel, beside the driver's seat.
HAND = (906, -161, 129)
CASING_FRONT = (871, -161, 94)
SLEEVE = (55, -183, -92)
CROSS_ARM = (126, -120, -92)
FAR_LEVER = (92, 13 - PLATE_Y, 4)
NEAR_LEVER = (92, PLATE_Y - 13, 4)
HAND_CABLE = (879, -161, 100)


def cable_coil(centre, radius, start, turns, separation, rise):
    """Lay out a loose cable with clearance between neighbouring turns."""
    samples = ceil(abs(turns) * 48)
    return [
        (
            round(centre[0] + (radius + separation * progress) * cos(start + tau * turns * progress), 4),
            round(centre[1] + (radius + separation * progress) * sin(start + tau * turns * progress), 4),
            round(centre[2] + rise * progress, 4),
        )
        for progress in (i / samples for i in range(samples + 1))
    ]


def tangent_angle(start, end):
    return degrees(atan2(end[1] - start[1], end[0] - start[0]))


_CROSS_COIL = cable_coil((143, -55, 8), 47, -pi / 2, 1.93, 18, 15)
_MAIN_COIL = cable_coil((77, -255, 6), 57, pi / 2, 1.66, 16, 20)
_BARE_COIL = cable_coil((39, -150, 7), 42, -pi / 2, -1.09, 12, 15)
_CROSS_PATH = [(93, -106, 4), (114, -103, 6), *_CROSS_COIL]
_MAIN_PATH = [(99, -196, 1), *_MAIN_COIL]
_BARE_PATH = [(99, -201, 4), (77, -197, 6), *_BARE_COIL]
_BENCH_HAND_WIRE = [_MAIN_PATH[-1], tuple(a + b for a, b in zip(_MAIN_PATH[-1], (12, 12, 5)))]
_BENCH_HAND = tuple(a + h - c for a, h, c in zip(_BENCH_HAND_WIRE[-1], HAND, HAND_CABLE))


SOURCE = MODEL.read_text() + "\nmain_casing_front_end = casing_end\nmain_casing_rear_end = casing_end\n"
SOURCE += f"""
primary_wire = wire(tube({[SLEEVE, FAR_LEVER]},r=3.1))
secondary_wire = wire(tube({[CROSS_ARM, NEAR_LEVER]},r=3.1))
bench_cross_wire = wire(tube({_CROSS_PATH},r=3.1))
bench_main_casing = rubber(tube({_MAIN_PATH},r=6.1))
bench_bare_wire = wire(tube({_BARE_PATH},r=3.1))
bench_hand_wire = wire(tube({_BENCH_HAND_WIRE},r=3.1))
"""
LAYOUT = [
    m("balance_foot", at=BENCH_PIVOT),
    r("_Moving balance arm", at=BENCH_PIVOT),
]
CASING = [
    m("main_casing"),
    m("main_casing_front_end", at=CASING_FRONT),
    m("main_casing_rear_end", at=SLEEVE, rot=(0, 0, 10)),
    m("primary_wire"),
    r("_Far clevis", at=FAR_LEVER, rot=(0, 0, -90)),
]
CROSS = [m("secondary_wire"), r("_Near clevis", at=NEAR_LEVER, rot=(0, 0, 90))]
FAR_BRAKE = r("21:_Enclosed drum brake", at=(0, -PLATE_Y, 0), rot=(90, 0, 0))
NEAR_BRAKE = r("21:Drum brake", at=(0, PLATE_Y, 0), rot=(90, 0, 180))
HANDLE = [m("hand_lever"), m("lever_grip")]

ITEMS = {
    "_Far clevis": [m("cable_clevis")],
    "_Near clevis": [m("cable_clevis")],
    "Release button and rod": [m("rod"), m("release_button")],
    "Handbrake lever": [*HANDLE, m("lever_pin")],
    "Handbrake catch": [m("pawl")],
    "Ratchet teeth": [m("ratchet"), m("ratchet_foot")],
    "Cross-axle cable": CROSS,
    "Cable balance levers": LAYOUT,
    "Long handbrake cable": CASING,
    "Lever awaiting its catch": [r("Handbrake lever"), r("Release button and rod")],
    "Handbrake without ratchet teeth": [
        r("Lever awaiting its catch"),
        m("pawl", at=(-12, -12, -18)),
    ],
    "_Moving hand lever": [*HANDLE, r("Release button and rod"), m("pawl", at=(-12, -12, -18))],
    "Latching handbrake": [
        r("Ratchet teeth"),
        m("lever_pin"),
        r("_Moving hand lever"),
    ],
    "_Moving balance arm": [m("balance_arm"), m("balance_fork")],
    "Unconnected balance levers": [
        m("balance_mount", at=BALANCE),
        r("_Moving balance arm", at=BALANCE, rot=(0, 0, ARM_ANGLE)),
        r("Cross-axle cable"),
    ],
    "Two-way brake cable": [r("Unconnected balance levers"), r("Long handbrake cable")],
    "Handbrake and cables": [
        r("Two-way brake cable"),
        r("Latching handbrake", at=HAND),
        m("cable_at_lever"),
    ],
    "_Coiled cross-axle cable": [
        m("bench_cross_wire"),
        m("cable_clevis", at=_CROSS_PATH[0]),
        m("cable_clevis", at=_CROSS_PATH[-1],
          rot=(0, 0, tangent_angle(*_CROSS_PATH[-2:]))),
    ],
    "_Coiled handbrake cable": [
        m("bench_main_casing"),
        m("main_casing_front_end", at=_MAIN_PATH[-1],
          rot=(0, 0, tangent_angle(*_MAIN_PATH[-2:]))),
        m("main_casing_rear_end", at=_MAIN_PATH[0], rot=(0, 0, tangent_angle(*_MAIN_PATH[:2]))),
        m("bench_bare_wire"),
        m("cable_clevis", at=_BARE_PATH[-1], rot=(0, 0, tangent_angle(*_BARE_PATH[-2:]))),
        m("bench_hand_wire"),
    ],
    "_Bench cross cable on balance levers": [
        r("Cable balance levers"), r("_Coiled cross-axle cable"),
    ],
    "_Bench two-way brake cable": [
        r("_Bench cross cable on balance levers"), r("_Coiled handbrake cable"),
    ],
    "_Bench handbrake and cables": [
        r("_Bench two-way brake cable"), r("Latching handbrake", at=_BENCH_HAND),
    ],
    "Axle with one bare brake mount": [r("15:Drivetrain"), r("_Far rear brake", at=AXLE)],
    "_Far rear brake": [FAR_BRAKE],
    "_Near rear brake": [NEAR_BRAKE],
    "Rear brakes awaiting their cable": [
        r("Axle with one bare brake mount"),
        r("_Near rear brake", at=AXLE),
    ],
    "Drivetrain": [r("Rear brakes awaiting their cable"), r("Handbrake and cables", at=AXLE)],
}
SCALE = dict.fromkeys(
    (
        "Release button and rod",
        "Handbrake lever",
        "Lever awaiting its catch",
        "Handbrake without ratchet teeth",
        "Latching handbrake",
    ),
    0.62,
)
SCALE.update({"Handbrake catch": 2.3, "Ratchet teeth": 1.35, "Cable balance levers": 1.35})
SCALE.update(
    dict.fromkeys(
        (
            "Cross-axle cable",
            "Long handbrake cable",
            "Unconnected balance levers",
            "Two-way brake cable",
        ),
        0.62,
    )
)
SCALE["Handbrake and cables"] = 0.62
DISPLAY = {
    "Cross-axle cable": "_Coiled cross-axle cable",
    "Long handbrake cable": "_Coiled handbrake cable",
    "Unconnected balance levers": "_Bench cross cable on balance levers",
    "Two-way brake cable": "_Bench two-way brake cable",
    "Handbrake and cables": "_Bench handbrake and cables",
}
VIEWS = dict.fromkeys(
    (
        "Handbrake and cables",
        "Two-way brake cable",
        "Unconnected balance levers",
        "Cross-axle cable",
        "Cable balance levers",
        "Long handbrake cable",
        "Release button and rod",
        "Handbrake lever",
        "Handbrake catch",
        "Ratchet teeth",
        "Lever awaiting its catch",
        "Handbrake without ratchet teeth",
        "Latching handbrake",
    ),
    (2, -8, 4),
)
HIGHLIGHTS = {
    "Lever awaiting its catch": ["Release button and rod"],
    "Handbrake without ratchet teeth": ["pawl"],
    "_Bench cross cable on balance levers": ["Cable balance levers"],
    "_Bench two-way brake cable": ["_Coiled handbrake cable"],
    "Axle with one bare brake mount": ["_Far rear brake"],
    "Rear brakes awaiting their cable": ["_Near rear brake"],
}
REWARDS = {"Latching handbrake": 3.8, "Drivetrain": 4.6}


def ramp(t, begin, end):
    x = min(1.0, max(0.0, (t - begin) / (end - begin)))
    return x * x * (3 - 2 * x)


def end_motion(start, end, moved_start, moved_end):
    """Move a straight segment with its two eyes, allowing its length to change."""
    start, end, moved_start, moved_end = map(np.array, (start, end, moved_start, moved_end))
    axis = end - start
    mat = np.eye(4)
    mat[:3, :3] += np.outer((moved_end - moved_start) - axis, axis) / np.dot(axis, axis)
    return slide(moved_start) @ mat @ slide(-start)


def fit_pose(name, pose):
    # The two backplate levers both project forward. Mirror the second
    # installation so the transverse cable stays ahead of the axle tube.
    return pose @ stretch((-1, 1, 1)) if name == "21:Drum brake" else pose


def motion(reward, name, t):
    pull = ramp(t, 0.04, 0.32) * (1 - ramp(t, 0.74, 0.98))
    release = ramp(t, 0.64, 0.74) * (1 - ramp(t, 0.86, 0.98))
    handle = turn("Y", -20 * pull)
    if name == "_Moving hand lever":
        return handle
    if name == "pawl":
        clicks = abs(sin(pi * 4 * pull)) * (1 - release)
        return turn("Y", -15 * clicks - 24 * release, (-12, -12, -18))
    if name in ("rod", "release_button"):
        return slide((-8 * release, 0, 0))
    rock = turn("Z", -13 * pull, BALANCE)
    if name in ("_Moving balance arm", "main_casing_rear_end"):
        return rock
    if name == "main_casing":
        return end_motion(CASING_FRONT, SLEEVE, CASING_FRONT, (rock @ [*SLEEVE, 1])[:3])
    if name == "cable_at_lever":
        local_end = np.array(HAND_CABLE) - HAND
        moved_end = (handle @ [*local_end, 1])[:3] + HAND
        return end_motion(CASING_FRONT, HAND_CABLE, CASING_FRONT, moved_end)
    # Both backplates use their own outward local Z. Pulling each clevis
    # inwards rocks the short lever, spreading the shoes through its strut.
    angle = 11.25 * pull
    if name in ("parking_lever", "lever_nose"):
        return turn("Y", angle, LEVER)
    if name == "lever_strut":
        return slide((-1.55 * pull, 0, 0))
    if name in ("primary_wire", "secondary_wire", "_Far clevis", "_Near clevis"):
        far = name in ("primary_wire", "_Far clevis")
        start, end = (SLEEVE, FAR_LEVER) if far else (CROSS_ARM, NEAR_LEVER)
        tip = (turn("Y", angle) @ [41, -54, 0, 1])[:3]
        direction = 1 if far else -1
        delta = np.array([tip[0] - 41, -direction * tip[2], 0])
        if name.endswith("clevis"):
            return slide(delta)
        moved = (rock @ [*start, 1])[:3]
        return end_motion(start, end, moved, np.array(end) + delta)
    return shoe_motion(name, pull)


SCALE["21:Drum brake"] = 0.28
