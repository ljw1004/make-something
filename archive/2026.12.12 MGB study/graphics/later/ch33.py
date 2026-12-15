"""British Racing Green exterior panels and polished fittings of the chrome-bumper roadster."""

from math import pi, sin

from later.workshop import m, r, slide, turn

SOURCE = """
def chrome(p) = p | smooth(38) | mat("polished chrome",
 color=(.76,.81,.82),metallic=.94,roughness=.15)
def grille_dark(p) = p | smooth(36) | mat("grille shadow",
 color=(.061,.07,.071),metallic=.14,roughness=.72)
def enamel_badge(p) = p | smooth(31) | mat("burgundy badge enamel",
 color=(.32,.041,.039),metallic=.26,roughness=.3)
def numberplate(p) = p | smooth(33) | mat("black stove enamel",
 color=(.043,.049,.055),metallic=.3,roughness=.36)

# The wings carry a rolled edge around their wheel openings.
def wing_row(x,s,inner,outer,top,low) = [
 (x,s*inner,top-10),(x,s*(inner*.61+outer*.39),top+6),
 (x,s*(inner*.22+outer*.78),top),(x,s*(outer-12),top-28),
 (x,s*outer,low+.44*(top-low)),(x,s*(outer-6),low+8),
 (x,s*(outer-25),low)]
def wing(s) = coachwork(sheet([
 wing_row(548,s,697,746,758,440),wing_row(576,s,679,750,772,383),
 wing_row(645,s,630,753,783,342),wing_row(690,s,594,753,791,328),wing_row(768,s,533,757,816,329),
 wing_row(818,s,510,758,837,325),wing_row(825,s,505,758,840,407),
 wing_row(846,s,500,758,851,466),wing_row(876,s,496,758,866,523),
 wing_row(934,s,490,758,885,585),wing_row(1003,s,484,757,896,628),
 wing_row(1075,s,480,756,898,651),wing_row(1156,s,477,756,897,663),
 wing_row(1232,s,473,756,893,653),wing_row(1307,s,467,756,884,628),
 wing_row(1374,s,458,755,874,589),wing_row(1430,s,453,752,864,534),
 wing_row(1479,s,449,749,850,466),wing_row(1504,s,446,746,843,395),
 wing_row(1516,s,444,744,840,351),wing_row(1540,s,442,743,834,343),
 wing_row(1618,s,435,736,818,348),wing_row(1685,s,429,723,806,359),
 wing_row(1739,s,421,707,794,373),wing_row(1769,s,416,691,781,388)],t=8))
wing_near = wing(-1)
wing_far = wing(1)

# Dealer-fit round Boomerang mirror. The sprung foot seats on the crown of
# the driver's wing and the swept arm carries the glass outside the body.
mirror_gasket = rubber(cyl(20,7,z0=-3,segs=52) | scale(1.45,1,1))
mirror_foot = chrome(revolve([(0,2),(20,2),(20,6),(17,10),(13,13),
 (11,22),(0,22)],segs=52) | scale(1.3,1,1))
mirror_arm = chrome(tube([(0,0,17),(3,-4,37),(10,-12,54),(19,-25,70),
 (27,-43,86),(32,-70,102),(29,-99,116),(19,-133,130)],r=8)
 | add(sphere(13) | move(19,-133,130)))
mirror_head = chrome(revolve([(0,-24),(18,-23),(38,-19),(53,-13),
 (61,-7),(63,-2),(63,3),(60,6),(57,6),(57,0),(0,0)],segs=72))
mirror_glass = cyl(57.6,4,z0=-1,segs=72)
 | mat("silvered wing mirror",color=(.68,.82,.87),metallic=.35,roughness=.16)

# Y-Z coordinates. A single polished rim wraps the opening and returns inward.
def rim_yz(s,w) = [
 (-489*w,638+(597-638)*s), (-477*w,638+(567-638)*s), (-444*w,638+(542-638)*s), (-399*w,638+(530-638)*s),
 (-282*w,638+(528-638)*s), (282*w,638+(528-638)*s), (399*w,638+(530-638)*s), (444*w,638+(542-638)*s),
 (477*w,638+(567-638)*s), (489*w,638+(597-638)*s), (485*w,638+(680-638)*s), (464*w,638+(716-638)*s),
 (421*w,638+(731-638)*s), (318*w,638+(741-638)*s), (0*w,638+(746-638)*s), (-318*w,638+(741-638)*s),
 (-421*w,638+(731-638)*s), (-464*w,638+(716-638)*s), (-485*w,638+(680-638)*s)]
grille_chrome_rim = chrome(extrude2d(rim_yz(1.02,1.025),1752,1788,
 holes=[rim_yz(.80,.945)]) | bevel(all,4,segs=2) | rot(0,90,0) | rot(90,0,0))
grille_slat = chrome(extrude2d([(-12,549),(-4,547),(8,558),(13,579),
 (13,702),(7,722),(-4,724),(-13,714)],-2.5,2.5) | rot(90,0,0))
grille_rail = grille_dark(box(12,888,11) | bevel(all,2))
grille_centre_bar = chrome(loft([(0,[(-27,-96),(27,-96),(31,99),(-31,99)]),
 (11,[(-22,-99),(22,-99),(26,103),(-26,103)]),
 (15,[(-19,-99),(19,-99),(23,103),(-23,103)])]))
def octagon(r) = [(r*cos(pi/8+i*pi/4),r*sin(pi/8+i*pi/4)) for i in range(8)]
mg_badge_frame = chrome(loft([(0,octagon(52)),(4,octagon(54)),(8,octagon(51))]))
mg_badge_inlay = enamel_badge(loft([(7,octagon(46)),(9,octagon(46))]))
mg_badge_letter_m = chrome(tube([(-31,-15,10),(-31,17,10),(-19,-1,10),
 (-7,17,10),(-7,-15,10)],r=3.5))
mg_badge_letter_g = chrome(tube([(29,16,10),(9,16,10),(5,10,10),
 (5,-8,10),(11,-15,10),(29,-15,10),(29,2,10),(19,2,10)],r=3.3))

def upper_row(y,x,z) = [(x-135,y,z+15),(x-66,y,z+12),(x-22,y,z+3),
 (x,y,z-11),(x+2,y,z-24)]
nose_upper_lip = coachwork(sheet([
 upper_row(-497,1768,744),upper_row(-453,1780,748),
 upper_row(-339,1791,755),upper_row(-214,1798,761),upper_row(0,1800,762),
 upper_row(214,1798,761),upper_row(339,1791,755),upper_row(453,1780,748),
 upper_row(497,1768,744)],t=8))
def valance_row(y,x,z) = [(x-98,y,357),(x-33,y,366),(x+2,y,397),
 (x+13,y,433),(x+8,y,481),(x,y,z)]
nose_lower_valance = coachwork(sheet([
 valance_row(-687,1754,525),valance_row(-625,1770,534),valance_row(-497,1780,534),
 valance_row(-398,1791,537),valance_row(-264,1802,537),valance_row(0,1810,537),
 valance_row(264,1802,537),valance_row(398,1791,537),valance_row(497,1780,534),
 valance_row(625,1770,534),valance_row(687,1754,525)],t=8))
def cheek(s) = coachwork(sheet([
 [(1767,s*481,532),(1777,s*487,586),(1771,s*487,675),(1768,s*478,737)],
 [(1781,s*529,536),(1784,s*536,577),(1778,s*519,679),(1764,s*505,761)],
 [(1791,s*596,536),(1795,s*597,574),(1777,s*570,682),(1761,s*570,774)],
 [(1776,s*654,523),(1780,s*663,577),(1770,s*672,684),(1757,s*657,773)],
 [(1740,s*706,495),(1747,s*716,550),(1744,s*716,680),(1737,s*700,753)]],t=8))
nose_cheek_near = cheek(-1)
nose_cheek_far = cheek(1)
def lamp_seat(s) = coachwork(loft([(1729,[(599+108*cos(i*pi/36),688+108*sin(i*pi/36)) for i in range(72)]),
 (1766,[(599+107*cos(i*pi/36),690+107*sin(i*pi/36)) for i in range(72)]),
 (1785,[(599+102*cos(i*pi/36),692+102*sin(i*pi/36)) for i in range(72)])],t=9)
 | rot(0,90,0) | rot(90,0,0) )
lamp_seat_far = lamp_seat(1)
lamp_seat_near = coachwork(lamp_seat(1) | mirror(y))
def turn_lens(p) = p | mat("clear indicator lens",color=(.73,.72,.57),metallic=.25,roughness=.25)
nose_indicator_rim = chrome(pipe(34,28,12,z0=-8,segs=76) | scale(1.16,.8,1))
nose_indicator_lens = turn_lens(cyl(30,7,z0=-2,segs=64) | scale(1.16,.78,1))
nose_indicator_bulb = ivory(sphere(9) | scale(1.3,.65,.49))

def bonnet_row(x,y,z,drop) = [
 (x,-y,z-drop),(x,-.84*y,z-.64*drop),(x,-.56*y,z-.29*drop),
 (x,-.29*y,z-.075*drop),(x,0,z),(x,.29*y,z-.075*drop),
 (x,.56*y,z-.29*drop),(x,.84*y,z-.64*drop),(x,y,z-drop)]
bonnet_skin = coachwork(sheet([
 bonnet_row(701,548,828,38),bonnet_row(715,543,839,35),bonnet_row(767,528,859,33),
 bonnet_row(874,494,880,27),bonnet_row(1028,478,893,20),bonnet_row(1160,465,894,16),
 bonnet_row(1300,455,885,16),bonnet_row(1427,445,864,13),
 bonnet_row(1536,438,839,13),bonnet_row(1650,429,810,10),
 bonnet_row(1718,419,787,7),bonnet_row(1744,409,772,4),
 bonnet_row(1756,404,759,4)],t=8))
bonnet_brace = coachwork(tube([(737,-427,798),(810,-400,821),(905,-352,848),
 (1060,-266,870),(1266,-146,865),(1485,-36,833),(1688,0,788)],r=12)
 | add(tube([(737,427,798),(810,400,821),(905,352,848),(1060,266,870),
 (1266,146,865),(1485,36,833),(1688,0,788)],r=12))
 | add(tube([(753,-391,800),(759,-236,815),(762,0,819),(759,236,802),(753,391,791)],r=10)) | move(0,0,-19))
bonnet_hinge = metal(box(104,31,12,at=(37,0,-2)) | bevel(all,4)
 | add(pipe(11,4.5,41,z0=-20,segs=38) | rot(90,0,0))
 | add(box(47,32,10,at=(-20,0,-16)) | bevel(all,3)))
bonnet_pin = metal(revolve([(0,-82),(6,-82),(15,-70),(15,-61),(8,-57),
 (8,8),(13,10),(13,15),(0,15)],segs=48))
bonnet_spring = metal(thread(12,16,9,7) | move(0,0,-65))
bonnet_pin_plate = metal(box(90,60,9,at=(-14,0,13)) | bevel(all,8,segs=2))
bonnet_safety_hook = metal(extrude2d([(-27,4),(14,6),(21,-20),(18,-63),
 (12,-81),(-15,-83),(-26,-75),(-26,-59),(-11,-63),(-7,-56),(-8,-13),
 (-27,-9)],-4,4) | rot(90,0,0))
bonnet_safety_pivot = brass(cyl(6,21,z0=-11,segs=32) | rot(90,0,0))
bonnet_receiver = metal(box(119,118,8,at=(1701,0,697)) | bevel(all,8)
 | cut(cyl(21,15,z0=690,segs=76) | move(1724,0,0))
 | cut(box(39,21,15,at=(1732,-38,697))))
bonnet_crossmember = coachwork(sheet([
 [(1600,-432,710),(1630,-432,692),(1763,-410,693),(1780,-412,723)],
 [(1589,-265,706),(1624,-265,691),(1776,-256,692),(1790,-256,726)],
 [(1584,0,708),(1624,0,690),(1782,0,690),(1792,0,725)],
 [(1589,265,706),(1624,265,691),(1776,256,692),(1790,256,726)],
 [(1600,432,710),(1630,432,692),(1763,410,693),(1780,412,723)]],t=8)
 | cut(cyl(26,30,z0=679,segs=60) | move(1724,0,0))
 | cut(box(51,28,31,at=(1731,-38,694))))
bonnet_latch_slider = brass(tube([(-31,0,0),(0,0,0),(15,0,-3),(18,11,-3)],r=5)
 | add(box(22,17,6,at=(-2,0,2)) | bevel(all,2)))

def boot_row(x,y,z,d) = [(x,-y,z-d),(x,-.86*y,z-.68*d),(x,-.59*y,z-.29*d),
 (x,-.29*y,z-.10*d),(x,0,z),(x,.29*y,z-.10*d),(x,.59*y,z-.29*d),
 (x,.86*y,z-.68*d),(x,y,z-d)]
boot_skin = coachwork(sheet([
 boot_row(-1819,506,750,23),boot_row(-1799,518,767,24),boot_row(-1753,526,782,25),
 boot_row(-1663,525,805,23),boot_row(-1574,518,818,21),boot_row(-1467,504,826,20),
 boot_row(-1356,498,829,18),boot_row(-1233,488,830,17),boot_row(-1104,469,829,15),
 boot_row(-1000,448,827,14),boot_row(-934,467,818,12)],t=8))
boot_brace = coachwork(tube([(-972,-391,788),(-1073,-323,802),(-1328,-194,803),
 (-1572,-86,798),(-1744,0,765)],r=9)
 | add(tube([(-972,391,788),(-1073,323,802),(-1328,194,803),
 (-1572,86,798),(-1744,0,765)],r=9)))
boot_hinge = chrome(box(87,38,9,at=(-31,0,1)) | bevel(all,5)
 | add(pipe(10,4.3,38,z0=-19,segs=38) | rot(90,0,0))
 | add(box(61,34,9,at=(26,0,-3)) | bevel(all,4)))
boot_fixed_hinge = coachwork(box(52,44,7,at=(22,0,-9)) | bevel(all,3))
boot_lock_body = chrome(revolve([(0,-6),(19,-6),(20,2),(17,10),(0,10)],segs=60))
boot_key_slot = grille_dark(box(13,2.7,1.5,at=(0,0,10)) | bevel(all,.6))

# Two thin blade bumpers with reinforced overriders, plus period black plates.
def bumper_row(x,y,z) = [(x-37,y,z-33),(x-15,y,z-38),(x+2,y,z-29),
 (x+10,y,z-13),(x+11,y,z+12),(x+4,y,z+29),(x-12,y,z+34),(x-34,y,z+28)]
def blade(z) = sheet([
 bumper_row(1735,-729,z+3),bumper_row(1775,-717,z+6),bumper_row(1823,-685,z+7),
 bumper_row(1870,-630,z+6),bumper_row(1901,-536,z+4),bumper_row(1910,-383,z+2),
 bumper_row(1919,-201,z),bumper_row(1920,0,z),bumper_row(1919,201,z),
 bumper_row(1910,383,z+2),bumper_row(1901,536,z+4),bumper_row(1870,630,z+6),
 bumper_row(1823,685,z+7),bumper_row(1775,717,z+6),bumper_row(1735,729,z+3)],t=8)
front_bumper = chrome(blade(461))
rear_bumper = chrome(blade(461) | scale(1,-1,1) | rot(0,0,180) | move(-48,0,21))
bumper_overrider = chrome(loft([(-68,[(-39,-24),(4,-24),(19,-13),(19,13),(4,24),(-39,24)]),
 (-49,[(-43,-27),(15,-27),(28,-14),(28,14),(15,27),(-43,27)]),
 (34,[(-38,-26),(12,-26),(26,-14),(26,14),(12,26),(-38,26)]),
 (65,[(-29,-19),(-1,-20),(12,-11),(12,11),(-1,20),(-29,19)])]))
bumper_bracket = iron(box(154,39,16) | bevel(all,5))
plate_border = chrome(box(499,115,6) | bevel(all,5,segs=2))
plate_black = numberplate(box(480,101,7,at=(0,0,4)) | bevel(all,4,segs=2))
plate_numbers = ivory(text3d("MGB 196D",height=53,depth=2.4) | move(0,0,8))
plate_screws = metal(cyl(4.4,2.5,z0=7,segs=28) | move(-218,36,0)
 | add(cyl(4.4,2.5,z0=7,segs=28) | move(218,36,0)))
side_trim = chrome(tube([(-557,-747,755),(-458,-751,760),(-260,-752,765),
 (0,-752,765),(229,-752,759),(438,-745,746),(546,-742,730)],r=4.1))
side_trim_far = chrome(side_trim | mirror(y))
def flank_strip(s) = tube([(593,s*751,737),(702,s*758,742),(869,s*762,751),
 (1048,s*761,753),(1202,s*761,749),(1364,s*759,741),(1537,s*746,727),
 (1686,s*726,706),(1735,s*713,688)],r=4.5)
wing_trim = chrome(flank_strip(-1))
wing_trim_far = chrome(flank_strip(1))
def rear_strip(s) = tube([(-573,s*746,747),(-688,s*748,755),(-865,s*754,765),
 (-1031,s*762,776),(-1216,s*764,780),(-1431,s*751,775),
 (-1639,s*729,761),(-1785,s*692,736)],r=4.5)
rear_trim = chrome(rear_strip(-1))
rear_trim_far = chrome(rear_strip(1))
"""

