"""Crossed spokes, a rim band under the tube and the wheel's two-eared spinner."""

from pathlib import Path

from later.ch16 import WHEEL_Y
from later.ch17 import SPINDLE
from later.workshop import m, r, turn

MODEL = Path(__file__).resolve().parents[1] / "models" / "wire-wheel.sculta"
SOURCE = MODEL.read_text().replace('units("mm")', "")
EYE = (5, 7, 5)
PX = 0.204

WHEEL_ROTATIONS = (SPINDLE, (-90, 0, 180))
SPINNER_CENTRE = 654
WIRE = [m(part) for part in ("wheel_hub", "wire_inner_set", "wire_outer_set", "nipple_set", "rim")]
VALVE = [m("valve"), m("valve_cap")]
TYRE = [m("tire"), m("tread")]

ITEMS = {
    "Inner tube": [m("inner_tube"), *VALVE],
    "Road tyre": TYRE,
    "Rim band": [m("rim_band")],
    "Wheel spinner": [m("spinner"), m("spinner_arrow", rot=(0, 0, 180)), m("undo_stamp", rot=(0, 0, 180))],
    "_Right spinner": [m("spinner"), m("right_arrow", rot=(0, 0, 180)), m("undo_stamp", rot=(0, 0, 180))],
    "Laced wire wheel": WIRE,
    "Tyre ready for its rim": [r("Road tyre"), r("Inner tube")],
    "Tyreless wire wheel": [r("Laced wire wheel"), r("Rim band")],
    "Road wheel": [r("Tyreless wire wheel"), *TYRE, r("Inner tube")],
    "_Road wheel complete": [r("Road wheel")],
    "_Front far road wheel": [r("_Road wheel complete", rot=WHEEL_ROTATIONS[1])],
    "_Front near road wheel": [r("_Road wheel complete", rot=WHEEL_ROTATIONS[0])],
    "_Front far spinner": [r("_Right spinner", rot=WHEEL_ROTATIONS[1])],
    "_Front near spinner": [r("Wheel spinner", rot=WHEEL_ROTATIONS[0])],
    "One bare front hub": [r("18:Front suspension"), r("_Front far road wheel", at=(0, -WHEEL_Y, 0))],
    "Wheels awaiting their spinners": [
        r("One bare front hub"),
        r("_Front near road wheel", at=(0, WHEEL_Y, 0)),
    ],
    "Front running gear": [
        r("Wheels awaiting their spinners"),
        r("_Front far spinner", at=(0, -SPINNER_CENTRE, 0)),
        r("_Front near spinner", at=(0, SPINNER_CENTRE, 0)),
    ],
}
SCALE = {"Wheel spinner": 0.56}
INITIAL = {
    name: turn("X", SPINDLE[0])
    for name in (
        "Inner tube",
        "Road tyre",
        "Rim band",
        "Wheel spinner",
        "Laced wire wheel",
        "Tyre ready for its rim",
        "Tyreless wire wheel",
        "Road wheel",
    )
}
HIGHLIGHTS = {
    "Tyre ready for its rim": ["Inner tube"],
    "Tyreless wire wheel": ["Rim band"],
}
REWARDS = {"Front running gear": 4.2}


def motion(reward, name, t):
    if name in (
        "_Front far road wheel",
        "_Front near road wheel",
        "_Front far spinner",
        "_Front near spinner",
        "_Far bearing rotation",
        "_Near bearing rotation",
    ):
        return turn("Y", 360 * t)
    return None
