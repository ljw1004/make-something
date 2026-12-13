"""An open banjo axle shows four bevel gears and a pinion at right angles."""

from math import atan, cos, degrees, pi, sin, sqrt, tau

from later.workshop import m, r, turn

PX = 1.12
EYE = (-9, -2.3, 2.4)
AXLE_PX = 0.255
HUB_STATION = 657
SHAFT_START = 17
FLANGE_Y = 614
PINION_FLANGE = 164
AXLE = "Rear axle"
CROSS = "Cross pin"
BEVEL = "Small bevel gear"
SIDE = "Side gear"
CROWN = "Crown wheel"
CAGE = "Gear cage"
BEARINGS = "Cage bearings and shims"
PINION = "Axle drive pinion"
HOUSING = "Rear axle housing"
SHAFT = "Wheel shaft and hub"
EMPTY = "Empty differential cage"
SIDES = "Cage awaiting small bevel gears"
BEVELS = "Cage awaiting its cross pin"
DIFF = "Rear differential"
CARRIER = "Differential assembly"
OPEN_AXLE = "Axle awaiting its differential"
BARE_AXLE = "Axle without wheel shafts"
INNER = "_Rotating bearing cones"
ROLLERS = "_Cage bearing rollers"
OUTER = "_Fixed bearing cups"


# Both members of a bevel pair share a cone apex at the intersection of
# their axes. Work in distance along the cone and height normal to it.
# Pitch radii are proportional to tooth counts. A tooth narrows towards
# the apex in both dimensions. The crown and pinion sweep in opposite hands.
def bevel(name, teeth, mate, start, end, back, sweep=0):
    angle = atan(teeth / mate)
    radial, axial = sin(angle), cos(angle)
    root, tip = -3.8, 3.0
    half = pi * end * radial / teeth * (.41 if sweep else .44)

    def point(s, h):
        return (round(s * radial + h * axial, 5), round(s * axial - h * radial, 5))

    toe = point(start, root * start / end)
    heel = point(end, root)
    blank = [toe, heel, *back, toe]
    sections = []
    steps = 4 if sweep else 1
    for i in range(steps + 1):
        t = i / steps
        s = start + (end - start) * t
        centre = sweep * (t * t - .5)
        corners = []
        for h, sign in [(root - .5, -1), (tip, -1), (tip, 1), (root - .5, 1)]:
            width = half - .43 * h
            corners.append((round(h * s / end, 5), round((centre + sign * width) * s / end, 5)))
        sections.append((s, corners))
    return f"""
{name}_blank = metal(revolve({blank},segs=96))
{name}_tooth = metal(loft({sections}) | rot(0,{degrees(angle)},0))
"""


def dome(radius, radii):
    return [(r, round(sqrt(radius**2 - r**2), 5)) for r in radii]


# The shoulder behind each side gear is flat. The small wheels run on
# spherical washers concentric with the pitch cones and the cage seat.
radii = [*range(24, 8, -1), 8.2]
cap = dome(50, radii)
cup = dome(52, radii)
SOURCE = bevel("side", 16, 12, 27, 45, [(34, 36), (31, 40), (13.6, 40), (13.6, 19.24)])
SOURCE += bevel("spider", 12, 16, 27, 45, [*dome(49.99, radii), (8.2, 23.88)])
SOURCE += bevel("crown", 40, 10, 71, 94, [(93, 32), (91, 34), (60, 34), (60, 25), (64, 25)], 3)
SOURCE += bevel("pinion", 10, 40, 71, 94, [(18, 94), (14, 96), (14, 151),
    (11.97, 153), (11.97, 164), (0, 164), (0, 69.6)], -3)
