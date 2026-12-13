"""Wraparound screen and three-bow folding fabric roof in body coordinates."""

import itertools
from functools import cache
from math import atan2, cos, degrees, tau

import numpy as np

from later.workshop import m, r, slide, turn

SOURCE = """
def screen_bottom(y) = 558-0.000135*y*y
def screen_top(y) = 366-0.00016*y*y
def screen_lower(y) = 822-0.000056*y*y
def screen_upper(y) = 1209-0.000078*y*y
def glass_row(i) = [(screen_bottom(i),i,screen_lower(i)),
 (screen_top(i),i*0.945,screen_upper(i))]
screen_glass = glass(sheet([glass_row(-624+48*i) for i in range(27)],t=8))
def bottomline(y) = (screen_bottom(y),y,screen_lower(y))
def topline(y) = (screen_top(y),0.945*y,screen_upper(y))
screen_seal_bottom = rubber(tube([bottomline(-624+48*i) for i in range(27)],r=11))
screen_seal_top = rubber(tube([topline(-624+48*i) for i in range(27)],r=10))
screen_seal_left = rubber(tube([bottomline(-624),topline(-624)],r=11))
screen_seal_right = rubber(tube([bottomline(624),topline(624)],r=11))
screen_rail_bottom = alloy(tube([bottomline(-638+49.08*i) for i in range(27)],r=16))
screen_rail_top = alloy(tube([topline(-638+49.08*i) for i in range(27)],r=14))
def screen_post(s) = alloy(tube([(552,s*673,761),(520,s*657,811),
 (493,s*637,844),(415,s*619,998),(324,s*608,1164),(296,s*603,1181)],r=15))
screen_post_left = screen_post(-1)
screen_post_right = screen_post(1)
centre_brace = metal(tube([(551,0,828),(371,0,1206)],r=5)
 | add(sphere(10) | move(550,0,831)) | add(sphere(10) | move(373,0,1202)))

def bow() = tube([(0,-642,-215),(-3,-625,-128),(-10,-594,-44),
 (-15,-531,-14),(-18,-387,12),(-20,-197,26),(-21,0,31),(-20,197,26),
 (-18,387,12),(-15,531,-14),(-10,594,-44),(-3,625,-128),(0,642,-215)],r=11)
roof_bow_front = iron(bow())
roof_bow_middle = roof_bow_front
roof_bow_rear = roof_bow_front
roof_hinge_pin = alloy(cyl(13,29,z0=-14.5,segs=48) | rot(90,0,0))
def header(y) = (screen_top(y)-14,0.945*y,screen_upper(y)+14)
def end_bracket(s) = tube([header(s*629),(292,s*618,1189),(293,s*642,1181)],r=11)
roof_header = metal(tube([header(-629+48.38*i) for i in range(27)],r=13)
 | add(end_bracket(-1)) | add(end_bracket(1)))
roof_catch = metal(tube([(7,-27,0),(-21,-27,-16),(-42,-22,-31),
 (-47,19,-31),(-32,26,-18),(-15,26,-12)],r=7))
roof_catch_clasp = brass(box(42,48,10) | bevel(all,4))
def canvas(p) = p | smooth(40) | mat("black fabric hood",color=(0.062,0.078,0.075),metallic=0.07,roughness=0.79)
def roof_row(x,w,z,d) = [(x,-w,z-d-25),(x,-0.90*w,z-d),(x,-0.69*w,z-16),
 (x,-0.34*w,z-4),(x,0,z),(x,0.34*w,z-4),(x,0.69*w,z-16),
 (x,0.90*w,z-d),(x,w,z-d-25)]
roof_canvas_rear = canvas(sheet([roof_row(-817,596,814,40),roof_row(-771,605,866,35),
 roof_row(-676,613,987,40),roof_row(-590,624,1105,56),roof_row(-496,639,1188,66),
 roof_row(-409,645,1232,71)],t=7)
 | cut(box(250,805,126) | bevel(all,34,segs=3) | rot(0,-55,0) | move(-690,0,977)))
roof_canvas_centre = canvas(sheet([roof_row(-409,645,1232,71),roof_row(-263,645,1253,63),
 roof_row(-100,636,1260,66)],t=7))
roof_canvas_front = canvas(sheet([roof_row(-100,636,1260,66),roof_row(43,625,1253,65),
 roof_row(172,615,1240,58)],t=7))
roof_canvas_header = canvas(sheet([roof_row(172,615,1240,58),roof_row(282,603,1230,50),
 roof_row(356,589,1223,49)],t=7))
roof_backlight = glass(sheet([
 [(-760,-398,866),(-788,-196,850),(-795,0,846),(-788,196,850),(-760,398,866)],
 [(-639,-390,1026),(-646,-191,1021),(-648,0,1023),(-646,191,1021),(-639,390,1026)],
 [(-578,-376,1106),(-585,-187,1103),(-587,0,1103),(-585,187,1103),(-578,376,1106)]],t=8))
roof_window_seam = black(tube([(-758,-396,867),(-771,-283,884),(-781,0,885),
 (-771,283,884),(-758,396,867),(-641,392,1024),(-598,368,1080),
 (-603,0,1090),(-598,-368,1080),(-641,-392,1024),(-758,-396,867)],r=6))
"""

