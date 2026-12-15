"""The roadster's load-bearing floor, boxed sills and front and rear pressings."""

from pathlib import Path

from later.workshop import m, r, turn

SOURCE = (Path(__file__).resolve().parents[1] / "models" / "roadster-shell.sculta").read_text()
EYE = (4, -8, 5)
PX = 0.083

FAR_SILL = [
    m(part)
    for part in (
        "inner_sill_far",
        "sill_partition_far",
        "spot_weld_far",
        "lower_sill_far",
        "outer_sill_far",
    )
]
NEAR_SILL = [
    m(part)
    for part in (
        "inner_sill_near",
        "sill_partition_near",
        "spot_weld_near",
        "lower_sill_near",
    )
]
FLOOR = [m(part) for part in ("floor_left", "floor_right", "floor_crossbeam")] + [
    m("floor_pressing", at=(0, side * y, 0)) for side in (-1, 1) for y in (283, 367, 456, 543)
]
TUNNEL = [m(part) for part in ("tunnel", "tunnel_flange_left", "tunnel_flange_right")]
REAR_BODY = [
    m(part)
    for part in (
        "rear_quarter_left",
        "rear_quarter_right",
        "rear_tub_left",
        "rear_tub_right",
        "rear_floor",
        "rear_heelboard",
        "rear_deck_cross_rail",
        "rear_apron",
        "spring_hangers",
    )
]
FRONT_RAILS = [
    m(part)
    for part in (
        "front_arch_left",
        "front_arch_right",
        "front_inner_left",
        "front_inner_right",
        "front_rail_left",
        "front_rail_right",
        "radiator_support",
        "a_post_left",
        "a_post_right",
    )
]
FIREWALL = [m(part) for part in ("firewall", "cowl", "id_plate", "id_stamps")]
SILL_INSPECTION = [*NEAR_SILL, m("sill_end_cut")]

ITEMS = {
    "Sill partition": [m("sill_partition_near")],
    "Inner sill wall": [m("inner_sill_near")],
    "Lower sill rail": [m("lower_sill_near")],
    "Outer sill panel": [m("outer_sill_near")],
    "Transmission tunnel": TUNNEL,
    "Floor panels with one sill": [*FLOOR, *FAR_SILL],
    "Front cockpit wall": FIREWALL,
    "Front rails and arches": FRONT_RAILS,
    "Rear body section": REAR_BODY,
    "Sill awaiting its lower rail": NEAR_SILL[:3],
    "Open sill beam": NEAR_SILL,
    "Closed sill beam": SILL_INSPECTION,
    "Floor missing one sill beam": [r("Floor panels with one sill"), r("Transmission tunnel")],
    "Floor without a tunnel": [r("Floor panels with one sill"), *NEAR_SILL, m("outer_sill_near")],
    "Floor awaiting its rear body": [
        r("Floor missing one sill beam"),
        *NEAR_SILL,
        m("outer_sill_near"),
    ],
    "Engine bay": [r("Front rails and arches"), r("Front cockpit wall")],
    "Body missing its engine bay": [r("Floor awaiting its rear body"), r("Rear body section")],
    "Bodyshell": [r("Body missing its engine bay"), r("Engine bay")],
    "Intact bodyshell": [r("Bodyshell")],
}

SILL_VIEWS = (
    "Sill partition",
    "Inner sill wall",
    "Lower sill rail",
    "Outer sill panel",
    "Sill awaiting its lower rail",
    "Open sill beam",
    "Closed sill beam",
)
VIEWS = {name: (-4, -7, 5) for name in SILL_VIEWS}
SCALE = {name: 0.16 for name in SILL_VIEWS}
HIGHLIGHTS = {
    "Sill awaiting its lower rail": ["sill_partition_near", "spot_weld_near"],
    "Open sill beam": ["lower_sill_near"],
    "Closed sill beam": ["sill_end_cut"],
    "Floor without a tunnel": [part.name for part in NEAR_SILL] + ["outer_sill_near"],
}
# The loose beam shows its sectioned end. Restore the outer skin
# when it is attached and mark the complete visible beam.
ALTERNATIVES = {
    "Floor awaiting its rear body": {
        "Floor missing one sill beam": [p.name for p in NEAR_SILL] + ["outer_sill_near"],
    },
}
REWARDS = {"Bodyshell": 6}


def motion(reward, name, t):
    # Rotate each half of the finished shell once, including its children.
    if name in ("Body missing its engine bay", "Engine bay"):
        return turn("Z", 360 * t)
