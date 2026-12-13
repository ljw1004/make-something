"""The cylinder head, concentric valve springs and rocker linkage."""
from layout import DetailInk, mesh, ref

HEAD = "models/head"
GEAR = "models/head-valvetrain"
INLET = (-123, -69, 69, 123)
EXHAUST = (-165, -27, 27, 165)
VALVES = (*INLET, *EXHAUST)
FRONT_EXHAUST = 165
CLOSED_ROCKER_Z = 117.2
OPEN_DROP = 8
CAM_LIFT = 6.6


def head(casting):
    return [
        mesh(HEAD, casting),
        *(mesh(HEAD, "inlet_seat", at=(x, 0, 0)) for x in INLET),
        *(mesh(HEAD, "exhaust_seat", at=(x, 0, 0)) for x in EXHAUST),
        *(mesh(HEAD, "guide", at=(x, 0, 0)) for x in VALVES),
    ]


def valves(kind, positions, open_position=None):
    return [
        mesh(GEAR, kind, at=(x, 0, -OPEN_DROP if x == open_position else 0))
        for x in positions
    ]


def sprung_valve(x, opened=False):
    suffix = "_compressed" if opened else ""
    at = (x, 0, -OPEN_DROP if opened else 0)
    return [
        mesh(GEAR, "inner_spring" + suffix, at=(x, 0, 0)),
        mesh(GEAR, "outer_spring" + suffix, at=(x, 0, 0)),
        mesh(GEAR, "retainer", at=at),
        mesh(GEAR, "cotter", at=at),
        mesh(GEAR, "cotter", at=at, rot=(0, 0, 180)),
    ]


def rocker(x, opened=False):
    pose = dict(at=(x, -34, CLOSED_ROCKER_Z), rot=(-13 if opened else 0, 0, 0))
    return [mesh(GEAR, "rocker", **pose), mesh(GEAR, "adjuster", **pose)]


def rod(x, opened=False):
    at = (x, -62, CAM_LIFT if opened else 0)
    return [mesh(GEAR, "tappet", at=at), mesh(GEAR, "pushrod", at=at)]


ITEMS = {
    "Narrow valve spring": [mesh(GEAR, "inner_spring")],
    "Wide valve spring": [mesh(GEAR, "outer_spring")],
    "Inlet valve": [mesh(GEAR, "inlet_valve")],
    "Exhaust valve": [mesh(GEAR, "exhaust_valve")],
    "Bare cylinder head": head("section_casting"),
    "Rocker arm": [mesh(GEAR, "rocker"), mesh(GEAR, "adjuster")],
    "Rocker shaft on stands": [
        mesh(GEAR, "rocker_shaft"),
        *(mesh(GEAR, "stand", at=(x, 0, 0)) for x in (-190, -96, 96, 190)),
    ],
    "Paired valve springs": [ref("Narrow valve spring"), ref("Wide valve spring")],
    "Head with empty inlet seats": [ref("Bare cylinder head"), *valves("exhaust_valve", EXHAUST, FRONT_EXHAUST)],
    "Head with empty exhaust seats": [ref("Bare cylinder head"), *valves("inlet_valve", INLET)],
    "All eight valves in place": [
        ref("Head with empty exhaust seats"),
        *valves("exhaust_valve", EXHAUST, FRONT_EXHAUST),
    ],
    "Springs on all the valves": [
        ref("All eight valves in place"),
        *(part for x in VALVES for part in sprung_valve(x, x == FRONT_EXHAUST)),
    ],
    "Rockers on their shaft": [
        ref("Rocker shaft on stands"),
        *(part for x in VALVES for part in rocker(x, x == FRONT_EXHAUST)),
    ],
    "Rockers above the valves": [
        ref("Springs on all the valves"),
        ref("Rockers on their shaft"),
    ],
    "Pushrod in its follower": [mesh(GEAR, "pushrod"), mesh(GEAR, "tappet")],
    "Pushrod-operated valves": [
        ref("Rockers above the valves"),
        *(mesh(HEAD, "tappet_guide", at=(x, -62, 0)) for x in VALVES),
        *(part for x in VALVES for part in rod(x, x == FRONT_EXHAUST)),
    ],
}

VIEWS = {}

DETAILS = {
    "Rockers above the valves": DetailInk(GEAR, ("rocker_shaft", "stand", "rocker", "adjuster")),
    "Springs on all the valves": DetailInk(GEAR, ("inner_spring", "outer_spring", "inner_spring_compressed",
                                                 "outer_spring_compressed", "retainer", "cotter")),
    "Rockers on their shaft": DetailInk(GEAR, ("rocker", "adjuster")),
    "Head with empty exhaust seats": DetailInk(GEAR, ("inlet_valve",)),
    "Head with empty inlet seats": DetailInk(GEAR, ("exhaust_valve",)),
    "All eight valves in place": (
        DetailInk(GEAR, ("exhaust_valve",)),
        DetailInk(GEAR, ("inlet_valve",), output="head-with-fresh-inlet-valves.png"),
    ),
}