SOURCE += f"""
spider_washer = brass(revolve({[*cap, *reversed(cup), cap[0]]},segs=96))
side_washer = brass(pipe(30,15.5,2,z0=40,segs=80))
cross_pin = metal(revolve([(0,-63.5),(7,-63.5),(8,-62),(8,62),(7,63.5),(0,63.5)],segs=48))
crown_bolt = metal(cyl(5,4,z0=42,segs=6))
# Leave the rim and both cross-pin bores intact when opening the cage.
_cage = revolve([(15,-77),(29.98,-77),(29.98,-54),(37,-54),(43,-47),(51,-41),
  (58,-27),(64,-13),(64,13),(58,27),(54,34),(73,34),(73,42),(51,42),
  (43,47),(37,54),(29.98,54),(29.98,77),(15,77),(15,-77)],segs=96)
_seat = revolve({[(0,-42), *[(round(sqrt(52.04**2-y*y),5),y) for y in range(-42,43,2)], (0,42)]},segs=128)
cage_body = iron(_cage | cut(_seat)
  | cut(box(160,66,57))
  | cut(box(80,86,75,at=(-42,0,-4)))
  | cut(box(52,86,8,at=(-27.5,0,37)))
  | cut(box(52,109,65,at=(-51,0,0)))
  | cut(cyl(8.2,150,z0=-75,segs=48) | rot(90,0,0)))
# Races follow both tapered ends of each roller. The shim abuts the
# rotating shoulder; the outer ring seats in a stationary carrier boss.
bearing_inner = metal(revolve([(30,-10),(34.125,-10),(32.875,10),(30,10),(30,-10)],segs=128))
bearing_outer = iron(revolve([(41.89,-10),(47,-10),(47,10),(43.14,10),(41.89,-10)],segs=128))
bearing_roller = metal(revolve([(0,-8),(4,-8),(5,8),(0,8)],segs=32))
bearing_shim = brass(pipe(34,30,2,z0=-12,segs=96))
_bearing_seat = revolve([(47,56),(51,56),(54,64),(54,77),(42,86),
 (32,86),(32,76),(47,76),(47,56)],segs=128) | cut(box(66,80,38,at=(-33,40,70)))
pinion_flange = metal(revolve([(12,-4),(41,-4),(43,-2),(43,5),(41,7),(12,7),(12,-4)],segs=68))
pinion_witness = ivory(box(4,3.5,2,at=(30,0,-5)))
axle_crown_witness = ivory(box(10,4,2,at=(82,0,35)))
_axle_bowl = revolve([(30,-111),(40,-111),(45,-94),(65,-83),(91,-71),(109,-51),
  (116,-15),(116,15),(109,51),(91,71),(65,83),(45,94),(40,111),(30,111),
  (30,91),(56,78),(83,64),(101,47),(108,14),(108,-14),(101,-47),
  (83,-64),(56,-78),(30,-91),(30,-111)],segs=88)
_axle_window = box(252,125,247,at=(0,-10,64))
axle_bowl = iron((_axle_bowl | rot(-90,0,0)) | cut(_axle_window)
  | cut(box(52,250,260,at=(122,0,0)))
  | add(_bearing_seat | rot(-90,0,0)) | add(_bearing_seat | rot(90,0,0)))
nose_casting = iron(revolve([(14.2,96),(65,96),(62,106),(48,119),(36,136),
  (35,150),(14.2,150),(14.2,96)],segs=72) | cut(box(78,84,62,at=(-39,-42,123))))
axle_tube = black(revolve([(19,0),(40,0),(41,15),(35,22),(35,400),
  (38,410),(38,451),(53,455),(53,463),(19,463),(19,0)],segs=60)
  | cut(box(62,55,136,at=(-23,25,62))))
spring_saddle = iron(box(82,60,26,at=(0,0,-23))
  | cut(cyl(35,68,z0=-34,segs=60) | rot(90,0,0)))
hub_flange = metal(revolve([(13,-25),(22,-25),(23,-17),(29,-16),(29,0),
  (49,0),(51,2),(51,10),(49,12),(24,12),(24,23),(17,25),(13,25),(13,-25)],segs=72))
hub_stud = metal(revolve([(0,0),(4.2,0),(4.2,14),(3.8,16),(0,16)],segs=28))
wheel_halfshaft = metal(revolve([(0,0),(11.35,0),(11.35,37),(14,39),(14,567),
  (12.95,571),(12.95,608),(0,608)],segs=48))
wire_extension = metal(revolve([(14,0),(24,0),(24,11),(26,13),(28,15),(26,19),
  (24,22),(24,44),(22,46),(22,65),(20,67),(14,67),(14,0)],segs=76))
wire_splines = metal(box(2.8,2.4,23,at=(24,0,33)) | radial(36,r=0,axis=z))
wire_thread = metal(thread(21.8,23,3.175,16) | move(0,0,48))
axle_spline = metal(box(2.5,2.45,35,at=(12.1,0,18.5)))
side_inner_spline = metal(box(2.6,3.55,20,at=(13,0,29.5)))
axle_witness = brass(box(23,10,5,at=(38,0,14)))
"""


