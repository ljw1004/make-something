"""The two SU throttles, five head ports and two silencers on the MGB powertrain."""

import itertools
from math import cos, dist, pi, tau

from later import ch07, ch08, ch14, ch15
from later.ch22 import cable_coil, end_motion
from later.workshop import m, r, slide, stretch, turn

PX = 0.129
EYE = (2.5, -8, 6)
BRANCHES = "Exhaust branches"
DOWNPIPE = "Twin exhaust downpipe"
REAR = "Rear silencer"
FRONT = "Front silencer and pipe"
PEDAL = "Accelerator pedal"
CABLE = "Accelerator cable"
OPEN = "Open exhaust downpipe"
SILENCERS = "Silencer assembly"
EXHAUST = "Exhaust system"
PEDAL_ASSEMBLY = "Throttle pedal assembly"
CABLED = "Carburettors with cable"
THROTTLE = "Throttle assembly"
AWAITING_IGNITION = "Engine awaiting ignition"
WITH_EXHAUST = "Engine with exhaust"
NO_INTAKE = "Engine without carburettors"
BARE_PLUGS = "Engine without ignition leads"
NO_EXHAUST = "Engine without an exhaust"
POWERTRAIN = "Powertrain"
CARBURETTORS = "07:Twin SU carburettors"
IGNITION = "08:Ignition system"
DRIVETRAIN = "23:Drivetrain"

PEDAL_PIVOT = (-351, 470, -52)
PEDAL_NIPPLE = (-367, 470, -12)
THROTTLE_PIVOT = (-16, -155, 32)
THROTTLE_END = (-45, -166, 63)
NEAR_PORT = (165, -81, 33)
CENTRE_PORT = (0, -81, 33)
FAR_PORT = (-165, -81, 33)
FRONT_UNION = (92, -171, -58)
REAR_UNION = (-91, -171, -58)
MERGE = (-299, -208, -440)
FRONT_ENTRY = (-555, -221, -458)
FRONT_END = (-907, -221, -458)
REAR_ENTRY = (-1790, -353, -461)
REAR_END = (-2190, -353, -461)
TAIL = (-2503, -394, -443)

FRONT_DROP = [
    FRONT_UNION,
    (96, -171, -97),
    (88, -182, -145),
    (68, -193, -193),
    (33, -201, -252),
    (-22, -209, -303),
    (-117, -209, -372),
    (-199, -209, -417),
    (-265, -208, -439),
    MERGE,
]
REAR_DROP = [
    REAR_UNION,
    (-91, -171, -113),
    (-95, -170, -182),
    (-112, -169, -246),
    (-126, -171, -303),
    (-149, -177, -360),
    (-198, -183, -402),
    (-247, -194, -430),
    MERGE,
]
COLLECTOR = [MERGE, (-355, -208, -442), (-437, -217, -452), (-488, -221, -458)]
FRONT_TUBE = [COLLECTOR[-1], (-520, -221, -458), FRONT_ENTRY]
INTERMEDIATE = [
    FRONT_END,
    (-982, -221, -458),
    (-1157, -235, -456),
    (-1380, -262, -449),
    (-1530, -305, -446),
    (-1611, -342, -456),
    (-1723, -353, -461),
    REAR_ENTRY,
]
TAIL_PIPE = [REAR_END, (-2260, -353, -461), (-2352, -369, -453), (-2466, -393, -443), TAIL]
CABLE_SHEATH = [
    (-338, 470, 4),
    (-342, 466, 57),
    (-357, 441, 99),
    (-324, 368, 120),
    (-299, 265, 127),
    (-283, 135, 124),
    (-258, 0, 114),
    (-228, -65, 96),
    (-200, -125, 69),
    (-164, -160, 51),
    (-114, -167, 55),
    (-75, -190, 57),
]
BENCH_CABLE = [
    CABLE_SHEATH[0], (-375, 470, 51),
    *cable_coil((-438, 514, 55), 44, -pi / 2, -1.65, 19, 11),
]
BENCH_CABLE_TIP = tuple(a + b for a, b in zip(BENCH_CABLE[-1], (-14, -10, 2)))
BENCH_PEDAL_SHIFT = (111, -710, 86)
BENCH_SLEEVE_START = tuple(a + b for a, b in zip(CABLE_SHEATH[0], BENCH_PEDAL_SHIFT))
BENCH_THROTTLE_CABLE = [
    BENCH_SLEEVE_START, (-250, -231, 110),
    *cable_coil((-222, -209, 105), 37, pi, -1.38, 15, 28),
    (-167, -189, 135), (-149, -186, 104), (-137, -176, 69), *CABLE_SHEATH[-2:],
]

