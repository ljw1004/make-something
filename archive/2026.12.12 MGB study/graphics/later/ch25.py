"""Door and single-arm wind-up regulator. +X is forward on the car."""

from math import cos, pi, radians, sin

from later.workshop import m, r, slide, turn

SOURCE = """
def window_outline() = [(-519,239),(211,239),(222,475),(210,520),
 (181,545),(134,558),(-487,558),(-509,537),(-517,493)]
side_glass = glass(extrude2d(window_outline(),-5,5) | rot(90,0,0))
glass_edge = alloy(tube([(-516,1,249),(-514,1,490),(-506,1,535),
 (-485,1,557),(134,1,558),(181,1,545),(210,1,520),(220,1,476)],r=2.1))
bottom_track = metal(sheet([[(-528,-18,213),(-528,-12,209),(-528,10,209),
 (-528,16,213),(-528,16,235),(-528,4,235),(-528,4,240),(-528,13,240)],
 [(225,-18,213),(225,-12,209),(225,10,209),(225,16,213),
 (225,16,235),(225,4,235),(225,4,240),(225,13,240)]],t=3.2))
side_glass_far = glass(side_glass | mirror(y))
glass_edge_far = alloy(glass_edge | mirror(y))
bottom_track_far = metal(bottom_track | mirror(y))
def channel(p) = alloy(extrude2d([(-11,-11),(11,-11),(11,0),(8,10),
 (5,10),(5,-7),(-5,-7),(-5,10),(-8,10),(-11,0)],171,557)) | move(p,0,0)
def lining(p) = rubber(sheet([[(p-5,-7,171),(p+5,-7,171),(p+5,10,171)],
 [(p-5,-7,557),(p+5,-7,557),(p+5,10,557)]],t=2.7))
felt_channel = channel(-520)
felt_lining = lining(-520)
front_channel = channel(222)
front_felt = lining(222)

def axle(r,h,z0) = cyl(r,h,z0=z0,segs=44) | rot(90,0,0)
window_roller = ivory(axle(12.5,12,-5) | add(axle(10.2,4,7)))
roller_pin = metal(axle(4.2,45,-22))
arm_plate = metal(extrude2d([(11,-22),(-55,-30),(-297,-19),(-381,-10),
 (-391,0),(-383,12),(-285,16),(-59,26),(13,21),(25,4)],-3.8,3.8)
 | cut(cyl(6.5,13,z0=-6.5,segs=30))
 | cut(cyl(4.3,12,z0=-6,segs=24) | move(-386,0,0))
 | rot(90,0,0))
window_sector = brass(gear(46,m=3.2,h=7,bore=24)
 | intersect(extrude2d([(0,-26),(33,-88),(105,-88),(105,89),(32,88),(0,26)],-9,10))
 | rot(90,0,0) | move(0,11,0))
window_pivot = alloy(axle(23,7,-8) | add(axle(11,15,-8)))
crank_pinion = metal(gear(10,m=3.2,h=10,bore=5) | rot(90,0,0))
# The handle emerges on the cabin side of the door. Its spindle passes
# from the sector pinion through the inner skin, clear of the glass.
crank_arm = alloy(tube([(0,-4,0),(0,12,0),(10,29,9),(31,34,39),(47,36,64)],r=8))
crank_knob = black(axle(13,15,-44) | move(47,0,64))

def door_row(x,s,bottom,top) = [(x,s*24,bottom),(x,s*35,bottom+23),
 (x,s*43,bottom+82),(x,s*40,bottom+171),(x,s*28,top-22),(x,s*14,top),
 (x,s*3,top-3)]
def near_skin() = sheet([
 door_row(-561,-1,15,294),door_row(-539,-1,7,309),door_row(-448,-1,2,322),
 door_row(-260,-1,0,326),door_row(0,-1,0,326),door_row(229,-1,0,320),
 door_row(438,-1,1,307),door_row(532,-1,12,291),door_row(552,-1,31,282)],t=7)
door_outer = coachwork(near_skin())
door_outer_far = coachwork(near_skin() | mirror(y))
door_outer_cut = coachwork(sheet([
 door_row(-561,-1,15,294),door_row(-539,-1,7,309),door_row(-448,-1,2,322),
 door_row(-384,-1,0,324)],t=7))
door_outer_cut_front = coachwork(sheet([
 door_row(269,-1,0,317),door_row(438,-1,1,307),door_row(532,-1,12,291),
 door_row(552,-1,31,282)],t=7))
door_inner = black(sheet([
 [(-534,18,39),(-537,18,286),(-482,26,307)],
 [(-447,24,17),(-447,30,293),(-417,28,307)],
 [(378,26,20),(378,29,265),(413,25,290)],
 [(535,20,39),(538,20,261),(548,10,269)]],t=6))
door_inner_far = black(door_inner | mirror(y))
door_bottom = coachwork(sheet([
 [(-540,-32,16),(-540,16,17),(-538,26,48)],
 [(-429,-36,6),(-429,17,9),(-429,26,42)],
 [(430,-35,6),(430,17,9),(430,26,45)],
 [(541,-26,27),(541,15,32),(538,25,58)]],t=8))
door_bottom_far = coachwork(door_bottom | mirror(y))
door_top_roll = black(tube([(-549,13,299),(-443,17,314),(-265,16,320),
 (0,17,320),(224,16,314),(433,14,300),(541,12,288)],r=8))
door_top_roll_far = black(door_top_roll | mirror(y))
vent_shape = extrude2d([(233,321),(484,303),(459,369),(278,551),
 (251,554),(232,530)],-4,4) | rot(90,0,0)
vent_glass = glass(vent_shape | move(0,1,0))
vent_frame = alloy(tube([(233,0,317),(487,0,299),(456,0,370),(275,0,554),
 (250,0,556),(229,0,532),(233,0,317)],r=7))
vent_latch = alloy(tube([(246,4,365),(246,30,365),(271,37,369)],r=6))
vent_latch_far = alloy(vent_latch | mirror(y))
door_hinge = metal(box(66,11,37,at=(-13,0,0)) | bevel(all,4)
 | add(axle(8.5,34,-17) | rot(90,0,0) | move(23,0,0)))
door_hinge_far = metal(door_hinge | mirror(y))
handle = alloy(tube([(-22,0,0),(-17,-21,3),(9,-27,7),(92,-25,9),
 (110,-10,4),(112,0,0)],r=10))
button = alloy(axle(12,8,18) | move(-10,0,6))
release_link = metal(tube([(-19,10,9),(-51,16,8),(-83,17,22),(-113,11,28)],r=4.5))
door_latch = metal(box(42,25,63,at=(-112,8,22)) | bevel(all,4))
latch_tongue = brass(extrude2d([(-143,5),(-123,-3),(-101,4),(-101,30),(-120,37),(-142,25)],-5,5)
 | rot(90,0,0) | move(0,18,0))
handle_far = alloy(handle | mirror(y))
button_far = alloy(button | mirror(y))
release_link_far = metal(release_link | mirror(y))
door_latch_far = metal(door_latch | mirror(y))
latch_tongue_far = brass(latch_tongue | mirror(y))
striker = metal(box(10,55,83) | bevel(all,7)
 | cut(cyl(5,22,segs=22) | rot(0,90,0) | move(-11,0,-25))
 | cut(cyl(5,22,segs=22) | rot(0,90,0) | move(-11,0,25))
 | add(box(23,32,27,at=(9,0,0)) | bevel(all,4)))
"""

