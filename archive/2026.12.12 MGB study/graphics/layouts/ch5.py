from layout import DetailInk, mesh, ref


def radiator(part, **pose):
    return mesh("models/cooling-radiator", part, **pose)


def drive(part, **pose):
    return mesh("models/cooling-drive", part, **pose)


def valve(part, **pose):
    return mesh("models/cooling-valve", part, **pose)


def hose(part, **pose):
    return mesh("models/cooling-hoses", part, **pose)


def trace(part, **pose):
    return mesh("models/cooling-tracers", part, **pose)


TUBE_ROWS = range(-170, 171, 20)
FIN_ROWS = range(-160, 161, 20)
SECTION_ROWS = (-150, -130, -110)
RADIATOR_MOUNTS = [
    radiator("radiator_side", at=(0, -189, 0)),
    radiator("radiator_side", at=(0, 189, 0)),
]
UPPER_TANK = [radiator("upper_tank_section"), radiator("filler_neck"), radiator("filler_cap"), radiator("upper_neck")]
LOWER_TANK = [radiator("lower_tank_section"), radiator("lower_neck")]
RADIATOR_CORE = [
    *(radiator("tube_section" if y in SECTION_ROWS else "radiator_tube", at=(0, y, 0)) for y in TUBE_ROWS),
    *(radiator("radiator_fin", at=(0, y, 0)) for y in FIN_ROWS if y not in (-160, -140, -120, -100)),
    *RADIATOR_MOUNTS,
]

HEAD_OUTLET = (175, 24, 88)
FAN = [drive("fan"), drive("fan_hub"), drive("fan_pulley"), drive("fan_spacer")]
DRIVE = [*FAN, drive("crank_pulley"), drive("drive_belt")]

# Original source explodes the wheel by (82,49,38) in its model coordinates.
# With the pump pointing along -X, the inverse fitted shift becomes (38,-49,-82).
PUMP_SOURCE = "water-pump-study"
PUMP_ROTATION = (0, -90, 0)
PUMP_HOUSING = mesh(PUMP_SOURCE, "pump_housing", at=(257, 20, -48), rot=PUMP_ROTATION)
PUMP_IMPELLER = mesh(PUMP_SOURCE, "impeller", at=(295, -29, -130), rot=PUMP_ROTATION)

THERMOSTAT = [
    valve("seat", at=HEAD_OUTLET),
    valve("disc", at=(175, 24, 96)),
    valve("spring", at=(175, 24, 88)),
    valve("nut", at=(175, 24, 96)),
    valve("outlet_cover_section", at=HEAD_OUTLET),
    valve("outlet_bead", at=HEAD_OUTLET),
]
THERMOSTAT_FLOW = [
    trace("hot", at=(163.8, 18.0, 95)),
    trace("hot", at=(168, 18, 105)),
    trace("hot", at=(176, 15.5, 116)),
    trace("hot", at=(187, 14, 120)),
    trace("hot", at=(200, 16, 120)),
]
HOSE_CLAMPS = [
    hose("top_clamp", at=(230, 24, 120)),
    hose("top_clamp", at=(429, -108, 120)),
    hose("bottom_clamp", at=(428.5, -108, -279)),
    hose("bottom_clamp", at=(245.5, -43.5, -42), rot=(0, -8, 77)),
]
FITTED_HOSES = [hose("upper_hose_section"), hose("lower_hose_section")]

# The viewer can follow a few rows through the tank and down the opened tubes.
RADIATOR_FLOW = [
    *[trace("hot", at=(x, y, 121)) for x, y in (
        (399, -101), (409, -103), (419, -107), (455, -108),
        (469, -111), (476, -122), (477, -133), (477, -147),
    )],
    *[trace("cold", at=(x, y, z)) for x, y, z in (
        (479, -150, -277), (479, -130, -277), (479, -110, -277),
        (463, -109, -279), (453, -108, -279), (426, -107, -279),
        (415, -107, -280), (404, -108, -280),
    )],
    *[
        trace(color, at=(472.8, y, z + stagger))
        for y, stagger in ((-150, 0), (-130, 8), (-110, -5))
        for color, z in (
            ("hot", 98), ("hot", 73), ("hot", 45), ("warm", 16), ("warm", -11),
            ("tepid", -38), ("tepid", -65), ("cool", -92), ("cool", -119),
            ("cool", -146), ("cold", -173), ("cold", -200), ("cold", -227),
            ("cold", -254),
        )
    ],
]

ITEMS = {
    "Finned radiator core": RADIATOR_CORE,
    "Radiator tank": UPPER_TANK,
    "Water pump impeller": [PUMP_IMPELLER],
    "Water pump housing": [PUMP_HOUSING],
    "Belt-driven fan": DRIVE,
    "Thermostat housing": THERMOSTAT,
    "Bent radiator hose": [hose("upper_hose")],
    "Open-bottomed radiator": [ref("Finned radiator core"), ref("Radiator tank")],
    "Radiator": [ref("Open-bottomed radiator"), *LOWER_TANK],
    "Water pump": [ref("Water pump housing"), ref("Water pump impeller")],
    "Fan and pump assembly": [ref("Water pump"), ref("Belt-driven fan")],
    "Fanless engine": [
        ref("Engine with circulating oil"), *THERMOSTAT, *THERMOSTAT_FLOW,
    ],
    "Engine with empty thermostat seat": [
        ref("Engine with circulating oil"), ref("Fan and pump assembly"),
    ],
    "Engine with bare hose necks": [
        ref("Fanless engine"), ref("Fan and pump assembly"),
    ],
    "Radiator with hoses": [
        ref("Radiator"), *FITTED_HOSES, HOSE_CLAMPS[1], HOSE_CLAMPS[2],
    ],
    "Engine awaiting its radiator": [
        ref("Engine with bare hose necks"), *FITTED_HOSES, HOSE_CLAMPS[0], HOSE_CLAMPS[3],
    ],
    "Engine and radiator": [
        ref("Engine awaiting its radiator"), ref("Radiator"), HOSE_CLAMPS[1], HOSE_CLAMPS[2],
        *RADIATOR_FLOW,
    ],
}

VIEWS = {name: (-6, -5, 4) for name in (
    "Water pump impeller", "Water pump housing", "Water pump",
)}

UPPER_PIECES = tuple(p.name for p in UPPER_TANK)
LOWER_PIECES = tuple(p.name for p in LOWER_TANK)
DETAILS = {
    "Open-bottomed radiator": DetailInk("models/cooling-radiator", UPPER_PIECES),
    "Radiator": DetailInk("models/cooling-radiator", LOWER_PIECES),
    "Water pump": DetailInk(PUMP_SOURCE, ("impeller",)),
    "Engine awaiting its radiator": DetailInk("models/cooling-hoses"),
    "Fan and pump assembly": DetailInk(PUMP_SOURCE),
    "Fanless engine": DetailInk("models/cooling-valve"),
    "Engine with bare hose necks": DetailInk("models/cooling-valve", output="engine-with-fresh-thermostat.png"),
}