SOURCE = """
def oval(a,b) = [(a*cos(i*pi/36),b*sin(i*pi/36)) for i in range(72)]
def muffler(a,b,h) = loft([(-h,oval(a*.70,b*.74)),(-h+13,oval(a,b)),(h-13,oval(a,b)),
  (h,oval(a*.70,b*.74))])
def casework(a,b,h) = muffler(a,b,h) | cut(muffler(a-2.2,b-2,h-2.5))
def oval_seam(a,b) = loft([(-2,oval(a+1,b+1)),(2,oval(a+1,b+1))])
  | cut(loft([(-4,oval(a-1,b-1)),(4,oval(a-1,b-1))]))
front_box = metal((casework(61,35,176) | cut(box(102,102,229,at=(-37,34,3)))
  | cut(cyl(20,362,z0=-181,segs=48))) | rot(0,90,0))
rear_box = metal((casework(70,43,200) | cut(box(113,126,251,at=(-33,47,6)))
  | cut(cyl(19,406,z0=-203,segs=48))) | rot(0,90,0))
front_seal = metal(oval_seam(58,34) | rot(0,90,0))
rear_seal = metal(oval_seam(68,41) | rot(0,90,0))
perforated_tube = iron((pipe(17,14.5,352,z0=-176,segs=56)
  | cut(box(25,26,216,at=(4,-10,2)))) | rot(0,90,0))
rear_core = iron((pipe(17,14.5,400,z0=-200,segs=56)
  | cut(box(26,24,244,at=(4,-10,3)))) | rot(0,90,0))
box_baffle = iron((loft([(-3,oval(56,33)),(3,oval(56,33))])
  | cut(cyl(18.5,10,z0=-5,segs=48))) | rot(0,90,0))
box_bolt = brass(cyl(5.1,7,z0=-4,segs=6))
flange_web = iron(box(112,9,12) | bevel(all,3))
head_flange = iron(extrude2d([(-28,-16),(-18,-22),(18,-22),(28,-16),(28,15),(17,22),
  (-17,22),(-28,15)],-4.5,4.5,holes=[oval(16,13)]) | rot(90,0,0))
middle_flange = iron(extrude2d([(-37,-17),(-24,-23),(24,-23),(37,-17),(37,17),(23,23),
  (-23,23),(-37,17)],-4.5,4.5,holes=[oval(19,13)]) | rot(90,0,0))
downpipe_flange = iron(extrude2d([(-33,-15),(0,-29),(33,-15),(29,22),(-29,22)],-3,3,
  holes=[oval(21,21)]))
_gasket = pipe(23,19.5,2.7,z0=-1.4,segs=56)
downpipe_gasket = brass(_gasket)
pipe_clamp = metal(pipe(25,21.5,10,z0=-5,segs=52) | rot(0,90,0))
hanger = rubber(box(39,9,31))
pedal_arm = metal(tube([(-16,0,40),(-9,0,22),(0,0,0),(-10,0,-33),(-28,0,-67),
  (-44,0,-111),(-45,0,-148)],r=6))
pedal_pad = rubber(loft([(-6,[(-22,-14),(20,-14),(23,-10),(23,10),(19,14),(-20,14),(-22,10),(-22,-10)]),
  (6,[(-21,-13),(19,-13),(22,-9),(22,9),(19,13),(-20,13),(-21,9),(-21,-9)])])
  | rot(0,-69,0))
pad_groove = black(box(3.5,22,1.7) | rot(0,-69,0))
pedal_pivot = metal(cyl(6.5,41,z0=-20.5,segs=40) | rot(90,0,0))
pedal_bracket = iron(extrude2d([(-25,-13),(10,-13),(12,0),(8,11),
  (-9,15),(-22,12)],-16,16,holes=[oval(6.6,6.6)]) | rot(90,0,0))
pedal_head = metal(sphere(5.6,segs=24))
throttle_lever = brass(tube([(0,0,0),(0,-11,14),(-6,-11,25),(-22,-11,32),(-29,-11,31)],r=3.5))
link_clip = metal(pipe(5.5,2.5,4.6,z0=-2.3,segs=32) | rot(90,0,0))
_flow = copper(sphere(6.3,segs=20))
"""
SOURCE += "\n".join(f"exhaust_pulse_{i} = _flow" for i in range(7)) + "\n"


