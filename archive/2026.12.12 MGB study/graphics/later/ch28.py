"""Tubular seat frame, tensioned sling, trimmed seat and anchored belts."""

from later.workshop import m, r, stretch

SOURCE = """
def seat_outline(x,y) = [(-x+33,-y),(-100,-y),(x-55,-y+6),(x-16,-y+23),
 (x,-y+58),(x,y-58),(x-16,y-23),(x-55,y-6),(-100,y),(-x+33,y),
 (-x+9,y-17),(-x,y-43),(-x,-y+43),(-x+9,-y+17)]
def leather(p) = p | smooth(35) | mat("saddle tan leather",color=(0.79,0.534,0.295),
 metallic=0.06,roughness=0.61)
def welt(p) = p | smooth(35) | mat("chestnut leather piping",color=(.47,.266,.138),roughness=.63)
seat_frame = iron(tube([(-229,-185,94),(-198,-203,94),(-59,-207,96),(107,-194,103),
 (215,-181,110),(239,-148,112),(241,-105,114),(241,110,114),(239,149,112),
 (215,182,110),(107,194,103),(-59,207,96),(-198,203,94),(-229,185,94),
 (-246,153,94),(-246,-153,94),(-229,-185,94)],r=12))
seat_mounts = metal(box(86,36,20,at=(-200,-165,66)) | bevel(all,4)
 | add(box(86,36,20,at=(-200,165,66)) | bevel(all,4))
 | add(box(94,35,20,at=(160,-165,68)) | bevel(all,4))
 | add(box(94,35,20,at=(160,165,68)) | bevel(all,4)))
back_tabs = metal(box(79,18,42,at=(-222,-170,115)) | bevel(all,5)
 | add(box(79,18,42,at=(-222,170,115)) | bevel(all,5)))
def sling_row(x,w) = [(x,-w,101),(x,-0.63*w,93),(x,0,89),(x,0.63*w,93),(x,w,101)]
seat_sling = rubber(sheet([sling_row(-209,147),sling_row(-175,159),
 sling_row(-83,164),sling_row(43,163),sling_row(147,153),sling_row(199,132)],t=8))
def hook() = tube([(-11,20,0),(-5,14,5),(1,4,3),(2,0,-3),(0,-14,-5),
 (-2,-24,-2),(-1,-26,6),(7,-22,9)],r=3.6)
sling_hook = metal(hook())
def foam_shape() = loft([(98,seat_outline(224,184)),(116,seat_outline(234,190)),
 (171,seat_outline(240,191)),(200,seat_outline(229,183)),
 (215,seat_outline(212,164)),(221,seat_outline(196,138))])
seat_foam = ivory(foam_shape() | cut(sphere(172) | scale(1.16,1,.21) | move(-60,0,245)))
revealed_foam = ivory(foam_shape() | cut(box(316,145,190,at=(21,-143,135))))
def cover_skin() = loft([(100,seat_outline(228,191)),(118,seat_outline(237,195)),
 (173,seat_outline(243,193)),(203,seat_outline(232,184)),
 (218,seat_outline(216,163)),(224,seat_outline(201,140))],t=4)
leather_cover = leather(cover_skin() | add(loft([(217,seat_outline(216,163)),(224,seat_outline(203,142)),(228,seat_outline(196,135))])))
cover_window = leather(leather_cover | cut(box(316,148,193,at=(21,-143,135))))
seat_piping = welt(tube([(-212,-182,199),(-140,-189,200),(54,-185,205),
 (149,-177,206),(200,-168,205),(225,-140,205),(234,-100,204),(235,0,203),
 (234,100,204),(225,140,205),(200,168,205),(149,177,206),(54,185,205),
 (-140,189,200),(-212,182,199)],r=4))
def seam(y) = welt(tube([(-201,y,224),(-186,y,228),(25,y,228),(180,y,228),(200,y,224)],r=2.2))
cover_seam = seam(82)
cover_seam_far = seam(-82)
def back_outline(x,y) = [(-x+27,-y),(x-18,-y+8),(x,-y+39),(x,y-35),
 (x-15,y-10),(-x+28,y),(-x+7,y-34),(-x,-y+34)]
seat_back = leather(loft([(0,back_outline(28,168)),(26,back_outline(44,182)),
 (99,back_outline(50,189)),(214,back_outline(45,195)),(331,back_outline(40,188)),
 (403,back_outline(33,177)),(437,back_outline(24,152)),(450,back_outline(18,121))]))
back_piping = welt(tube([(5,-177,34),(9,-188,98),(12,-194,208),(17,-187,323),
 (14,-176,408),(8,-148,436),(2,-113,449),(0,112,449),(8,148,436),
 (14,176,408),(17,187,323),(12,194,208),(9,188,98),(5,177,34)],r=4))
back_feet = metal(box(13,25,68,at=(0,-157,-20)) | bevel(all,5)
 | add(box(13,25,68,at=(0,157,-20)) | bevel(all,5)))
seat_channel = metal(extrude2d([(-222,-14),(227,-14),(227,13),(-222,13)],21,29)
 | add(box(440,7,14,at=(0,-14,35))) | add(box(440,7,14,at=(0,13,35))))
seat_slider = iron(box(405,20,22,at=(-8,0,46)) | bevel(all,4))
seat_lever = metal(tube([(149,8,44),(188,21,52),(208,41,60),(235,43,63)],r=5))
belt_webbing = black(sheet([
 [(-215,-189,427),(-215,-142,427)],[(-166,-174,392),(-167,-127,393)],
 [(-123,-109,298),(-121,-53,290)],[(-55,-28,184),(-54,26,170)],[(34,66,85),(33,111,96)]],t=5))
lap_webbing = black(sheet([
 [(21,88,87),(61,88,87)],[(30,69,77),(74,69,79)],[(39,4,95),(84,4,99)],[(47,-102,106),(89,-102,108)],
 [(60,-186,64),(102,-186,66)],[(40,-227,7),(72,-227,7)]],t=4))
belt_tongue = alloy(extrude2d([(-25,-25),(25,-25),(25,-8),(16,3),(12,26),
 (-12,26),(-16,4),(-25,-8)],-2.5,2.5,
 holes=[[(-7,10),(7,10),(7,21),(-7,21)]]))
belt_anchors = alloy(box(43,11,38,at=(-215,-166,427)) | bevel(all,7)
 | cut(cyl(6.5,30,z0=-15,segs=24) | rot(90,0,0) | move(-215,-166,427))
 | add(box(39,12,38,at=(52,-222,11)) | bevel(all,6)))
buckle_foot = alloy(pipe(18,7,7,z0=-4,segs=36))
buckle_stalk = rubber(tube([(0,0,0),(1,1,47),(9,0,82),(26,-4,99)],r=9))
buckle_case = black(box(47,34,45,at=(33,-4,103)) | bevel(all,5)
 | cut(box(32,14,5,at=(34,-4,126))))
buckle_release = red(box(30,4,14,at=(34,-21,103)) | bevel(all,1.5))
"""

