"""A single master cylinder sends pedal pressure to two opposed-piston disc brakes."""

from math import pi, sin
from pathlib import Path

from later.workshop import m, r, slide, stretch, turn

MODEL = Path(__file__).resolve().parents[1] / "models" / "front-hydraulics.sculta"
SOURCE = (
    MODEL.read_text().replace('units("mm")', "")
    + "\n"
    + """
disc_far = disc | scale(1,-1,1)
disc_mark_far = disc_mark | scale(1,-1,1)
piston_far = caliper_piston
piston_near = caliper_piston
pad_lining_far = pad_lining
pad_back_far = pad_back
fluid_near = pressure_bead
fluid_far = pressure_bead
"""
)
EYE = (5, 7, 5)
PX = 0.231
# In the cockpit the three pedal pads sit at about X 240, Z 430.
# This also puts the brake pad above the footwell carpet.
MASTER_AT = (-869, -375, 322)
DISC_Y = 562
CAL_AT = (-103, 0, 62)
CAL_ROT = (0, -59, 0)
NEAR = (-90, 0, 0)
FAR = (90, 0, 0)
MASTER_ASSEMBLY = [
    m("master_body"),
    m("reservoir", at=(72, 0, 0)),
    m("reservoir_lid", at=(72, 0, 0)),
    m("reservoir_oil", at=(72, 0, 0)),
    m("master_union", at=(140, 0, 0)),
    m("master_pipe"),
    m("brake_junction"),
    m("near_branch"), m("far_branch"),
]
PEDAL = [
    m("pedal_arm"),
    m("pedal_pad"),
    *(m("pedal_rib", at=(0, 0, z)) for z in (-19, -10, 0, 9, 18)),
]
PIPES = [m("front_near_pipe"), m("front_far_pipe")]
HOSES = [
    m("front_near_hose"),
    m("front_far_hose"),
    m("front_open_union", at=(-165, 404, 24)),
    m("front_open_union", at=(-165, -404, 24)),
]
DISC = [m("disc"), m("disc_mark")]

ITEMS = {
    "Pedal-end piston": [m("master_piston"), m("master_cup"), m("master_spring")],
    "Master cylinder and pipes": MASTER_ASSEMBLY,
    "Brake pedal and rod": [r("_Pivoting brake pedal"), m("pedal_rod")],
    "_Pivoting brake pedal": PEDAL,
    "Caliper seal": [m("caliper_seal", rot=NEAR)],
    "Caliper piston": [m("caliper_piston", rot=NEAR)],
    "Caliper body": [m("caliper_case"), m("caliper_pipe"), m("bleeder", at=(-18, 50, 35))],
    "Pad backing plate": [m("pad_back", rot=NEAR)],
    "Pad friction lining": [m("pad_lining", rot=NEAR)],
    "Front brake disc": DISC,
    "Brake master cylinder": [r("Master cylinder and pipes"), r("Pedal-end piston"), m("master_fluid")],
    "Brake pedal assembly": [r("Brake master cylinder"), r("Brake pedal and rod")],
    "Empty caliper bores": [
        r("Caliper body"),
        r("Caliper seal", at=(0, 37, 0)),
        r("Caliper seal", at=(0, -37, 0)),
    ],
    "Padless brake caliper": [
        r("Empty caliper bores"),
        m("piston_near", at=(0, 24, 0), rot=NEAR),
        m("piston_far", at=(0, -24, 0), rot=FAR),
    ],
    "Brake pad": [r("Pad backing plate"), r("Pad friction lining")],
    "_Near active pad": [r("Brake pad")],
    "_Far active pad": [m("pad_lining_far", rot=NEAR), m("pad_back_far", rot=NEAR)],
    "Caliper awaiting its second pad": [
        r("Padless brake caliper"),
        r("_Far active pad", at=(0, -10, 0), rot=(180, 0, 0)),
    ],
    "Caliper ready for its disc": [
        r("Caliper awaiting its second pad"),
        r("_Near active pad", at=(0, 10, 0)),
    ],
    "Disc brake": [
        r("Caliper ready for its disc", at=CAL_AT, rot=CAL_ROT),
        r("Front brake disc"),
        m("caliper_mount"),
    ],
    "_Supported disc": [r("Disc brake"), r("17:Swivelling hub", at=(0, -36, 0))],
    "_Supported far brake": [
        r("One open front brake line"),
        r("17:_Far swivelling hub", at=(0, -526, 0)),
    ],
    "_Far disc brake": [
        r("Caliper ready for its disc", at=CAL_AT, rot=CAL_ROT),
        r("_Far rotor"),
        m("caliper_mount_far"),
    ],
    "_Far rotor": [m("disc_far"), m("disc_mark_far")],
    "_Front master and pipes": [r("Brake pedal assembly", at=MASTER_AT), *PIPES, *HOSES],
    "One open front brake line": [
        r("_Front master and pipes"),
        r("_Far disc brake", at=(0, -DISC_Y, 0)),
    ],
    "_Front hydraulic circuit": [r("One open front brake line"), r("Disc brake", at=(0, DISC_Y, 0))],
    "Front brakes": [
        r("_Front hydraulic circuit"),
        r("17:_Far swivelling hub", at=(0, -526, 0)),
        r("17:_Near swivelling hub", at=(0, 526, 0)),
        m("fluid_near"),
        m("fluid_far"),
    ],
}
# These are sections of the hubs already built in 17. The installed hydraulic
# circuit uses the real two uprights in the returning suspension, once each.
DISPLAY = {"Disc brake": "_Supported disc", "One open front brake line": "_Supported far brake"}
SCALE = dict.fromkeys(
    (
        "Pedal-end piston",
        "Master cylinder and pipes",
        "Brake pedal and rod",
        "Brake master cylinder",
        "Brake pedal assembly",
    ),
    PX,
)
SCALE.update(
    dict.fromkeys(
        (
            "Caliper seal",
            "Caliper piston",
            "Caliper body",
            "Pad backing plate",
            "Pad friction lining",
            "Front brake disc",
            "Empty caliper bores",
            "Padless brake caliper",
            "Brake pad",
            "Caliper awaiting its second pad",
            "Caliper ready for its disc",
            "Disc brake",
        ),
        0.87,
    )
)
HIGHLIGHTS = {
    "Brake master cylinder": ["Pedal-end piston"],
    "Empty caliper bores": ["Caliper seal"],
    "Padless brake caliper": ["piston_near", "piston_far"],
    "Caliper awaiting its second pad": ["_Far active pad"],
    "Caliper ready for its disc": ["_Near active pad"],
    "_Supported far brake": ["_Far disc brake"],
}
REWARDS = {"Front brakes": 4.2}