def tube(name, shell, path, outer, bore=0, window=None):
    shape = f"tube({path},r={outer})"
    if bore:
        start, end = path[0], path[-1]
        before = tuple(a + (a - b) * 0.20 for a, b in zip(start, path[1]))
        after = tuple(a + (a - b) * 0.20 for a, b in zip(end, path[-2]))
        shape += f" | cut(tube({[before, *path, after]},r={bore}))"
    if window:
        shape += f" | cut(box({window[0]},{window[1]},{window[2]},at={window[3]}))"
    return f"{name} = {shell}({shape})\n"


SOURCE += (
    tube(
        "front_branch",
        "iron",
        [
            NEAR_PORT,
            (165, -108, 33),
            (158, -133, 26),
            (139, -152, 7),
            (117, -166, -17),
            (99, -171, -37),
            FRONT_UNION,
        ],
        19,
        15,
    )
    + tube(
        "rear_branch",
        "iron",
        [FAR_PORT, (-165, -111, 32), (-159, -145, 6), (-135, -177, -21),
         (-94, -211, -27), (4, -211, -29), (55, -193, -37), FRONT_UNION],
        19,
        15,
    )
    + tube(
        "middle_branch",
        "iron",
        [
            CENTRE_PORT,
            (0, -102, 32),
            (1, -125, 19),
            (-6, -147, 0),
            (-37, -164, -24),
            (-63, -171, -42),
            REAR_UNION,
        ],
        21.5,
        16.5,
    )
    + tube("front_downleg", "metal", FRONT_DROP, 20, 17, (62, 37, 100, (60, -206, -184)))
    + tube("rear_downleg", "metal", REAR_DROP, 20, 17)
    + tube("downpipe_collector", "metal", COLLECTOR, 23, 20)
    + tube("front_connection", "metal", FRONT_TUBE, 23, 20)
    + tube("intermediate", "metal", INTERMEDIATE, 23, 20)
    + tube("tailpipe", "metal", TAIL_PIPE, 21, 18)
    + tube("front_outlet_section", "metal", INTERMEDIATE[:3], 23, 20)
    + tube("rear_union_section", "metal", INTERMEDIATE[-4:], 23, 20)
    + tube("tailpipe_section", "metal", TAIL_PIPE[:3], 21, 18)
    + tube("cable_sheath", "rubber", CABLE_SHEATH, 3.6)
    + tube("bench_cable_sheath", "rubber", BENCH_CABLE, 3.6)
    + tube("bench_cable_tip", "metal", [BENCH_CABLE[-1], BENCH_CABLE_TIP], 1.4)
    + tube("bench_throttle_sheath", "rubber", BENCH_THROTTLE_CABLE, 3.6)
    + tube("pedal_wire", "metal", [PEDAL_NIPPLE, CABLE_SHEATH[0]], 1.4)
    + tube("throttle_wire", "metal", [CABLE_SHEATH[-1], THROTTLE_END], 1.4)
)