def radial(mesh, count, phase=0):
    return [m(mesh, rot=(0, 0, phase + 360 * i / count)) for i in range(count)]


# The brake bench reuses this section of the same four-stud hub. The
# extension projects through the drum to carry the splines and spinner.
def rear_hub():
    return [
        m("hub_flange"),
        m("wire_extension", at=(0, 0, 12)),
        m("wire_splines", at=(0, 0, 12)),
        m("wire_thread", at=(0, 0, 12)),
        m("axle_witness"),
        *(
            m("hub_stud", at=(37 * cos(i * tau / 4), 37 * sin(i * tau / 4), 11))
            for i in range(4)
        ),
    ]


def shaft_parts():
    return [
        m("wheel_halfshaft"),
        *radial("axle_spline", 12),
        r("_Rear wire hub", at=(0, 0, FLANGE_Y - SHAFT_START)),
    ]


def bearing_pair(part):
    return [r(part, at=(0, side * 66, 0), rot=(-side * 90, 0, 0)) for side in (-1, 1)]


ITEMS = {
    CROSS: [m("cross_pin")],
    BEVEL: [m("spider_blank"), m("spider_washer"), *radial("spider_tooth", 12, 15)],
    SIDE: [m("side_blank"), m("side_washer"), *radial("side_tooth", 16),
           *radial("side_inner_spline", 12, 15)],
    CROWN: [m("crown_blank"), m("axle_crown_witness"), *radial("crown_tooth", 40)],
    "_Crown fasteners": [m("crown_bolt", at=(65 * cos(i * tau / 8), 65 * sin(i * tau / 8), 0)) for i in range(8)],
    CAGE: [m("cage_body", rot=(-90, 0, 0))],
    "_Cone": [m("bearing_inner"), m("bearing_shim")],
    "_Cup": [m("bearing_outer")],
    "_Rollers": [m("bearing_roller", at=(38 * cos(i * tau / 16), 38 * sin(i * tau / 16), 0))
       for i in range(16)],
    BEARINGS: [r("_Cone"), r("_Rollers"), r("_Cup")],
    INNER: bearing_pair("_Cone"),
    ROLLERS: bearing_pair("_Rollers"),
    OUTER: bearing_pair("_Cup"),
    "_Pinion head and stem": [m("pinion_blank"), *radial("pinion_tooth", 10, 108)],
    PINION: [
        r("_Pinion head and stem", rot=(0, 90, 0)),
        m("pinion_flange", at=(PINION_FLANGE - 7, 0, 0), rot=(0, 90, 0)),
        m("pinion_witness", at=(PINION_FLANGE - 7, 0, 0), rot=(0, 90, 0)),
    ],
    HOUSING: [
        m("axle_bowl"),
        m("nose_casting", rot=(0, 90, 0)),
        *(m("axle_tube", at=(0, side * 111, 0), rot=(-side * 90, 0, 0)) for side in (-1, 1)),
        *(m("spring_saddle", at=(0, side * 448, 0)) for side in (-1, 1)),
    ],
    "_Rear wire hub": rear_hub(),
    SHAFT: shaft_parts(),
    "_Near side gear": [r(SIDE)],
    "_Far side gear": [r(SIDE)],
    "_Upper pinion": [r(BEVEL)],
    "_Lower pinion": [r(BEVEL)],
    "_Near wheel shaft": [r(SHAFT)],
    "_Far wheel shaft": [r(SHAFT)],
    # At the forward edge the crown moves down. The pinion turning about
    # negative X has that same tangent on the positive-Y side of its shaft.
    EMPTY: [r(CAGE), r(CROWN, rot=(-90, 0, 0)), r("_Crown fasteners", rot=(-90, 0, 0))],
    SIDES: [
        r(EMPTY),
        r("_Near side gear", rot=(90, 0, 0)),
        r("_Far side gear", rot=(-90, 0, 0)),
    ],
    BEVELS: [
        r(SIDES),
        r("_Upper pinion"),
        r("_Lower pinion", rot=(180, 0, 0)),
    ],
    DIFF: [r(BEVELS), r(CROSS)],
    CARRIER: [r(DIFF), r(INNER), r(ROLLERS), r(OUTER)],
    OPEN_AXLE: [r(HOUSING), r(PINION)],
    BARE_AXLE: [r(OPEN_AXLE), r(CARRIER)],
    AXLE: [
        r(BARE_AXLE),
        r("_Near wheel shaft", at=(0, -SHAFT_START, 0), rot=(90, 0, 0)),
        r("_Far wheel shaft", at=(0, SHAFT_START, 0), rot=(-90, 0, 0)),
    ],
}

