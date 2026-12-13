"""Rear drum brake with a twin-piston cylinder and a tapered shoe adjuster."""

from math import pi, sin
from pathlib import Path

from later.ch14 import FLANGE_Y
from later.workshop import m, r, slide, stretch, turn

MODEL = Path(__file__).resolve().parents[1] / "models" / "rear-drum.sculta"
SOURCE = (
    MODEL.read_text().replace('units("mm")', "")
    + """
wedge_advancing = wedge
plunger_right = plunger
plunger_left = plunger | scale(-1,1,1)
spring_upper = spring
spring_lower = spring
wheel_piston_left = wheel_piston | scale(-1,1,1)
wheel_cup_left = wheel_cup | scale(-1,1,1)
"""
)
EYE = (2, -3, 9)
PX = 0.61
ADJUSTER = (0, -96, -9)
CYLINDER = (0, 95, 8)
PLATE_Y = 588
LEVER = (51, 58, -13)
SHOES = [
    r("_Right brake shoe"),
    r("_Left brake shoe"),
    m("spring_upper", at=(0, 54, 14)),
    m("spring_lower", at=(0, -54, 14)),
]
PLATE = [
    m("backplate"),
    m("parking_lever", at=LEVER),
    m("lever_nose", at=LEVER),
    m("lever_strut"),
    m("lever_pin", at=LEVER),
    *(m("hold_down", at=(x, 0, -1)) for x in (-88, 88)),
]

ITEMS = {
    "Adjuster wedge": [m("wedge_advancing")],
    "Adjuster block": [m("adjuster_block")],
    "Adjuster plunger": [m("plunger_right")],
    "Brake shoe": [r("_Right brake shoe")],
    "Shoe return spring": [m("spring_upper")],
    "Rear brake backplate": PLATE,
    "Rear piston and cup": [r("_Right wheel piston")],
    "Rear cylinder body": [
        m("wheel_cylinder"),
        m("wheel_cylinder_union"),
        m("wheel_cylinder_bleeder", at=(-22, 11, -15), rot=(180, 0, 0)),
    ],
    "Rear brake drum": [m("drum"), m("drum_mount")],
    "Adjuster awaiting plungers": [r("Adjuster block"), r("Adjuster wedge")],
    "Two-ended adjuster": [
        r("Adjuster awaiting plungers"),
        m("plunger_right"),
        m("plunger_left"),
    ],
    "Brake shoe assembly": SHOES,
    "Backplate awaiting its cylinder": [r("Rear brake backplate"), r("Brake shoe assembly")],
    "Rear wheel cylinder": [
        r("Rear cylinder body"),
        r("_Right wheel piston"),
        r("_Left wheel piston"),
    ],
    "Shoes awaiting their cylinder": [
        r("Backplate awaiting its cylinder"),
        r("Two-ended adjuster", at=ADJUSTER),
    ],
    "Shoes awaiting their adjuster": [
        r("Backplate awaiting its cylinder"),
        r("Rear wheel cylinder", at=CYLINDER),
    ],
    "Brake awaiting its drum": [
        r("Backplate awaiting its cylinder"),
        r("Two-ended adjuster", at=ADJUSTER),
        r("Rear wheel cylinder", at=CYLINDER),
    ],
    "Drum brake": [
        r("Brake awaiting its drum"),
        m("drum_cut"),
        m("drum_mount"),
        m("drum_marker"),
    ],
    "_Supported drum brake": [
        r("Drum brake"),
        m("axle_register"),
        m("hub_bearing"),
        m("hub_section"),
        r("14:_Rear wire hub", at=(0, 0, FLANGE_Y - PLATE_Y)),
    ],
    "_Enclosed drum brake": [r("Brake awaiting its drum"), r("Rear brake drum")],
    "_Right brake shoe": [m("shoe"), m("shoe_lining")],
    "_Left brake shoe": [m("shoe_left"), m("shoe_lining_left")],
    "_Right wheel piston": [m("wheel_piston"), m("wheel_cup")],
    "_Left wheel piston": [m("wheel_piston_left"), m("wheel_cup_left")],
}
SCALE = dict.fromkeys(
    (
        "Adjuster wedge",
        "Adjuster block",
        "Adjuster plunger",
        "Adjuster awaiting plungers",
        "Two-ended adjuster",
        "Rear piston and cup",
        "Rear cylinder body",
        "Rear wheel cylinder",
    ),
    1.35,
)
DISPLAY = {"Rear brake drum": "_Sectioned drum", "Drum brake": "_Supported drum brake"}
ITEMS["_Sectioned drum"] = [m("drum_cut"), m("drum_mount"), m("drum_marker")]
HIGHLIGHTS = {
    "Adjuster awaiting plungers": ["Adjuster wedge"],
    "Two-ended adjuster": ["plunger_right", "plunger_left"],
    "Brake shoe assembly": ["_Right brake shoe", "_Left brake shoe"],
    "Backplate awaiting its cylinder": ["Brake shoe assembly"],
    "Rear wheel cylinder": ["_Right wheel piston", "_Left wheel piston"],
    "Shoes awaiting their cylinder": ["Two-ended adjuster"],
    "Shoes awaiting their adjuster": ["Rear wheel cylinder"],
}
REWARDS = {"Drum brake": 4.2}


def shoe_motion(name, pressure):
    # A 1 mm running clearance at the lining needs about half a degree of
    # motion around the adjuster. The opening at the cylinder is larger.
    if name in ("_Right brake shoe", "_Left brake shoe"):
        side = 1 if name == "_Right brake shoe" else -1
        return turn("Z", -0.536 * side * pressure, (side * 37, -100, 0))
    if name in ("spring_upper", "spring_lower"):
        opening = 2.88 if name == "spring_upper" else 0.86
        return stretch((1 + opening * pressure / 150, 1, 1))
    return None


def motion(reward, name, t):
    pressure = sin(pi * t) ** 2
    if name in ("_Right wheel piston", "_Left wheel piston"):
        side = 1 if name == "_Right wheel piston" else -1
        return slide((1.82 * side * pressure, 0, 0))
    if name in ("drum_marker", "14:_Rear wire hub", "hub_section"):
        # Keep the cutaway still while the hub and the witness rotate together.
        return turn("Z", 360 * t + (180 / pi) * sin(2 * pi * t))
    return shoe_motion(name, pressure)
