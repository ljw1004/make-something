"""Camera magnification at the 390-pixel phone reference width."""
import re

# Base scale of the receiving assembly on each board.
PX_PER_MM = {1: 0.67, 2: 0.70, 3: 0.60, 4: 0.45, 5: 0.45}
# Close-ups share a camera scale until the built unit is fitted to a larger receiver.
OIL_PUMP_BENCH = (
    "Inner oil pump wheel", "Outer oil pump ring", "Nested pump wheels",
    "Oil pump housing", "Rotary oil pump", "Oil pickup and screen", "Oil pump with pickup",
)
INSPECTION_ZOOM = {
    2: {**dict.fromkeys(("Narrow valve spring", "Wide valve spring", "Paired valve springs"), 3),
        "Rocker arm": 2},
    3: {"Small crank sprocket": 1.3, "Chain tensioner": 2, "Spark plug": 1.4},
    4: {**dict.fromkeys(OIL_PUMP_BENCH, 2.15),
        **dict.fromkeys(("Oil valve spring and cap", "Plunger in valve body", "Oil pressure relief valve"), 2.1)},
    5: {**dict.fromkeys(("Water pump impeller", "Water pump housing", "Water pump"), 2),
        "Thermostat housing": 1.6},
}


def inspection_zoom(chapter, title):
    return INSPECTION_ZOOM.get(chapter, {}).get(title, 1)


RETURNS = {
    3: ("Moving pistons and crank", "Pushrod-operated valves"),
    4: ("Four-stroke engine",),
    5: ("Engine with circulating oil",),
}
EYES = {
    1: (5.6, -8, 3.1),
    2: (3.3, -8, 3.0),
    3: (5, -8, 9),
    4: (3, -8, 3.2),
    5: (5.5, -9, 4.1),
}


def slug(title):
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


ANIMATIONS = {(1, "Moving pistons and crank"), (2, "Pushrod-operated valves"),
              (3, "Tensioned timing chain"), (3, "Four-stroke engine"), (4, "Oil pump with pickup"),
              (4, "Engine with circulating oil"), (5, "Engine and radiator")}


def icon_name(title, chapter):
    suffix = f"-ch{chapter}" if title in RETURNS.get(chapter, ()) else ""
    return f"{slug(title)}{suffix}.webp"