DISPLAY = {"25:Roadster body": "25:Body with closed doors"}
EYE = (4, -8, 5)
PX = 0.083
SCREEN_GLASS = [m("screen_glass")]
SEAL = [
    m(name)
    for name in ("screen_seal_bottom", "screen_seal_top", "screen_seal_left", "screen_seal_right")
]
SCREEN_FRAME = [
    m(name)
    for name in ("screen_rail_bottom", "screen_rail_top", "screen_post_left", "screen_post_right")
]
# Linkage geometry lives on each side of the hood. The pins on a pair of
# bowed tubes share a transverse axis throughout the fold.
SIDE = 642
JOINTS = np.array(
    [
        (-575, 0, 871),  # Body bracket
        (-435, 0, 982),  # Rear bow
        (-106, 0, 1013),  # Centre bow
        (185, 0, 994),  # Front bow
        (293, 0, 1181),  # Header end
    ],
    dtype=float,
)
BOWS = [
    m(f"roof_bow_{name}", at=(JOINTS[i, 0], 0, JOINTS[i, 2] + 215))
    for i, name in ((3, "front"), (2, "middle"), (1, "rear"))
]
LINKS = []
HINGES = []
for side, label in ((-SIDE, "left"), (SIDE, "right")):
    for i, (a, b) in enumerate(itertools.pairwise(JOINTS)):
        first = (int(a[0]), side, int(a[2]))
        last = (int(b[0]), side, int(b[2]))
        name = f"roof_link_{label}_{i}"
        # The two end bosses carry the pin. The bar ends inside each boss.
        SOURCE += (
            f"{name} = metal(tube([{first},{last}],r=10)"
            f" | add(cyl(16,10,z0=-5,segs=48) | rot(90,0,0) | move{first})"
            f" | add(cyl(16,10,z0=-5,segs=48) | rot(90,0,0) | move{last}))\n"
        )
        LINKS.append(m(name))
    for i, (x, _, z) in enumerate(JOINTS):
        name = f"roof_pin_{i}"
        HINGES.append(m(name, at=(x, side, z)))
for i in range(len(JOINTS)):
    SOURCE += f"roof_pin_{i} = roof_hinge_pin\n"
LINKS += HINGES
HEADER = [m("roof_header")] + [
    m(part, at=(337, side * 438, 1203))
    for side in (-1, 1)
    for part in ("roof_catch", "roof_catch_clasp")
]
CLOTH_SECTIONS = (
    ("roof_canvas_rear", "roof_backlight", "roof_window_seam"),
    ("roof_canvas_centre",),
    ("roof_canvas_front",),
    ("roof_canvas_header",),
)
CLOTH_CROWNS = np.array(
    [
        (-817, 0, 814),
        (-409, 0, 1232),
        (-100, 0, 1260),
        (172, 0, 1240),
        (356, 0, 1223),
    ],
    dtype=float,
)
COVER = [m(name) for names in CLOTH_SECTIONS for name in names]
ITEMS = {
    "Windscreen seal": SEAL,
    "Windscreen glass": SCREEN_GLASS,
    "Windscreen frame": SCREEN_FRAME,
    "Centre brace rod": [m("centre_brace")],
    "Roof hoop": [BOWS[1]],
    "Folding side hinge": [*LINKS[:4], *HINGES[:5]],
    "Roof rail and catches": HEADER,
    "Soft top with rear window": COVER,
    "Glass awaiting its frame": [*SCREEN_GLASS, *SEAL],
    "Unbraced windscreen": [*SCREEN_GLASS, *SEAL, *SCREEN_FRAME],
    "Windscreen": [*SCREEN_GLASS, *SEAL, *SCREEN_FRAME, m("centre_brace")],
    "Three-hoop roof frame": [*BOWS, *LINKS],
    "Uncovered roof frame": [*BOWS, *LINKS, *HEADER],
    "Folding soft top": [*BOWS, *LINKS, *HEADER, *COVER],
    "Roadster without a roof": [r("25:Body with closed doors"), r("Windscreen")],
    "Fastened roadster roof": [r("Roadster without a roof"), r("Folding soft top")],
    "Roadster body": [r("Roadster without a roof"), *BOWS, *LINKS, *HEADER, *COVER],
}
SCALE = {name: 0.158 for name in ITEMS if "Roadster" not in name and name != "Fastened roadster roof"}
SCALE["Centre brace rod"] = 0.19
VIEWS = {
    name: (5, -7, 4)
    for name in (
        "Windscreen seal",
        "Windscreen glass",
        "Windscreen frame",
        "Glass awaiting its frame",
        "Unbraced windscreen",
        "Windscreen",
    )
}
HIGHLIGHTS = {
    "Glass awaiting its frame": [part.name for part in SEAL],
    "Unbraced windscreen": [part.name for part in SCREEN_FRAME],
    "Windscreen": ["centre_brace"],
    "Uncovered roof frame": [part.name for part in HEADER],
}
REWARDS = {"Roadster body": 5}