EYE = (4, -8, 5)
PX = 0.083
DOOR_BOTTOM = 460
DOOR_Y = 711
PIVOT = (150, 21, 98)
CRANK = (239, 29, 98)
ARM_LENGTH = 386
START_ANGLE = 18
ROLLER = (
    PIVOT[0] - ARM_LENGTH * cos(radians(START_ANGLE)),
    0,
    PIVOT[2] + ARM_LENGTH * sin(radians(START_ANGLE)),
)

GLASS = [m("side_glass"), m("glass_edge")]
TRACK = [m("bottom_track")]
GUIDE = [m("felt_channel"), m("felt_lining")]
GUIDES = [*GUIDE, m("front_channel"), m("front_felt")]
ROLLER_PARTS = [m("window_roller", at=ROLLER), m("roller_pin", at=ROLLER)]
ARM = [
    *[m(name, at=PIVOT, rot=(0, START_ANGLE, 0)) for name in ("arm_plate", "window_sector")],
    m("window_pivot", at=PIVOT),
    *[m(name, at=CRANK) for name in ("crank_pinion", "crank_arm", "crank_knob")],
]
DOOR = [
    *[
        m(name)
        for name in (
            "door_outer",
            "door_bottom",
            "door_top_roll",
            "vent_glass",
            "vent_frame",
            "vent_latch",
        )
    ],
    m("door_hinge", at=(529, 0, 112)),
    m("door_hinge", at=(539, 0, 238)),
]
DOOR_FAR = [
    *[
        m(name)
        for name in (
            "door_outer_far",
            "door_bottom_far",
            "door_top_roll_far",
            "door_inner_far",
            "vent_glass",
            "vent_frame",
            "vent_latch_far",
        )
    ],
    m("door_hinge_far", at=(529, 0, 112)),
    m("door_hinge_far", at=(539, 0, 238)),
]
DOOR_CUT = [m("door_outer_cut"), m("door_outer_cut_front"), *DOOR[1:]]
HANDLE = [
    m(name, at=(-410, -37, 274))
    for name in (
        "handle",
        "button",
        "release_link",
        "door_latch",
        "latch_tongue",
    )
]
HANDLE_FAR = [
    m(name + "_far", at=(-410, 37, 274))
    for name in (
        "handle",
        "button",
        "release_link",
        "door_latch",
        "latch_tongue",
    )
]
NEAR = (0, -DOOR_Y, DOOR_BOTTOM)
FAR = (0, DOOR_Y, DOOR_BOTTOM)
STRIKERS = [m("striker", at=(-565, side * 707, 732)) for side in (-1, 1)]