# A shaft and an axle that accepts it share the axle bench scale.
SCALE = dict.fromkeys((HOUSING, OPEN_AXLE, BARE_AXLE, AXLE, SHAFT), AXLE_PX)
REWARDS = {DIFF: 3.6, AXLE: 4.0}
HIGHLIGHTS = {
    EMPTY: [CROWN, "_Crown fasteners"],
    SIDES: ["_Near side gear", "_Far side gear"],
    BEVELS: ["_Upper pinion", "_Lower pinion"],
    CARRIER: [INNER, ROLLERS, OUTER],
    OPEN_AXLE: [PINION],
    BARE_AXLE: [CARRIER],
}


def bearing_motion(name, t):
    if name == INNER:
        return turn("Y", 360 * t)
    if name == ROLLERS:
        # The outer race stays still. Seven of the sixteen roller spacings
        # per turn approximate the mean orbit ratio (33.5 / 76) and loop.
        return turn("Y", 360 * t * 7 / 16)


def motion(reward, name, t):
    # The carrier advances steadily; relative wheel motion trades between the two sides.
    carrier = 360 * t
    relative = 47 * sin(tau * t)
    if name == DIFF:
        return turn("Y", carrier)
    if name == PINION:
        return turn("X", -4 * carrier)
    if name in ("_Near side gear", "_Far side gear"):
        return turn("Y", relative if name == "_Near side gear" else -relative)
    if name in ("_Upper pinion", "_Lower pinion"):
        return turn("Z", 4 * relative / 3 if name == "_Upper pinion" else -4 * relative / 3)
    if name in ("_Near wheel shaft", "_Far wheel shaft"):
        return turn("Y", carrier + (relative if name == "_Near wheel shaft" else -relative))
    return bearing_motion(name, t)


INITIAL = {key: turn("X", -90) for key in (SIDE, BEARINGS, SHAFT)}
INITIAL[CROWN] = turn("X", -90)
# Sight down into the housing so the drive pinion stays visible under the crown.
VIEWS = dict.fromkeys((PINION, HOUSING, OPEN_AXLE, BARE_AXLE, AXLE, SHAFT), (-4, -3, 10))
