"""The front beam stays in place while its corners and anti-roll bar are built."""

from math import asin, degrees, pi, sin
from pathlib import Path

from later.workshop import m, r, slide, stretch, turn

MODEL = Path(__file__).resolve().parents[1] / "models" / "front-suspension.sculta"
SOURCE = (
    MODEL.read_text().replace('units("mm")', "")
    + "\n"
    + "\n".join(f"witness_{i} = bar_paint" for i in range(17))
)

EYE = (5, 7, 5)
PX = 0.247
PIVOT = 297
KINGPIN_Y = 526
LOWER_Z = -109
DAMPER_Y = 352
DAMPER_Z = 169
WHEEL_Y = 624
FAR = (0, 0, 180)
SMALL = 0.45

SCALE = dict.fromkeys(
    (
        "Lower suspension arm",
        "Spring pan",
        "Front coil spring",
        "Damper piston and link",
        "Damper rocker and arms",
        "Damper case",
        "Bar end link",
        "Empty spring pan on arm",
        "Sprung lower arm",
        "Unhoused damper pistons",
        "Front lever damper",
    ),
    SMALL,
)

UPPER = [m("damper_arms"), m("damper_rocker")]
PISTONS = [m("damper_piston", at=(0, y, -54), rot=(0, 0, 90)) for y in (-49, 15)]
CASE = [m("damper_case"), m("damper_plug", at=(-42, -40, 19))]
BAR_BODY = [
    m("bar_span", at=(182, 0, -33)),
    m("bar_end"),
    m("bar_end_far"),
    *(m(f"witness_{i}", at=(0, y, 0)) for i, y in enumerate(range(-384, 385, 48))),
]
SOURCE += "\nbar_end_far = bar_end | scale(1,-1,1)\n"
BAR_LINKS = [
    m("bar_link", at=(48, 473, LOWER_Z)),
    m("bar_link_far", at=(48, -473, LOWER_Z)),
]
SOURCE += "bar_link_far = bar_link\n"

BASE = [
    m("crossmember"),
    m("turret", at=(0, PIVOT, 0)),
    m("turret", at=(0, -PIVOT, 0), rot=FAR),
    *(m("bracket", at=(0, y, 0)) for y in (-182, 182)),
]
CLAMPS = [m(part, at=(182, y, -33)) for y in (-182, 182) for part in ("bar_clamp", "bar_strap")]

FAR_LOWER = r("_Far sprung corner", at=(0, -PIVOT, LOWER_Z), rot=FAR)
NEAR_LOWER = r("_Near sprung corner", at=(0, PIVOT, LOWER_Z))
FAR_UPPER = r("_Far damper", at=(0, -DAMPER_Y, DAMPER_Z), rot=FAR)
NEAR_UPPER = r("_Near damper", at=(0, DAMPER_Y, DAMPER_Z))

ITEMS = {
    "Lower suspension arm": [m("lower_arm")],
    "Spring pan": [m("spring_pan")],
    "Front coil spring": [m("coil_free")],
    "Damper piston and link": [PISTONS[0]],
    "Damper rocker and arms": UPPER,
    "Damper case": CASE,
    "Bar end link": [m("bar_link")],
    "Anti-roll bar": BAR_BODY,
    "Empty spring pan on arm": [m("spring_pan"), m("lower_arm")],
    "Sprung lower arm": [r("Empty spring pan on arm"), m("coil_free", at=(0, 105, -6))],
    "Unhoused damper pistons": [*UPPER, *PISTONS],
    "Front lever damper": [*CASE, r("Unhoused damper pistons")],
    "Anti-roll bar assembly": [*BAR_BODY, *BAR_LINKS],
    "_Far sprung corner": [r("_Far wishbone"), r("_Far coil")],
    "_Near sprung corner": [r("_Near wishbone"), r("_Near coil")],
    "_Far wishbone": [r("Empty spring pan on arm")],
    "_Near wishbone": [r("Empty spring pan on arm")],
    "_Far coil": [m("coil_free", at=(0, 105, -6))],
    "_Near coil": [m("coil_free", at=(0, 105, -6))],
    **{
        f"_{side} damper": [*CASE, r(f"_{side} lever"), r(f"_{side} long piston"), r(f"_{side} short piston")]
        for side in ("Near", "Far")
    },
    **{f"_{side} long piston": [PISTONS[0]] for side in ("Near", "Far")},
    **{f"_{side} short piston": [PISTONS[1]] for side in ("Near", "Far")},
    "_Far lever": UPPER,
    "_Near lever": UPPER,
    "Beam with one sprung corner": [*BASE, FAR_LOWER, FAR_UPPER],
    "Front beam with empty spring seat": [r("Beam with one sprung corner"), NEAR_UPPER],
    "Beam awaiting its dampers": [r("Beam with one sprung corner"), NEAR_LOWER],
    "Suspension without an anti-roll bar": [
        r("Beam with one sprung corner"),
        NEAR_LOWER,
        NEAR_UPPER,
    ],
    "Front suspension": [r("Suspension without an anti-roll bar"), r("Anti-roll bar assembly"), *CLAMPS],
}
HIGHLIGHTS = {
    "Unhoused damper pistons": ["damper_piston"],
    "Front lever damper": ["Unhoused damper pistons"],
    "Anti-roll bar assembly": ["bar_link", "bar_link_far"],
    "Front beam with empty spring seat": ["_Near damper"],
    "Beam awaiting its dampers": ["_Near sprung corner"],
}
REWARDS = {"Front suspension": 4.8}


def motion(reward, name, t):
    # First both wheels meet a broad ridge. The second ridge reaches one wheel.
    both = sin(2 * pi * t) ** 2 if t < 0.5 else 0
    near = both if t < 0.5 else sin(2 * pi * t) ** 2
    far = both
    for side, lift in (("Near", near), ("Far", far)):
        travel = 48 * lift
        if name == f"_{side} wishbone":
            return turn("X", degrees(asin(travel / 229)))
        if name == f"_{side} lever":
            return turn("X", degrees(asin(travel / 174)))
        if name == f"_{side} long piston":
            return slide((0, 0, -49 * travel / 174))
        if name == f"_{side} short piston":
            return slide((0, 0, 15 * travel / 174))
        if name == f"_{side} coil":
            seat_lift = travel * 105 / 229
            return stretch((1, 1, 1 - seat_lift / 184), pivot=(0, 105, 178))
    if name in ("bar_link", "bar_link_far"):
        from later.ch22 import end_motion
        sign = 1 if name == "bar_link" else -1
        lift = near if sign == 1 else far
        y = sign * 473
        lower, upper = (48, y, LOWER_Z), (48, y, -33)
        arm = turn("X", sign * degrees(asin(48 * lift / 229)), (0, sign * PIVOT, LOWER_Z))
        end = turn("Y", 21 * lift, (182, 0, -33))
        return end_motion(lower, upper, (arm @ [*lower, 1])[:3], (end @ [*upper, 1])[:3])
    if name == "bar_end":
        return turn("Y", 21 * near, pivot=(182, 0, -33))
    if name == "bar_end_far":
        return turn("Y", 21 * far, pivot=(182, 0, -33))
    if name.startswith("witness_"):
        index = int(name.split("_")[1]) / 16
        return turn("Y", 21 * (far * (1 - index) + near * index), pivot=(182, 0, -33))
    return None


SCALE["Damper piston and link"] = 0.81