ITEMS = {
    "Bottom window track": TRACK,
    "Side window glass": GLASS,
    "Felt side track": GUIDE,
    "Window roller": ROLLER_PARTS,
    "Window crank and arm": ARM,
    "Door handle and latch": HANDLE,
    "Door with vent window": DOOR_CUT,
    "Door striker": [STRIKERS[0]],
    "Glass without side guides": [*GLASS, *TRACK],
    "Glass awaiting its lifting arm": [*GLASS, *TRACK, *GUIDES],
    "Window regulator": [*ARM, *ROLLER_PARTS],
    "Hand-cranked window": [*GLASS, *TRACK, *GUIDES, *ARM, *ROLLER_PARTS],
    "Door without a handle": [*DOOR_CUT, r("Hand-cranked window")],
    "Door without wind-up glass": [*DOOR_CUT, *HANDLE],
    "Roadster door": [*DOOR_CUT, *HANDLE, r("Hand-cranked window")],
    "Body awaiting its doors": [r("24:Intact bodyshell"), *STRIKERS],
    "One empty doorway": [r("Body awaiting its doors"), r("Roadster door", at=NEAR)],
    "Passenger door": [
        *DOOR_FAR,
        *HANDLE_FAR,
        *GUIDES,
        m("side_glass_far"),
        m("glass_edge_far"),
        m("bottom_track_far"),
    ],
    "Complete driver's door": [*DOOR, m("door_inner"), *HANDLE, *GLASS, *TRACK, *GUIDES],
    "Body with closed doors": [
        r("Body awaiting its doors"),
        r("Complete driver's door", at=NEAR),
        r("Passenger door", at=FAR),
    ],
    "Roadster body": [r("One empty doorway"), r("Passenger door", at=FAR)],
}
# For the demonstration place the mechanism meshes at the body datum so
# changes of angle and height share the same fixed regulator pivots.
ITEMS["Roadster body"] = [
    r("Body awaiting its doors"),
    r("Passenger door", at=FAR),
    *[
        m(p.name, at=tuple(a + b for a, b in zip(p.at, NEAR)), rot=p.rot)
        for p in (*DOOR_CUT, *HANDLE, *GLASS, *TRACK, *GUIDES, *ARM, *ROLLER_PARTS)
    ],
]

WINDOW = (
    "Bottom window track",
    "Side window glass",
    "Felt side track",
    "Window roller",
    "Window crank and arm",
    "Glass without side guides",
    "Glass awaiting its lifting arm",
    "Window regulator",
    "Hand-cranked window",
)
DOORS = (
    "Door handle and latch",
    "Door with vent window",
    "Door without a handle",
    "Door without wind-up glass",
    "Roadster door",
)
SCALE = {**{name: 0.22 for name in (*WINDOW, *DOORS)}, "Window roller": 2.25, "Door striker": 0.8}
VIEWS = {name: (2, -8, 3.5) for name in (*WINDOW, *DOORS)}
FINE_MARKS = ("Body awaiting its doors", "Window regulator")
HIGHLIGHTS = {
    "Glass without side guides": ["bottom_track"],
    "Glass awaiting its lifting arm": [part.name for part in GUIDES],
    "Window regulator": [part.name for part in ROLLER_PARTS],
    "Hand-cranked window": [part.name for part in (*ARM, *ROLLER_PARTS)],
    "Door without wind-up glass": [part.name for part in HANDLE],
    "Body awaiting its doors": ["striker"],
}
ALTERNATIVES = {"Roadster door": {"Door without wind-up glass": []}}
REWARDS = {"Roadster body": 4}


def motion(reward, name, t):
    # The pane begins level with the quarterlight. Lower it, then wind it
    # back to that stop, keeping the roller inside the moving bottom rail.
    angle = -25 * (1 - cos(2 * pi * t)) / 2
    pivot = tuple(a + b for a, b in zip(PIVOT, NEAR))
    crank = tuple(a + b for a, b in zip(CRANK, NEAR))
    if name in ("arm_plate", "window_sector", "window_roller", "roller_pin"):
        return turn("Y", angle, pivot=pivot)
    if name in ("crank_pinion", "crank_arm", "crank_knob"):
        return turn("Y", -4.6 * angle, pivot=crank)
    if name in ("side_glass", "glass_edge", "bottom_track"):
        travel = ARM_LENGTH * (sin(radians(START_ANGLE + angle)) - sin(radians(START_ANGLE)))
        return slide((0, 0, travel))
