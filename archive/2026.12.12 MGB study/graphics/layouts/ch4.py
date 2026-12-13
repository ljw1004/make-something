from bench_scale import OIL_PUMP_BENCH
from layout import DetailInk, mesh, ref


def pump(part, **pose):
    return mesh("models/oil-pump", part, **pose)


def pickup(part, **pose):
    return mesh("models/oil-pickup", part, **pose)


def valve(part, **pose):
    return mesh("models/oil-relief", part, **pose)


def sump(part, **pose):
    return mesh("models/oil-sump", part, **pose)


def circuit(part, **pose):
    return mesh("models/oil-circuit", part, **pose)


PUMP_ORIGIN = (-155, -5, -274)
PAN_RAIL = (0, 0, -267)
# Keep the relief bore in the exposed rear web, with its back touching the block section.
RELIEF_SEAT = (-204, -25, -113)

PICKUP = [pickup("pickup_pipe_section"), pickup("pickup_bell"), pickup("pickup_screen")]
FILTER_AND_COOLER = [
    circuit("filter_canister"), circuit("filter_head"),
    circuit("cooler_left"), circuit("cooler_right"),
    circuit("cooler_to_filter"),
    *[circuit("cooler_plate", at=(0, 0, 4 * row)) for row in range(12)],
    *[circuit("cooler_flat_tube", at=(0, 0, 8 * row)) for row in range(6)],
]

PAN_SECTION = [
    sump("sump_section", at=PAN_RAIL),
    sump("drain_plug", at=PAN_RAIL),
    sump("oil_pool", at=PAN_RAIL),
]

PLUMBING = [ref("Oil filter and cooler"), circuit("rear_union"), circuit("block_to_cooler")]

ITEMS = {
    "Inner oil pump wheel": [pump("inner_rotor")],
    "Outer oil pump ring": [pump("outer_rotor")],
    "Oil pump housing": [pump("pump_body"), pump("pump_stud")],
    "Oil pickup and screen": PICKUP,
    "Oil valve spring and cap": [valve("valve_spring", at=(0, 0, -1)), valve("valve_cap")],
    "Plunger in valve body": [valve("valve_plunger", at=(0, 0, 7)), valve("relief_section")],
    "Oil pan": PAN_SECTION,
    "Oil filter and cooler": FILTER_AND_COOLER,
    "Nested pump wheels": [ref("Inner oil pump wheel"), ref("Outer oil pump ring")],
    "Rotary oil pump": [
        ref("Nested pump wheels"),
        ref("Oil pump housing"),
    ],
    "Oil pump with pickup": [
        ref("Rotary oil pump"), ref("Oil pickup and screen"),
    ],
    "Oil pressure relief valve": [
        ref("Plunger in valve body"),
        valve("compressed_spring", at=(0, 0, 6)),
        valve("valve_cap"),
    ],
    "Engine awaiting its relief valve": [
        ref("Four-stroke engine"), ref("Oil pump with pickup", at=PUMP_ORIGIN),
    ],
    "Oil valve in engine block": [
        ref("Four-stroke engine"), ref("Oil pressure relief valve", at=RELIEF_SEAT),
    ],
    "Engine with exposed oil pickup": [
        ref("Oil valve in engine block"), ref("Oil pump with pickup", at=PUMP_ORIGIN),
    ],
    "Oil pan on engine": [ref("Engine with exposed oil pickup"), ref("Oil pan")],
    "Sump awaiting its oil lines": [ref("Engine awaiting its relief valve"), ref("Oil pan")],
    "Bare sump rail and valve seat": [ref("Engine awaiting its relief valve"), *PLUMBING],
    "Oil circuit awaiting its pan": [ref("Engine with exposed oil pickup"), *PLUMBING],
    "Oil circuit awaiting its valve": [ref("Sump awaiting its oil lines"), *PLUMBING],
    "Engine with circulating oil": [
        ref("Oil pan on engine"),
        *PLUMBING, circuit("pickup_oil"),
        circuit("pump_passage"), circuit("filter_return"),
        circuit("sectioned_gallery"), circuit("gallery_oil"),
        *[circuit("gallery_branch", at=(x, 0, 0)) for x in (-192, -96, 0, 96, 192)],
        *[circuit("bearing_oil", at=(x, 0, 0)) for x in (-192, -96, 0, 96, 192)],
    ],
}

# The pump pocket is open toward its own bench camera throughout the branch.
VIEWS = {name: (0.8, -1.1, 7) for name in OIL_PUMP_BENCH}

PAN_PIECES = ("sump_section", "drain_plug")
PAN_INK = DetailInk("models/oil-sump", PAN_PIECES)
FITTED_PUMP = DetailInk(("models/oil-pump", "models/oil-pickup"))
DETAILS = {
    "Rotary oil pump": DetailInk("models/oil-pump", ("inner_rotor", "outer_rotor")),
    "Oil pressure relief valve": DetailInk("models/oil-relief", ("compressed_spring", "valve_cap")),
    "Engine awaiting its relief valve": FITTED_PUMP,
    "Engine with exposed oil pickup": (FITTED_PUMP, DetailInk("models/oil-relief", output="engine-with-fresh-relief-valve.png")),
    "Sump awaiting its oil lines": PAN_INK,
    "Oil pan on engine": (PAN_INK, DetailInk("models/oil-relief", output="oil-pan-fresh-valve.png")),
    "Oil circuit awaiting its pan": DetailInk("models/oil-relief", output="open-oil-circuit-fresh-valve.png"),
    "Oil circuit awaiting its valve": DetailInk("models/oil-sump", PAN_PIECES, output="plumbed-engine-fresh-pan.png"),
    "Oil valve in engine block": DetailInk("models/oil-relief"),
}
