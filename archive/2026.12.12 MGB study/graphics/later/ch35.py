"""Join the body and running gear at their mounting points."""

from math import asin, degrees, sin, tau
from pathlib import Path

import numpy as np

from later.ch20 import MASTER_AT
from later.ch22 import ramp
from later.ch23 import suspension_motion
from later.workshop import m, r, slide, stretch, turn

MODEL = Path(__file__).resolve().parents[1] / "models" / "vehicle-installation.sculta"
SOURCE = MODEL.read_text()
EYE = (4, 7, 3.5)
PX = 0.095
FRONT = (1156, 0, 295)
ENGINE = (650, 0, 660)
TEE = (-1133, 120, 335)
MASTER = tuple(a + b for a, b in zip(FRONT, MASTER_AT))

REAR_PIPES = [
    m("rear_near_pipe"),
    m("rear_far_pipe"),
    m("rear_pipe_union_near", at=(-1156, 562, 390)),
    m("rear_pipe_union_far", at=(-1156, -562, 390)),
]
HOSE = [m("rear_hose"), m("rear_hose_lower_end"), m("rear_hose_upper_end")]
MOUNT_PAD = [
    m("mount_rubber"),
    m("mount_faces"),
    m("mount_stud", at=(0, 0, 24)),
    m("mount_stud", at=(0, 0, -24), rot=(180, 0, 0)),
]

ITEMS = {
    "Rear brake pipe": [m("rear_near_pipe"), m("rear_pipe_union_near", at=(-1156, 562, 390))],
    "Three-way brake joint": [m("rear_tee", at=TEE)],
    "Rear brake hose": HOSE,
    "Engine mount pad": MOUNT_PAD,
    "Engine support bracket": [m("engine_bracket")],
    "Brake pipes awaiting their hose": [r("Three-way brake joint"), *REAR_PIPES],
    "Rear brake line": [r("Brake pipes awaiting their hose"), r("Rear brake hose")],
    "_Pipe at tee": [m("rear_near_stub"), m("rear_pipe_union_near", at=(-1133, 120, 335))],
    "_Tee with short pipe sections": [
        r("Three-way brake joint"), m("rear_near_stub"), m("rear_far_stub"),
    ],
    "_Rear hose at the tee": [r("_Tee with short pipe sections"), r("Rear brake hose")],
    "_Brake master before rear connection": [r("_Installed front hydraulics")],
    "_Brake master with rear connection": [
        r("_Brake master before rear connection"), m("body_pipe_at_master", at=(-31, 0, 0)),
    ],
    "_Installed front hydraulics": [r("20:_Front hydraulic circuit", at=FRONT)],
    "Brake circuit": [r("_Installed front hydraulics"), r("Rear brake line"), m("body_pipe")],
    "Front axle assembly": [r("19:Front running gear", at=FRONT), r("Brake circuit")],
    "_Braked front axle": [r("19:Front running gear", at=FRONT), r("_Installed front hydraulics"), m("body_pipe_at_master")],
    "Rubber engine mount": [
        r("Engine support bracket"),
        r("Engine mount pad", at=(0, 75, 0), rot=(23, 0, 0)),
    ],
    "Powertrain ready to install": [
        r("34:Powertrain"),
        r("Rubber engine mount", at=(82, 123, -241), rot=(-34, 0, 0)),
        r("Rubber engine mount", at=(82, -123, -241), rot=(-34, 0, 180)),
    ],
    "_MGB shell": [r("33:MGB body")],
    "_MGB with bonnet raised": [r("33:_MGB with bonnet raised")],
    "_Installed MGB front end": [r("Front axle assembly")],
    "_Installed MGB powertrain": [r("Powertrain ready to install", at=ENGINE)],
    "MGB awaiting its powertrain": [r("_MGB with bonnet raised"), r("_Installed MGB front end")],
    "MGB without front wheels": [r("_MGB shell"), r("_Installed MGB powertrain")],
    "MGB roadster": [r("_MGB shell"), r("_Installed MGB front end"), r("_Installed MGB powertrain")],
}
DISPLAY = {
    "Front axle assembly": "_Braked front axle",
    "Rear brake pipe": "_Pipe at tee",
    "Brake pipes awaiting their hose": "_Tee with short pipe sections",
    "Rear brake line": "_Rear hose at the tee",
    "20:Front brakes": "_Brake master before rear connection",
    "Brake circuit": "_Brake master with rear connection",
    "33:MGB body": "_MGB with bonnet raised",
}
SCALE = {
    "Rear brake pipe": 0.78,
    "Three-way brake joint": 0.78,
    "Rear brake hose": 0.78,
    "Brake pipes awaiting their hose": 0.78,
    "Rear brake line": 0.78,
    "Engine mount pad": 1.2,
    "Engine support bracket": 1.2,
    "Rubber engine mount": 1.2,
    "Brake circuit": 0.226,
}
VIEWS = {
    "Rear brake pipe": (4, 5, 6),
    "Three-way brake joint": (4, 5, 6),
    "Rear brake hose": (4, 5, 6),
    "Brake pipes awaiting their hose": (4, 5, 6),
    "Rear brake line": (4, 5, 6),
    "Brake circuit": (-4, 7, 4),
}
FINE_MARKS = ("Powertrain ready to install", "Front axle assembly")
HIGHLIGHTS = {
    "_Braked front axle": ["20:Disc brake", "20:_Far disc brake"],
    "_Tee with short pipe sections": ["rear_near_stub", "rear_far_stub"],
    "_Rear hose at the tee": ["Rear brake hose"],
    "_Brake master with rear connection": ["body_pipe_at_master"],
    "Rubber engine mount": ["Engine mount pad"],
    "Powertrain ready to install": ["Rubber engine mount"],
}
REWARDS = {"MGB roadster": 4.8}