BRANCH_MOUTHS = [
    *(m("flange_web", at=(x, -81, 22)) for x in (-85, 85)),
    m("head_flange", at=NEAR_PORT),
    m("middle_flange", at=CENTRE_PORT),
    m("head_flange", at=FAR_PORT),
    *(m("box_bolt", at=(x, -87, 47), rot=(90, 0, 0)) for x in (-192, -139, -31, 31, 139, 192)),
]
PIPE_FLANGES = [m("downpipe_flange", at=p) for p in (FRONT_UNION, REAR_UNION)]
SEALS = [m("downpipe_gasket", at=p) for p in (FRONT_UNION, REAR_UNION)]
FRONT_BOX = (-731, -221, -458)
REAR_BOX = (-1990, -353, -461)
PULSES = [
    [*FRONT_DROP[2:], *COLLECTOR[1:], *FRONT_TUBE[1:]],
    [FRONT_ENTRY, FRONT_END],
    [REAR_ENTRY, REAR_END],
]
FLOW_LENGTHS = [sum(dist(a, b) for a, b in itertools.pairwise(path)) for path in PULSES]


def flow_point(path, fraction):
    points = PULSES[path]
    distance = FLOW_LENGTHS[path] * fraction
    for start, end in itertools.pairwise(points):
        length = dist(start, end)
        if distance <= length:
            return tuple(a + (b - a) * distance / length for a, b in zip(start, end))
        distance -= length
    return points[-1]