LINK_SPANS = np.diff(JOINTS, axis=0)
LINK_BEARINGS = np.array([degrees(atan2(dz, dx)) for dx, _, dz in LINK_SPANS])
LINK_STOP_ANGLES = (
    (0, tuple(LINK_BEARINGS)),
    (0.27, (132, 29, 3, 143)),
    (0.55, (153, 103, -30, 210)),
    (1, (158, 188, 3, 182)),
)


def eased(value):
    fraction = max(0, min(value, 1))
    return fraction * fraction * (3 - 2 * fraction)


@cache
def fold_pose(t):
    cycle = (1 - cos(tau * t)) / 2
    release = eased(cycle / 0.105)
    fold = min(1, max(0, (cycle - 0.085) / 0.915))
    for (start, bearings_a), (end, bearings_b) in itertools.pairwise(LINK_STOP_ANGLES):
        if fold <= end:
            blend = eased((fold - start) / (end - start))
            bearings = [a + (b - a) * blend for a, b in zip(bearings_a, bearings_b)]
            break

    # Compose the link rotations from the fixed body pivot so connected pin
    # centres always match, even during the middle of the fold.
    centres = [JOINTS[0]]
    link_poses = []
    for i, bearing in enumerate(bearings):
        pose = slide(centres[i] - JOINTS[i]) @ turn("Y", LINK_BEARINGS[i] - bearing, JOINTS[i])
        link_poses.append(pose)
        centres.append((pose @ np.append(JOINTS[i + 1], 1))[:3])

    bow_poses = [np.eye(4)]
    for i, (tip, ramp) in enumerate(((-88, 1.0), (-99, 1.12), (-108, 1.34)), 1):
        pose = slide(centres[i] - JOINTS[i]) @ turn("Y", tip * eased(fold * ramp), JOINTS[i])
        bow_poses.append(pose)

    header_pose = link_poses[-1]
    support_poses = [*bow_poses, header_pose]
    moving_crowns = [
        (pose @ np.append(crown, 1))[:3] for pose, crown in zip(support_poses, CLOTH_CROWNS)
    ]
    cloth_poses = []
    for resting_a, resting_b, moving_a, moving_b in zip(
        CLOTH_CROWNS, CLOTH_CROWNS[1:], moving_crowns, moving_crowns[1:]
    ):
        # Both ends of each cloth bay stay with their support. Shared edges
        # have the same translation at the seam between two bays.
        matrix = np.eye(4)
        matrix[:3, 0] += ((moving_b - resting_b) - (moving_a - resting_a)) / (
            resting_b[0] - resting_a[0]
        )
        matrix[:3, 3] = moving_a - matrix[:3, :3] @ resting_a
        cloth_poses.append(matrix)
    return centres, link_poses, bow_poses, header_pose, cloth_poses, release


def motion(reward, name, t):
    centres, links, bows, header, cloth, release = fold_pose(t)
    if name.startswith("roof_link_"):
        return links[int(name.rsplit("_", 1)[-1])]
    if name.startswith("roof_pin_"):
        i = int(name.rsplit("_", 1)[-1])
        return slide(centres[i] - JOINTS[i])
    if name.startswith("roof_bow_"):
        return bows[{"rear": 1, "middle": 2, "front": 3}[name.rsplit("_", 1)[-1]]]
    if name == "roof_catch":
        return header @ turn("Y", 63 * release, (337, 0, 1203))
    if name in ("roof_header", "roof_catch_clasp"):
        return header
    for names, pose in zip(CLOTH_SECTIONS, cloth):
        if name in names:
            return pose