EYE = (4, -8, 5.5)
PX = 0.083
FACE_ROT = (90, 0, 90)
REAR_ROT = (90, 0, -90)
BONNET_PIVOT = (714, 0, 819)
BOOT_PIVOT = (-925, 0, 810)
PIN_AT = (1724, 0, 750)
HOOK_AT = (1730, -38, 750)
MIRROR_FOOT = (1156, -673, 900)
MIRROR_HEAD = (1145, -801, 1032)

RIM = [m("grille_chrome_rim")]
# One sheet of pressed slats extends almost to the rolled side corners.
INSERT = [m("grille_slat", at=(1763 - 0.000077 * y * y, y, 0)) for y in range(-440, 441, 20)] + [
    m("grille_rail", at=(1735, 0, z)) for z in (568, 703)
]
BADGE_PARTS = ("mg_badge_frame", "mg_badge_inlay", "mg_badge_letter_m", "mg_badge_letter_g")
BADGE = [m(name, at=(1800, 0, 667), rot=FACE_ROT) for name in BADGE_PARTS]
BAR = [m("grille_centre_bar", at=(1786, 0, 638), rot=FACE_ROT), *BADGE]
BONNET = [m("bonnet_skin"), m("bonnet_brace")] + [
    m("bonnet_hinge", at=(714, y, 808)) for y in (-432, 432)
]
CATCH = [
    *(m(name, at=PIN_AT) for name in ("bonnet_pin", "bonnet_spring", "bonnet_pin_plate")),
    *(m(name, at=HOOK_AT) for name in ("bonnet_safety_hook", "bonnet_safety_pivot")),
]
WINGS = (
    [
        m(name)
        for name in (
            "wing_near",
            "wing_far",
            "wing_trim",
            "wing_trim_far",
            "nose_upper_lip",
            "nose_lower_valance",
            "nose_cheek_near",
            "nose_cheek_far",
            "lamp_seat_near",
            "lamp_seat_far",
            "bonnet_crossmember",
            "bonnet_receiver",
        )
    ]
    + [m("bonnet_latch_slider", at=(1724, 0, 689))]
    + [m(name, at=MIRROR_FOOT, rot=(3, 1, 0)) for name in ("mirror_gasket", "mirror_foot")]
    + [m("mirror_arm", at=MIRROR_FOOT)]
    + [m(name, at=MIRROR_HEAD, rot=(0, -86, -9)) for name in ("mirror_head", "mirror_glass")]
    + [
        m(name, at=(1796, y, 556), rot=FACE_ROT)
        for y in (-590, 590)
        for name in ("nose_indicator_rim", "nose_indicator_lens", "nose_indicator_bulb")
    ]
)
BOOT = (
    [m("boot_skin"), m("boot_brace")]
    + [m("boot_hinge", at=(-940, y, 809)) for y in (-333, 333)]
    + [m(name, at=(-1805, 0, 759), rot=(0, -39, 0)) for name in ("boot_lock_body", "boot_key_slot")]
    + [m(name, at=(-1722, 0, 792), rot=(0, -17, 0)) for name in BADGE_PARTS]
)
FRONT_BUMPER = (
    [m("front_bumper")]
    + [m("bumper_overrider", at=(1914, y, 465)) for y in (-356, 356)]
    + [m("bumper_bracket", at=(1837, y, 452)) for y in (-350, 350)]
    + [
        m(name, at=(1881, 0, 383), rot=FACE_ROT)
        for name in (
            "plate_border",
            "plate_black",
            "plate_numbers",
            "plate_screws",
        )
    ]
)
REAR_BUMPER = (
    [m("rear_bumper")]
    + [m("bumper_overrider", at=(-1962, y, 486), rot=(0, 0, 180)) for y in (-356, 356)]
    + [m("bumper_bracket", at=(-1918, y, 474)) for y in (-350, 350)]
    + [
        m(name, at=(-1938, 0, 583), rot=REAR_ROT)
        for name in (
            "plate_border",
            "plate_black",
            "plate_numbers",
            "plate_screws",
        )
    ]
)
BODY = [
    r("28:Open cockpit with seats"),
    *(m(name) for name in ("side_trim", "side_trim_far", "rear_trim", "rear_trim_far")),
    *(m("boot_fixed_hinge", at=(-925, y, 801)) for y in (-333, 333)),
]
ITEMS = {
    "Slatted grille insert": INSERT,
    "Chrome grille rim": RIM,
    "MG badge and bar": BAR,
    "Bonnet pin and catch": CATCH,
    "Hinged bonnet": BONNET,
    "Front wings and crosspiece": [*WINGS, r("32:Mounted headlights")],
    "Hinged boot lid": BOOT,
    "Bumper and number plate": FRONT_BUMPER,
    "Unbadged grille": [*RIM, *INSERT],
    "MG grille": [r("Unbadged grille"), *BAR],
    "Bonnet assembly": [*BONNET, *CATCH],
    "Nose awaiting its grille": [r("Front wings and crosspiece"), r("Bonnet assembly")],
    "Nose assembly": [r("Nose awaiting its grille"), r("MG grille")],
    "Body without a nose": [*BODY, r("Hinged boot lid"), r("32:Mounted rear lamps")],
    "Body with open boot": [*BODY, r("Nose assembly")],
    "Body without bumpers": [r("Body without a nose"), r("Nose assembly")],
    "Rear bumper and plate": REAR_BUMPER,
    "MGB body": [
        r("Body without bumpers"),
        r("Bumper and number plate"),
        r("Rear bumper and plate"),
    ],
    "_MGB with bonnet raised": [
        *BODY,
        r("32:Mounted rear lamps"),
        r("Hinged boot lid"),
        r("Front wings and crosspiece"),
        r("MG grille"),
        r("Bonnet assembly", at=tuple(turn("Y", -43, BONNET_PIVOT)[:3, 3]), rot=(0, -43, 0)),
        r("Bumper and number plate"),
        r("Rear bumper and plate"),
    ],
}
SCALE = {
    "Slatted grille insert": 0.153,
    "Chrome grille rim": 0.153,
    "MG badge and bar": 0.48,
    "Bonnet pin and catch": 1.12,
    "Unbadged grille": 0.153,
    "MG grille": 0.153,
    "Bumper and number plate": 0.105,
}
VIEWS = {
    "Slatted grille insert": (10, -2, 2),
    "Chrome grille rim": (10, -2, 2),
    "MG badge and bar": (10, -2, 2),
    "Unbadged grille": (10, -2, 2),
    "MG grille": (10, -2, 2),

}
FINE_MARKS = ("Bonnet assembly",)
HIGHLIGHTS = {

    "Bonnet assembly": [part.name for part in CATCH],
}
UNMARKED = ("Body without bumpers",)
REWARDS = {"Nose awaiting its grille": 5}


def motion(reward, name, t):
    if reward != "Nose awaiting its grille":
        return None
    travel = sin(pi * t) ** 2
    release = max(0, (travel - 0.50) / 0.50)
    if name == "Bonnet assembly":
        return turn("Y", -3.2 * min(travel * 4, 1) - 40 * release, BONNET_PIVOT)
    if name == "bonnet_latch_slider":
        return slide((0, -20 * min(travel * 4, 1), 0))
    if name == "bonnet_safety_hook":
        return turn("Y", -31 * min(release * 5, 1), HOOK_AT)
