"""The 52-pitch duplex chain drive and the fitted engine."""
from math import atan2, cos, degrees, hypot, pi, radians, sin, sqrt

from layout import DetailInk, mesh, ref

TIMING = "models/timing"
JOINT = "models/timing-head-joint"
FRONT = 257
CAM = (-62, -151)
CRANK = (0, -251)
DELTA = (CAM[0] - CRANK[0], CAM[1] - CRANK[1])
CENTRE_ANGLE = atan2(DELTA[1], DELTA[0])
CAM_TEETH = 40
CRANK_TEETH = 20
CAM_WRAP = 22
CRANK_WRAP = 8
SPAN = 11


def pitch_radius(teeth):
    return 1 / (2 * sin(pi / teeth))


# Each sprocket carries an integer number of roller steps, leaving 11 on
# each tangent. Solve the pitch from the chosen centre distance and arcs.
cam_unit, crank_unit = pitch_radius(CAM_TEETH), pitch_radius(CRANK_TEETH)
cam_half_wrap = pi * CAM_WRAP / CAM_TEETH
crank_half_wrap = pi * CRANK_WRAP / CRANK_TEETH
across = cam_unit * sin(cam_half_wrap) - crank_unit * sin(crank_half_wrap)
along = cam_unit * cos(cam_half_wrap) + crank_unit * cos(crank_half_wrap)
PITCH = hypot(*DELTA) / (sqrt(SPAN**2 - across**2) - along)


def wrap(centre, direction, teeth, steps):
    radius = PITCH * pitch_radius(teeth)
    angles = [direction + (i - steps / 2) * 2 * pi / teeth for i in range(steps + 1)]
    return [(centre[0] + radius * cos(a), centre[1] + radius * sin(a)) for a in angles]


def span(start, end, bow):
    dy, dz = end[0] - start[0], end[1] - start[1]
    length = hypot(dy, dz)
    fractions = [i / SPAN for i in range(1, SPAN)]
    return [
        (start[0] + dy * f - bow * sin(pi * f) * dz / length,
         start[1] + dz * f + bow * sin(pi * f) * dy / length)
        for f in fractions
    ]


def chain(bow=0, advance=0):
    large = wrap(CAM, CENTRE_ANGLE, CAM_TEETH, CAM_WRAP)
    small = wrap(CRANK, CENTRE_ANGLE + pi, CRANK_TEETH, CRANK_WRAP)
    pins = [
        *large,
        *span(large[-1], small[0], 0),
        *small,
        *span(small[-1], large[0], bow),
    ]
    if advance:
        # Slide rollers around the pitch circles and along the two straight runs.
        start, fraction = divmod(advance, 1)
        def shifted(i):
            j = (i + int(start)) % len(pins)
            y, z = pins[j]
            if j < CAM_WRAP or CAM_WRAP + SPAN <= j < CAM_WRAP + SPAN + CRANK_WRAP:
                centre, teeth = (CAM, CAM_TEETH) if j < CAM_WRAP else (CRANK, CRANK_TEETH)
                a = atan2(z - centre[1], y - centre[0]) + fraction * 2 * pi / teeth
                r = PITCH * pitch_radius(teeth)
                return centre[0] + r * cos(a), centre[1] + r * sin(a)
            ny, nz = pins[(j + 1) % len(pins)]
            return y + (ny - y) * fraction, z + (nz - z) * fraction
        pins = [shifted(i) for i in range(len(pins))]
    parts = []
    for i, (y, z) in enumerate(pins):
        next_y, next_z = pins[(i + 1) % len(pins)]
        angle = degrees(atan2(next_z - z, next_y - y))
        kind = "link_inner" if i % 2 else "link_outer"
        parts.extend([
            mesh(TIMING, "roller_pin", at=(FRONT, y, z)),
            mesh(TIMING, kind, at=(FRONT, (y + next_y) / 2, (z + next_z) / 2),
                 rot=(angle, 0, 0)),
        ])
    return parts


def sprocket(name, centre):
    at = (FRONT, *centre)
    return [
        mesh(TIMING, f"{name}_sprocket", at=at),
        mesh(TIMING, f"{name}_mark", at=at),
    ]


PLUG_ANGLE = (-69, 0, 0)

