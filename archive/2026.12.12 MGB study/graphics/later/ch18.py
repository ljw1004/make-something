"""The banjo wheel and its column move a transverse rack and two steering arms."""

from math import atan2, cos, degrees, hypot, pi, radians, sin
from pathlib import Path

from later.ch16 import KINGPIN_Y
from later.workshop import m, r, slide, stretch, turn

MODEL = Path(__file__).resolve().parents[1] / "models" / "steering-rack.sculta"
SOURCE = MODEL.read_text().replace('units("mm")', "")
EYE = (-2, 6, 10)
PX = 0.237

RACK_POSITION = (135, 0, -26)
PINION_CENTRE = (-16, -375, -16 * 3**0.5)
COLUMN_ROTATION = (0, -60, 0)
COLUMN_FIT = (-16 - 20 * 3**0.5, -375, PINION_CENTRE[2] + 20)
PINION_RADIUS = 20.4
RACK_END = 448
ARM_X, ARM_Y = 135, 8
ROD_X = ARM_X - RACK_POSITION[0]
ROD_Y = KINGPIN_Y + ARM_Y - RACK_END
ROD_LENGTH = hypot(ROD_X, ROD_Y)
ROD_ROTATION = degrees(atan2(-ROD_X, ROD_Y))
WHEEL_INSPECTION = PX
RACK_INSPECTION = PX
COLUMN_ORIGIN = (0, 0, 1228)

SCALE = {
    "Steering wheel rim": WHEEL_INSPECTION,
    "Steering wheel without a rim": WHEEL_INSPECTION,
    "Banjo steering wheel": WHEEL_INSPECTION,
    "Steering pinion": 0.82,
    "Steering rack bar": RACK_INSPECTION,
    "Steering rack case": RACK_INSPECTION,
    "Unhoused steering rack": RACK_INSPECTION,
    "Rack awaiting its rods": RACK_INSPECTION,
    "Rack awaiting its steering column": RACK_INSPECTION,
    "Steering rod": 0.38,
}
INITIAL = {
    name: turn("Y", COLUMN_ROTATION[1])
    for name in (
        "Steering wheel rim",
        "Steering wheel without a rim",
        "Banjo steering wheel",
        "Steering column",
        "Steering column assembly",
    )
}

WIRES = [
    m("wheel_wire", rot=(0, 0, spoke + offset))
    for spoke in (0, 120, 240)
    for offset in (-7.8, -2.6, 2.6, 7.8)
]
WIRES += [m("wire_ferrule", rot=(0, 0, a - 7)) for a in (0, 120, 240)]
BANJO_CENTRE = [m("wheel_boss"), m("horn_push"), m("horn_badge")]
RACK = [m("rack_bar"), *(m("rack_tooth", at=(0, -375 + (i + 0.5) * 3.4 * pi, 0)) for i in range(-5, 7))]
COLUMN = [
    m("column_tube"),
    m("column_shaft"),
    m("column_yoke", at=(0, 0, 28), rot=(0, 180, 0)),
    m("column_yoke", at=(0, 0, -14), rot=(0, 0, 90)),
    m("column_cross", at=(0, 0, 7)),
]
MOUNTS = [
    r("_Near gaiter", at=(0, 442, 0)),
    r("_Far gaiter", at=(0, -442, 0), rot=(0, 0, 180)),
    *(m("track_metal_band", at=(0, y, 0)) for y in (-411, 411)),
]


ITEMS = {
    "Steering wheel rim": [m("wheel_rim")],
    "Steering pinion": [m("pinion", at=PINION_CENTRE, rot=COLUMN_ROTATION)],
    "Steering rack bar": RACK,
    "Steering rack case": [m("rack_case")],
    "Steering column": COLUMN,
    "Steering rod": [m("track_rod"), m("track_joint", at=(0, ROD_LENGTH, 0))],
    "Steering wheel without a rim": [*BANJO_CENTRE, *WIRES],
    "Banjo steering wheel": [r("Steering wheel without a rim"), m("wheel_rim")],
    "Unhoused steering rack": [r("Steering rack bar"), r("Steering pinion")],
    "Rack awaiting its rods": [r("Unhoused steering rack"), m("rack_case")],
    "Steering column assembly": [r("Steering column"), r("Banjo steering wheel", at=COLUMN_ORIGIN)],
    "_Near gaiter": [m("rack_gaiter")],
    "_Far gaiter": [m("rack_gaiter")],
    "_Near steering rod": [r("Steering rod")],
    "_Far steering rod": [r("Steering rod")],
    "Rack awaiting its steering column": [
        r("Rack awaiting its rods"),
        *MOUNTS,
        r("_Near steering rod", at=(0, RACK_END, 0), rot=(0, 0, ROD_ROTATION)),
        r("_Far steering rod", at=(0, -RACK_END, 0), rot=(0, 0, 180 - ROD_ROTATION)),
    ],
    "Steering gear": [
        r("Rack awaiting its steering column"),
        r("Steering column assembly", at=COLUMN_FIT, rot=COLUMN_ROTATION),
    ],
    "Front suspension": [r("17:Front suspension"), r("Steering gear", at=RACK_POSITION)],
}
HIGHLIGHTS = {
    "Unhoused steering rack": ["Steering pinion"],
    "Rack awaiting its steering column": [
        "_Near steering rod",
        "_Far steering rod",
        "rack_gaiter",
        "track_metal_band",
    ],
}
REWARDS = {"Front suspension": 4.4}


def steering_angles(side, travel):
    """Intersect the steering arm circle with the fixed-length track rod."""
    low, high = -0.6, 0.6
    for _ in range(30):
        angle = (low + high) / 2
        dx = ARM_X * cos(angle) - side * ARM_Y * sin(angle) - RACK_POSITION[0]
        dy = ARM_X * sin(angle) + side * (KINGPIN_Y + ARM_Y * cos(angle) - RACK_END) - travel
        if side * (hypot(dx, dy) - ROD_LENGTH) < 0:
            low = angle
        else:
            high = angle
    return degrees(angle), degrees(atan2(-side * dx, side * dy)) - side * ROD_ROTATION


def motion(reward, name, t):
    steer = 105 * sin(2 * pi * t)
    travel = PINION_RADIUS * radians(steer)
    if name in ("Banjo steering wheel", "column_shaft", "column_yoke", "column_cross"):
        return turn("Z", steer)
    if name == "pinion":
        return turn((-3**0.5, 0, 1), steer, pivot=PINION_CENTRE)
    if name == "Steering rack bar":
        return slide((0, travel, 0))
    for prefix, side in (("_Near", 1), ("_Far", -1)):
        if name == prefix + " gaiter":
            return stretch((1, 1 + side * travel / 61, 1), pivot=(0, side * 400, 0))
        if name in (prefix + " swivel pivot", prefix + " steering rod"):
            yaw, swing = steering_angles(side, travel)
            if name.endswith("pivot"):
                return turn("Z", yaw)
            return slide((0, travel, 0)) @ turn("Z", swing, (0, side * RACK_END, 0))
    return None