ITEMS = {
    BRANCHES: [m("front_branch"), m("middle_branch"), m("rear_branch"), *BRANCH_MOUTHS],
    DOWNPIPE: [m("front_downleg"), m("rear_downleg"), m("downpipe_collector"), *PIPE_FLANGES],
    "_Front silencer body": [
        m("front_box", at=FRONT_BOX),
        m("perforated_tube", at=FRONT_BOX),
        *(m("front_seal", at=(x, -221, -458)) for x in (-893, -569)),
        *(m("box_baffle", at=(x, -221, -458)) for x in (-847, -615)),
        m("pipe_clamp", at=(-490, -221, -458)),
    ],
    FRONT: [r("_Front silencer body"), m("front_connection"), m("intermediate")],
    "_Rear silencer body": [
        m("rear_box", at=REAR_BOX),
        m("rear_core", at=REAR_BOX),
        *(m("rear_seal", at=(x, -353, -461)) for x in (-2176, -1804)),
        *(m("box_baffle", at=(x, -353, -461)) for x in (-2121, -1859)),
        m("pipe_clamp", at=REAR_ENTRY),
        m("hanger", at=(-1786, -353, -428)),
        m("pipe_clamp", at=(-2250, -353, -461)),
        m("hanger", at=(-2250, -353, -428)),
    ],
    REAR: [r("_Rear silencer body"), m("tailpipe")],
    "_Front silencer connections": [
        r("_Front silencer body"), m("front_connection"), m("front_outlet_section"),
    ],
    "_Rear silencer connections": [r("_Rear silencer body"), m("tailpipe_section")],
    "_Silencer coupling": [m("rear_union_section"), r("_Rear silencer connections")],
    "_Exhaust at the front silencer": [r(OPEN), r("_Front silencer connections")],
    "_Accelerator arm": [
        m("pedal_arm"),
        m("pedal_pad", at=(-45, 0, -145)),
        *(m("pad_groove", at=(-51 + 1.1 * i, 0, -145 + 4 * i)) for i in range(-3, 4)),
    ],
    PEDAL: [
        r("_Accelerator arm", at=PEDAL_PIVOT),
        m("pedal_pivot", at=PEDAL_PIVOT),
        m("pedal_bracket", at=PEDAL_PIVOT),
    ],
    CABLE: [
        m("cable_sheath"),
        m("pedal_wire"),
        m("throttle_wire"),
        m("pedal_head", at=PEDAL_NIPPLE),
        m("link_clip", at=THROTTLE_END),
    ],
    "_Coiled accelerator cable": [
        m("bench_cable_sheath"), m("pedal_wire"), m("bench_cable_tip"),
        m("pedal_head", at=PEDAL_NIPPLE), m("link_clip", at=BENCH_CABLE_TIP),
    ],
    "_Accelerator pedal with coiled cable": [r("_Coiled accelerator cable"), r(PEDAL)],
    "_Throttle with loose nipple": [
        r("07:_Fed pair"),
        m("pedal_wire", at=BENCH_PEDAL_SHIFT),
        m("pedal_head", at=tuple(a + b for a, b in zip(PEDAL_NIPPLE, BENCH_PEDAL_SHIFT))),
        m("bench_throttle_sheath"),
        m("throttle_wire"),
        m("link_clip", at=THROTTLE_END),
        m("throttle_lever", at=THROTTLE_PIVOT),
    ],
    "_Pedal and inner cable": [r(PEDAL), m("pedal_wire"), m("pedal_head", at=PEDAL_NIPPLE)],
    "_Throttle bench": [
        r("07:_Fed pair"),
        r("_Pedal and inner cable", at=BENCH_PEDAL_SHIFT),
        m("bench_throttle_sheath"),
        m("throttle_wire"),
        m("link_clip", at=THROTTLE_END),
        m("throttle_lever", at=THROTTLE_PIVOT),
    ],
    OPEN: [r(BRANCHES), r(DOWNPIPE), *SEALS],
    SILENCERS: [r(FRONT), r(REAR)],
    EXHAUST: [r(OPEN), r(SILENCERS)],
    PEDAL_ASSEMBLY: [r(CABLE), r(PEDAL)],
    CABLED: [r(CARBURETTORS), r(CABLE), m("throttle_lever", at=THROTTLE_PIVOT)],
    THROTTLE: [r(CARBURETTORS), r(PEDAL_ASSEMBLY), m("throttle_lever", at=THROTTLE_PIVOT)],
    AWAITING_IGNITION: [r(DRIVETRAIN), r(THROTTLE)],
    WITH_EXHAUST: [r(DRIVETRAIN), r(EXHAUST)],
    NO_INTAKE: [r(WITH_EXHAUST), r(IGNITION)],
    BARE_PLUGS: [r(AWAITING_IGNITION), r(EXHAUST)],
    NO_EXHAUST: [r(AWAITING_IGNITION), r(IGNITION)],
    POWERTRAIN: [
        r(NO_EXHAUST),
        r("_Running exhaust"),
    ],
    "_Running exhaust": [
        r(OPEN), r(SILENCERS),
        *(m(f"exhaust_pulse_{i}", at=flow_point(i % 3, 0)) for i in range(7)),
    ],
}
DISPLAY = {
    IGNITION: "08:_Loose ignition",
    CABLE: "_Coiled accelerator cable",
    PEDAL_ASSEMBLY: "_Accelerator pedal with coiled cable",
    CARBURETTORS: "07:_Fed pair",
    CABLED: "_Throttle with loose nipple",
    THROTTLE: "_Throttle bench",
}
SCALE = {
    BRANCHES: 0.195,
    DOWNPIPE: 0.195,
    OPEN: 0.195,
    FRONT: 0.195,
    REAR: 0.195,
    SILENCERS: 0.195,
    EXHAUST: 0.195,
    PEDAL: 0.68,
    CABLE: 0.68,
    PEDAL_ASSEMBLY: 0.68,
    THROTTLE: 0.31,
    CABLED: 0.31,
    IGNITION: 0.55,
}
# Keep every fitting order on the manifold side.
VIEWS = dict.fromkeys(
    (DRIVETRAIN, AWAITING_IGNITION, WITH_EXHAUST, NO_INTAKE, BARE_PLUGS, NO_EXHAUST, POWERTRAIN),
    (2.5, 8, 6),
)
FINE_MARKS = (NO_EXHAUST, NO_INTAKE)
HIGHLIGHTS = {
    OPEN: [DOWNPIPE],
    "_Accelerator pedal with coiled cable": [PEDAL],
    "_Throttle bench": ["throttle_lever"],
    "_Throttle with loose nipple": ["pedal_wire", "pedal_head", "bench_throttle_sheath", "throttle_wire", "link_clip"],
    NO_EXHAUST: [IGNITION],
    NO_INTAKE: [IGNITION],
}
REWARDS = {THROTTLE: 3.4, POWERTRAIN: 4.0}