def pose_part(title, name, t, pose):
    # Magnify the tapped outlet on the bench. Its position and axes stay
    # fixed. The axle and installed circuit use the true-size junction.
    if title in ("_Brake master before rear connection", "_Brake master with rear connection"):
        if name == "brake_junction":
            return stretch((2.3,) * 3, pivot=(235, 89, -43)) @ pose
    return pose


def motion(reward, name, t):
    # The wheel centres and axle-mounted pipework stay at road height while
    # the shell, engine and frame-mounted end of the rear hose settle.
    settle = 1 - ramp(t, 0.06, 0.52)
    rebound = 5 * sin(tau * (t - 0.36) / 0.39) * ramp(t, 0.35, 0.43) * (1 - ramp(t, 0.50, 0.74))
    height = 61 * settle + rebound + 61 * ramp(t, 0.91, 1)
    if name in (
        "_MGB shell",
        "_Installed MGB powertrain",
        "19:Front running gear",
        "body_pipe",
        "rear_hose_upper_end",
        "_Installed front hydraulics",
    ):
        return slide((0, 0, height))
    if name == "rear_hose":
        return stretch((1, 1, 1 + height / 72), pivot=(-1133, 120, 347))
    if name in (
        "_Front far road wheel",
        "_Front near road wheel",
        "_Front far spinner",
        "_Front near spinner",
        "Disc brake",
        "_Far disc brake",
        "_Far swivelling hub",
        "_Near swivelling hub",
    ):
        return slide((0, 0, -height))
    if name in ("_Near wishbone", "_Far wishbone"):
        return turn("X", degrees(asin(-height / 229)))
    if name in ("_Near long piston", "_Far long piston"):
        return slide((0, 0, 49 * height / 174))
    if name in ("_Near short piston", "_Far short piston"):
        return slide((0, 0, -15 * height / 174))
    if name in ("_Near lever", "_Far lever"):
        return turn("X", degrees(asin(-height / 174)))
    if name in ("_Near coil", "_Far coil"):
        return stretch((1, 1, 1 + height * 105 / (229 * 184)), pivot=(0, 105, 178))
    if name in ("front_near_hose", "front_far_hose"):
        # The inboard union follows the body. The caliper end is unsprung.
        side = 1 if name == "front_near_hose" else -1
        pose = np.eye(4)
        pose[2, 1] = -side * height / 106
        pose[2, 3] = 404 * height / 106
        return pose
    return suspension_motion(name, -height)