ITEMS = {
    "Large cam sprocket": sprocket("cam", CAM),
    "Camshaft": [mesh(TIMING, "camshaft")],
    "Small crank sprocket": sprocket("crank", CRANK),
    "Timing chain": chain(bow=-9),
    "Chain tensioner": [mesh(TIMING, piece, at=(FRONT, 5.8, -186.45), rot=(104.59, 0, 0))
                       for piece in ("bracket", "plunger", "shoe")],
    "Spark plug": [mesh(JOINT, f"plug_{piece}", rot=PLUG_ANGLE)
                   for piece in ("shell", "ceramic", "electrode", "connector", "washer")],
    "Head gasket": [
        mesh(JOINT, "gasket"),
        *(mesh(JOINT, "fire_ring", at=(x, 0, 0)) for x in (-144, -48, 48, 144)),
    ],
    "Camshaft with sprocket": [
        ref("Camshaft"),
        ref("Large cam sprocket"),
        mesh(TIMING, "cam_locknut", at=(FRONT, *CAM)),
    ],
    "Camshaft in the block": [
        ref("Moving pistons and crank"),
        ref("Camshaft with sprocket"),
        *(mesh(TIMING, "cam_support", at=(x, *CAM)) for x in (-197, 0, 197)),
    ],
    "Block with crank sprocket": [ref("Moving pistons and crank"), ref("Small crank sprocket")],
    "Bare timing sprockets": [
        ref("Camshaft in the block"),
        ref("Small crank sprocket"),
    ],
    "Slack timing chain": [
        ref("Bare timing sprockets"),
        ref("Timing chain"),
    ],
    "Tensioned timing chain": [
        ref("Bare timing sprockets"), *chain(), ref("Chain tensioner"),
    ],
    "Spark plugs in the head": [
        ref("Pushrod-operated valves"),
        *(ref("Spark plug", at=(x, 21, 14)) for x in (-144, -48, 48, 144)),
    ],
    "Cylinder head awaiting plugs": [ref("Pushrod-operated valves"), ref("Head gasket")],
    "Cylinder head and gasket": [
        ref("Spark plugs in the head"),
        ref("Head gasket"),
    ],
    "Four-stroke engine": [
        ref("Tensioned timing chain"),
        ref("Cylinder head and gasket"),
    ],
}

# The loose head and gasket are already facing the block in its installed view.
VIEWS = {}
SECTIONS = {("models/head", "section_casting"): "plug_section_casting"}

# Exploded positions are for these bench illustrations only. The moving
# engine and every later assembly use the seated wheels in ITEMS.
STANDOFF = (90, 0, 0)
LARGE = ref("Large cam sprocket", at=STANDOFF)
SMALL = ref("Small crank sprocket", at=STANDOFF)
STAGED_CAM = [ref("Camshaft"), LARGE]
STAGED_BLOCK = [
    ref("Moving pistons and crank"), *STAGED_CAM,
    *(mesh(TIMING, "cam_support", at=(x, *CAM)) for x in (-197, 0, 197)),
]
BENCH_POSES = {
    "Camshaft with sprocket": STAGED_CAM,
    "Block with crank sprocket": [ref("Moving pistons and crank"), SMALL],
    "Camshaft in the block": STAGED_BLOCK,
    "Bare timing sprockets": [*STAGED_BLOCK, SMALL],
}
BENCH_SECTIONS = dict.fromkeys(
    ("Pushrod-operated valves", "Spark plugs in the head"),
    {("models/head", "section_casting"): "deck_section_casting"},
)

CAM_PARTS = ("camshaft", "cam_sprocket", "cam_mark", "cam_locknut")
CRANK_WHEEL = ("crank_sprocket", "crank_mark")
PLUG_PARTS = tuple(p.name for p in ITEMS["Spark plug"])
GASKET_PARTS = ("gasket", "fire_ring")
DETAILS = {
    "Camshaft in the block": DetailInk(TIMING, CAM_PARTS),
    "Block with crank sprocket": DetailInk(TIMING, CRANK_WHEEL),
    "Bare timing sprockets": (DetailInk(TIMING, CRANK_WHEEL),
                             DetailInk(TIMING, CAM_PARTS, output="block-with-fresh-camshaft.png")),
    "Cylinder head awaiting plugs": DetailInk(JOINT, GASKET_PARTS),
    "Cylinder head and gasket": (DetailInk(JOINT, GASKET_PARTS),
                                 DetailInk(JOINT, PLUG_PARTS, output="gasketed-head-with-fresh-plugs.png")),
    "Slack timing chain": DetailInk(TIMING, ("link_inner", "link_outer", "roller_pin")),
    "Spark plugs in the head": DetailInk(JOINT, PLUG_PARTS),
}