def fit_pose(name, pose):
    # In chassis space +X is forward and +Y is the passenger side. Carry
    # the fuel line, pedal, two silencers and pulses with their parent.
    if name in (THROTTLE, EXHAUST, "_Running exhaust"):
        return stretch((1, -1, 1)) @ pose
    return pose


def distributor_phase(t):
    # Four crank turns, two distributor turns. No. 1 starts part-way
    # through its exhaust stroke in the chapter-one crank pose.
    return (2 * t + 306.87 / 720) % 1


def pose_part(reward, name, t, pose):
    if reward == POWERTRAIN and t is not None:
        return ch08.pose_part(reward, name, distributor_phase(t), ch15.pose_part(reward, name, t, pose))
    return pose


def inner_wire(guide, end, rotation):
    # Keep the sleeve end fixed as the moving nipple draws out the wire.
    return end_motion(guide, end, guide, (rotation @ [*end, 1])[:3])


def motion(reward, name, t):
    travel = (1 - cos(2 * tau * t)) / 2
    if name in ("_Accelerator arm", "pedal_head", "pedal_wire"):
        pedal = turn("Y", -16 * travel, pivot=PEDAL_PIVOT)
        return inner_wire(CABLE_SHEATH[0], PEDAL_NIPPLE, pedal) if name == "pedal_wire" else pedal
    if name in ("throttle_lever", "link_clip", "throttle_wire"):
        lever = turn("X", 44 * travel, pivot=THROTTLE_PIVOT)
        return inner_wire(CABLE_SHEATH[-1], THROTTLE_END, lever) if name == "throttle_wire" else lever
    if name.startswith("exhaust_pulse_"):
        index = int(name.rsplit("_", 1)[1])
        path = index % 3
        fraction = (2 * t + index / 7) % 1
        start = flow_point(path, 0)
        end = flow_point(path, fraction)
        fade = min(1, fraction * 14, (1 - fraction) * 14)
        return slide(tuple(b - a for a, b in zip(start, end))) @ stretch((fade,) * 3, pivot=start)
    if name in ("throttle_plate", "throttle_spindle", "throttle_arm", "throttle_screw", ch07.METER):
        return ch07.motion(reward, name, 2 * t)
    ignition = ch08.motion(reward, name, distributor_phase(t))
    if ignition is not None:
        return ignition
    spin = ch15.direct_drive(name, t)
    if spin is not None:
        return spin
    if name.startswith(("_Near rear ", "_Far rear ")) and name.endswith(("road wheel", "spinner")):
        return turn("Y", 360 * t, ch15.AXLE_CENTER)
    if name == "drum_marker":
        return turn("Z", 360 * t)
    if name == "drum":
        return turn("Z", -360 * t)
    # The axle and wheels stay at their road height while the driveline turns.
    if name in (
        *ch15.PROP_MOTION,
        "_Front flange bolts",
        "_Rear flange bolts",
        ch14.PINION,
        ch14.DIFF,
        ch14.INNER,
        ch14.ROLLERS,
        "_Near wheel shaft",
        "_Far wheel shaft",
    ):
        return ch15.motion(reward, name, t, travel=0)
    return None