EYE = (4, -8, 5)
PX = 0.083
FRAME = [m(name) for name in ("seat_frame", "seat_mounts", "back_tabs")]
SLING = [m("seat_sling")] + [
    m("sling_hook", at=(x, side * y, 100), rot=(0, 0, 180 if side > 0 else 0))
    for side in (-1, 1)
    for x, y in ((-177, 181), (-114, 182), (-46, 183), (26, 181), (93, 176), (154, 169))
]
COVER = [m(name) for name in ("leather_cover", "seat_piping", "cover_seam", "cover_seam_far")]
BACK = [
    m(name, at=(-214, 0, 153), rot=(0, -19, 0)) for name in ("seat_back", "back_piping", "back_feet")
]
RAIL = [m("seat_channel"), m("seat_slider"), m("seat_lever")]
RAILS = [m(p.name, at=(0, y, 0)) for y in (-165, 165) for p in RAIL]
BELT = [
    m("belt_webbing"),
    m("lap_webbing"),
    m("belt_anchors"),
    m("belt_tongue", at=(34, 96, 87), rot=(0, 0, 20)),
]
BUCKLE = [
    m(name, at=(1, 99, -42))
    for name in (
        "buckle_foot",
        "buckle_stalk",
        "buckle_case",
        "buckle_release",
    )
]
SEAT = [*FRAME, *SLING, m("seat_foam"), *COVER, *BACK, *RAILS]
INSPECTION_SEAT = [
    *FRAME,
    *SLING,
    *BACK,
    *RAILS,
    m("revealed_foam"),
    m("cover_window"),
    m("cover_seam"),
]
DRIVER = (-75, -416, 331)
PASSENGER = (-75, 416, 331)
LEFT_BELT = (-193, -416, 488)
RIGHT_BELT = (-193, 416, 488)

ITEMS = {
    "Rubber seat sling": SLING,
    "Seat base frame": FRAME,
    "Foam seat cushion": [m("seat_foam")],
    "Leather cushion cover": COVER,
    "Padded seat back": BACK,
    "Sliding seat rail": RAIL,
    "Lap and shoulder belt": BELT,
    "Belt buckle on stalk": BUCKLE,
    "Seat frame without a cushion": [*FRAME, *SLING],
    "Uncovered seat cushion": [*FRAME, *SLING, m("revealed_foam")],
    "Seat base without a backrest": [
        *FRAME,
        *SLING,
        m("revealed_foam"),
        m("cover_window"),
        m("cover_seam"),
    ],
    "Seat without a backrest": [r("Seat base without a backrest"), *RAILS],
    "Seat without runners": [r("Seat base without a backrest"), *BACK],
    "Seat": INSPECTION_SEAT,
    "Fastened seat belt": [*BELT, *BUCKLE],
    "Trimmed seat": SEAT,
    "Cockpit missing a seat": [r("27:Open tourer"), r("Trimmed seat", at=DRIVER)],
    "Seats without belts": [r("Cockpit missing a seat"), r("Trimmed seat", at=PASSENGER)],
    "Open cockpit with seats": [
        r("27:Open tourer"),
        r("Trimmed seat", at=DRIVER),
        r("Trimmed seat", at=PASSENGER),
        r("Fastened seat belt", at=LEFT_BELT),
        r("Fastened seat belt", at=RIGHT_BELT),
    ],
    "Roadster body": [r("Open cockpit with seats")],
}
LARGE = ("Cockpit missing a seat", "Seats without belts", "Open cockpit with seats", "Roadster body")
SCALE = {name: (0.31 if name not in LARGE else PX) for name in ITEMS}
VIEWS = {name: (2, -7, 7) for name in LARGE}
HIGHLIGHTS = {
    "Roadster body": ["Fastened seat belt"],
    "Seat without a backrest": [p.name for p in RAILS],
    "Fastened seat belt": ["belt_tongue", "buckle_release"],
}
ALTERNATIVES = {
    "Seat": {
        "Seat without runners": [p.name for p in RAILS],
        "Seat without a backrest": [],
    },
}


DISPLAY = {"27:Roadster body": "27:Open tourer"}
SCALE["Belt buckle on stalk"] = 0.44


def fit_pose(name, pose):
    if name == "Fastened seat belt" and pose[1, 3] > 0:
        return pose @ stretch((1, -1, 1))
    return pose
