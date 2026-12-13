"""A kingpin sets the steering axis; tapered bearings set the rolling axis."""

from math import cos, pi, sin
from pathlib import Path

from later.ch16 import FAR, KINGPIN_Y
from later.workshop import m, r, turn

MODEL = Path(__file__).resolve().parents[1] / "models" / "front-hub.sculta"
SOURCE = MODEL.read_text().replace('units("mm")', "") + "\nswivel_far = swivel | scale(1,-1,1)\n"
EYE = (5, 7, 5)
PX = 0.247
INSPECTION = 0.9
SPINDLE = (-90, 0, 0)

SCALE = dict.fromkeys(
    (
        "Kingpin",
        "Swivel and stub axle",
        "Outer hub bearing",
        "Hub spacer and shims",
        "Hub with inner bearing",
        "Shimmed pivot block",
        "Uncapped steering pivot",
        "Steering swivel",
        "Hub awaiting outer bearing",
        "Wheel hub",
        "Swivelling hub",
    ),
    INSPECTION,
)


# Look up through the machined inspection window in the hub and races.
VIEWS = dict.fromkeys(SCALE, (7, 4, -5))


def bearing(size):
    radius = 31.5 if size == "large" else 20.7
    count = 16 if size == "large" else 14
    return [
        m(f"inner_race_{size}"),
        m(f"outer_race_{size}"),
        *(
            m(
                f"roller_{size}",
                at=(radius * cos(a), radius * sin(a), 0),
                rot=(0, -8, a * 180 / pi),
            )
            for a in (2 * pi * i / count for i in range(count))
        ),
    ]


PIVOT_BLOCK = [
    m("pivot_block", at=(0, 0, 112)),
    m("pivot_washer", at=(0, 0, 97)),
    m("pivot_shim", at=(0, 0, 94.2)),
]
SPACER = [m("spacer"), m("shim", at=(0, 0, -1.7)), m("shim", at=(0, 0, 39.8))]
HUB = [
    m("hub_casting", rot=SPINDLE),
    m("splines", rot=SPINDLE),
    m("wheel_thread", rot=SPINDLE),
    *(
        m("hub_stud", at=(41 * cos(a), 39, 41 * sin(a)), rot=SPINDLE)
        for a in (pi / 4, 3 * pi / 4, 5 * pi / 4, 7 * pi / 4)
    ),
]

FAR_HUB = r("_Far swivelling hub", at=(0, -KINGPIN_Y, 0))
NEAR_HUB = r("_Near swivelling hub", at=(0, KINGPIN_Y, 0))

ITEMS = {
    "Kingpin": [m("kingpin")],
    "Swivel and stub axle": [m("swivel")],
    "Outer hub bearing": [r("_Outer bearing loose", rot=SPINDLE)],
    "Hub spacer and shims": [r("_Hub spacer loose", rot=SPINDLE)],
    "Hub with inner bearing": [*HUB, r("_Inner bearing", at=(0, 28, 0), rot=SPINDLE)],
    "Shimmed pivot block": PIVOT_BLOCK,
    "Uncapped steering pivot": [r("Swivel and stub axle"), r("Kingpin")],
    "Steering swivel": [r("Uncapped steering pivot"), r("Shimmed pivot block")],
    "Hub awaiting outer bearing": [
        r("Hub with inner bearing"),
        r("Hub spacer and shims", at=(0, 41, 0)),
    ],
    "Wheel hub": [r("Hub awaiting outer bearing"), r("Outer hub bearing", at=(0, 81, 0))],
    "Swivelling hub": [r("Steering swivel"), r("Wheel hub")],
    "_Inner bearing": bearing("large"),
    "_Outer bearing loose": bearing("small"),
    "_Hub spacer loose": SPACER,
    "_Far swivelling hub": [m("kingpin"), r("_Far swivel pivot"), r("Shimmed pivot block")],
    "_Near swivelling hub": [m("kingpin"), r("_Near swivel pivot"), r("Shimmed pivot block")],
    "_Far swivel pivot": [m("swivel_far"), r("_Far bearing rotation", rot=FAR)],
    "_Near swivel pivot": [m("swivel"), r("_Near bearing rotation")],
    "_Far bearing rotation": [r("Wheel hub")],
    "_Near bearing rotation": [r("Wheel hub")],
    "One empty hub mount": [r("16:Front suspension"), FAR_HUB],
    "Front suspension": [r("One empty hub mount"), NEAR_HUB],
}

HIGHLIGHTS = {
    "Uncapped steering pivot": ["Kingpin"],
    "Steering swivel": ["Shimmed pivot block"],
    "Hub awaiting outer bearing": ["Hub spacer and shims"],
    "Wheel hub": ["Outer hub bearing"],
    "One empty hub mount": ["_Far swivelling hub"],
}
REWARDS = {"Front suspension": 4.5}


def motion(reward, name, t):
    if name == "_Near bearing rotation" and t <= 0.5:
        return turn("Y", 360 * (1 - cos(2 * pi * t)))
    if name == "_Near swivel pivot" and t > 0.5:
        return turn("Z", 24 * sin(2 * pi * (t - 0.5)) ** 2)
    return None