HOSE_PATH = [
    (-165, 404, 24), (-155, 421, 22), (-139, 436, 28),
    (-117, 450, 42), (-103, 464, 60), (-103, 510, 62),
]


def motion(reward, name, t):
    pressure = sin(pi * t) ** 2
    if name == "_Pivoting brake pedal":
        return turn("Y", -14 * pressure, pivot=(-47, 0, 32))
    if name in ("master_piston", "master_cup", "pedal_rod"):
        return slide((7 * pressure, 0, 0))
    if name == "master_spring":
        return stretch((1 - 0.117 * pressure, 1, 1), pivot=(117, 0, 0))
    if name in ("piston_near", "_Near active pad"):
        return slide((0, -3 * pressure, 0))
    if name in ("piston_far", "_Far active pad"):
        return slide((0, 3 * pressure, 0))
    if name in ("Front brake disc", "_Far rotor", "_Near bearing rotation", "_Far bearing rotation"):
        return turn("Y", 360 * t + (180 / pi) * sin(2 * pi * t))
    if name in ("fluid_near", "fluid_far"):
        station = pressure * (len(HOSE_PATH) - 1)
        i = min(int(station), len(HOSE_PATH) - 2)
        x, y, z = (a + (b - a) * (station - i) for a, b in zip(HOSE_PATH[i], HOSE_PATH[i + 1]))
        side = 1 if name == "fluid_near" else -1
        return slide((x, side * y, z))
    return None


SCALE["Pedal-end piston"] = 0.44


# The caliper is installed at two o'clock. Use that pose from the loose
# seals onward, so fitting the disc does not turn the entire workpiece.
CALIPER_BENCH = (
    "Caliper seal",
    "Caliper piston",
    "Caliper body",
    "Pad backing plate",
    "Pad friction lining",
    "Empty caliper bores",
    "Padless brake caliper",
    "Brake pad",
    "Caliper awaiting its second pad",
    "Caliper ready for its disc",
)
INITIAL = {key: turn("Y", CAL_ROT[1]) for key in CALIPER_BENCH}
