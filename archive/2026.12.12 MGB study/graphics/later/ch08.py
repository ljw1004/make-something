from math import acos, atan2, cos, degrees, hypot, radians, sin, tau

from later.workshop import m, r, stretch, turn

SOURCE = """
# Lucas-style round distributor and canister coil with inspection sectors.
def wind(r,h,n,wire,z) = tube([(r*cos(t*pi/7),r*sin(t*pi/7),z+h*t/(14*n))
  for t in range(14*n+1)],r=wire)
laminations = iron(extrude2d([(-8,-4),(-5,-7),(5,-7),(8,-4),(8,4),(5,7),(-5,7),(-8,4)],-12,85))
lamina = metal(box(0.6,13.9,97.2,at=(0,0,36.5)))
# The many layers of fine wire go onto the core first. A shared window
# through the can and primary leaves the fine wire visible beneath.
def coil_section(p) = p | cut(box(40,45,65,at=(14,-19,28)))
secondary = copper(pipe(16.6,9.4,57,z0=1,segs=80))
secondary_detail = copper(wind(16.9,27.5,18,.53,2) | add(wind(16.9,27.5,18,.53,29.5)))
primary = copper(coil_section(wind(20.4,58,14,1.7,0)))
primary_leads = copper(tube([(18.4,8.8,56.2),(19,5,63),(16,0,69),(16,0,75)],r=1.7)
  | add(tube([(-20.4,0,2),(-22.3,0,4),(-22.3,0,61),(-16,0,69),(-16,0,75)],r=1.5)))
coil_can = metal(revolve([(0,-8),(24,-8),(27,-5),(27,66),(26,70),(24,70),(24,65),(24,-4),(0,-4)],segs=80)
  | cut(box(53,61,80,at=(8,-28,33))))
coil_cap = black(revolve([(0,70),(26,70),(26,74),(23,76),(13,76),(10,82),
  (8,85),(5,85),(5,76),(0,76)],segs=64))
coil_tower = brass(pipe(5.3,2,8,z0=76,segs=36))
terminal = brass(cyl(3.25,7,z0=75,segs=6))
drive_spindle = metal(revolve([(0,-56),(7,-56),(8,-53),(8,-27),(10,-25),(10,-9),
  (15,-9),(15,-5),(7,-5),(7,32),(0,32)],segs=56))
distributor_body = alloy(revolve([(7.95,-51),(12,-51),(13,-47),(13,-20),(24,-15),(37,-12),
  (38,7),(41,8),(41,12),(37,12),(33,7),(33,-6),(10,-11),(7.95,-15),(7.95,-51)],segs=72)
  | cut(box(64,70,29,at=(10,-28,0))))
weight_pivot = metal(cyl(3.9,10,z0=-6,segs=32))
weight = iron(extrude2d([(7,-3),(12,-8),(21,-10),(26,-8),(30,-2),(28,6),(20,10),
  (12,9),(14,4),(18,1),(14,-2)],-4,1,holes=[]))
advance_spring = metal(wind(3.1,15,8,.66,0) | add(tube([(2.1,0,-4),(0,0,-4),(0,0,-2),(3.1,0,0)],r=.66))
  | add(tube([(3.1,0,15),(0,0,17),(0,0,19),(2.1,0,19)],r=.66)))
def cam_radius(i) = 9+2.4*(0.5+0.5*cos(i*pi/8))*(0.5+0.5*cos(i*pi/8))*(0.5+0.5*cos(i*pi/8))
cam = metal(extrude2d([(cam_radius(i)*cos(i*pi/32),cam_radius(i)*sin(i*pi/32)) for i in range(64)],
  11,23,holes=[[(7.1*cos(i*pi/28),7.1*sin(i*pi/28)) for i in range(56)]]))
point_deck = metal(pipe(37,20,2.7,z0=10,segs=72))
condenser = alloy(revolve([(0,0),(8.5,0),(9,1),(9,24),(8.4,25),(0,25)],segs=48)
  | rot(0,90,0) | move(-18,-21.5,21.5))
point_fixed = brass(extrude2d([(12,-25),(17.2,-25),(17.2,-16),(13,-16)],12,20))
point_pivot = brass(cyl(3.2,9,z0=12,segs=28) | move(26,6.5,0))
point_moving = brass(tube([(26,6.5,17),(20,6.5,17),(15,4,17),(15,0,17),
  (16,-8,17),(22,-15,17),(22,-19,17)],r=1.9))
point_pad = metal(cyl(3.35,1.6,z0=-.8,segs=28) | rot(0,90,0))
moving_pad = point_pad
point_heel = black(box(4,9,5,at=(2+11.4*cos(pi/12),0,17)))
rotor_hub = red(revolve([(7,23),(11,23),(12,26),(12,35),(11,39),(0,39),(0,34),(7,34),(7,23)],segs=56)
  | add(extrude2d([(2,-6),(27,-7),(33,-5),(33,5),(27,7),(2,6)],34,39)))
rotor_tip = brass(extrude2d([(-4,-3),(27,-3),(33,-4),(35,-4),(35,4),(33,4),(27,3),(-4,3)],
  39,41))
# Section through the near wall of a 25D4 side-entry cap. Each horizontal
# cable channel ends at its own contact. The highest feeds the carbon brush.
cap = black(revolve([(36,11),(40,11),(41,14),(39,44),(36,51),(29,56),(14,59),(0,59),
  (0,51),(19,49),(31,46),(35,42),(36,14),(36,11)],segs=80)
  | cut(box(89,65,66,at=(0,-27,45))))
def channel(y,z,x) = black(pipe(6.9,4,48-x,z0=x,segs=36) | rot(0,90,0) | move(0,y,z))
cap_sockets = channel(25,49,24) | add(channel(-25,49,24))
  | add(channel(12,60,-28)) | add(channel(-12,60,-28)) | add(channel(0,67,-4))
  | add(black(box(33,26,6,at=(12,0,59)) | bevel(all,2)))
  | add(black(tube([(33,-25,50),(33,-17,51),(32,9,51)],r=5.8)))
carbon_brush = iron(cyl(4.4,27,z0=41,segs=28))
cap_terminal = brass(cyl(3.5,12,z0=36,segs=32))
def rear_contact(s) = brass(tube([(-28,s*28,45),(-28,s*28,51),(-28,s*22,56),
  (-28,s*16,60),(-28,s*12,60)],r=3))
cap_links = rear_contact(1) | add(rear_contact(-1))
rotor_flash = ivory(tube([(34,0,40),(36,0.8,41),(36,-.8,41),(38,0,40)],r=1.25))
# Coil and bracket on the engine face of the bulkhead.
coil_clip = metal(pipe(29,26.9,14,z0=15,segs=56) | cut(box(44,70,24,at=(22,0,22)))
  | add(box(5,45,14,at=(-31,0,22))) | add(box(7,20,14,at=(-28,0,22))))
ht_bridge = rubber(tube([(14,-220,77),(14,-220,97),(24,-220,108),(48,-219,109),
 (75,-215,96),(81,-206,60),(80,-194,8),(77,-169,-16),(71,-137,-29),
 (65,-118,-35),(56,-113,-38),(0,-113,-38)],r=3.9))
spark_arc = brass(tube([(0,0,0),(-3,-1,-5),(2,1,-7),(-1,2,-12)],r=2.1))
"""

DIST = (0, -113, -105)
COIL = (14, -220, -3)
PLUGS = (144, -48, -144, 48)
LEADS = []
for i, x in enumerate(PLUGS):
    SOURCE += f"arc_{i} = spark_arc\n"
    # Viewed from above, successive rotor positions feed cylinders 1,3,4,2.
    y, z = ((25, 49), (12, 60), (-12, 60), (-25, 49))[i]
    entry = [(25 if z == 49 else -27, y, z), (52, y, z)]
    rise = 70 + 8 * i
    # Separate the two crossing runs at No. 2. The long rear lead
    # passes above the plug while the short lead bends towards the wing.
    bends = (
        [(82, 25, 136), (107, 25, 158), (144, 1, 164)],
        [(58, 12, 165), (15, 12, 185), (-48, 1, 167)],
        [(49, -12, 148), (-29, -12, 170), (-144, 1, 170)],
        [(75, -42, 129), (55, -42, 147), (48, -25, 172)],
    )
    path = [
        *entry, (rise - 8, y, z + 3), (rise, y, z + 15),
        (rise, y, 109 + i * 7), *bends[i], (x, 17, 147),
    ]
    SOURCE += f"lead_{i} = rubber(tube({path},r=3.6))\n"
    LEADS.append(m(f"lead_{i}"))
    loose = [*entry, (73, y, z), (88, y, z - 4), (99, y, z - 14), (105, y, z - 34)]
    SOURCE += f"loose_{i} = rubber(tube({loose},r=3.6))\n"

PX = 1.42
EYE = (3.5, -9, 5.4)
COIL_ITEM = "Ignition coil"
CAM = "Four-bump timing cam"
POINTS = "Ignition points and condenser"
ROTOR = "Spark distributor rotor"
CAP = "Wired distributor cap"
DISTRIBUTOR = "Distributor awaiting its coil"
SYSTEM = "Ignition system"
ITEMS = {
    "Thick-wire winding": [m("primary"), m("primary_leads")],
    "Ignition coil core": [
        m("laminations"),
        *(m("lamina", at=(i, 0, 0)) for i in (-5, -3, -1, 1, 3, 5)),
    ],
    "Fine-wire winding": [m("secondary"), m("secondary_detail")],
    "Distributor weight spring": [m("advance_spring", at=(5, 0, 1), rot=(0, 66, 90))],
    "Swing-out timing weights": [
        m("drive_spindle"),
        m("distributor_body"),
        *(m("weight", rot=(0, 0, a)) for a in (0, 180)),
        m("weight_pivot", at=(10, -3, 0)),
        m("weight_pivot", at=(-10, 3, 0)),
    ],
    CAM: [m("cam", rot=(0, 0, -15))],
    POINTS: [
        m(part) for part in ("point_deck", "condenser", "point_fixed", "point_pivot", "point_moving", "point_heel")
    ]
    + [m("point_pad", at=(18, -19, 17)), m("moving_pad", at=(19.6, -19, 17))],
    ROTOR: [m(n, rot=(0, 0, 45)) for n in ("rotor_hub", "rotor_tip")],
    CAP: [m("cap"), m("cap_sockets"), m("carbon_brush"), m("cap_links"), *LEADS]
    + [m("cap_terminal", at=(x, y, 0)) for x in (-28, 28) for y in (-28, 28)],
    "Coil awaiting its thick winding": [r("Ignition coil core"), r("Fine-wire winding")],
    COIL_ITEM: [
        r("Coil awaiting its thick winding"),
        r("Thick-wire winding"),
        m("coil_can"),
        m("coil_clip"),
        m("coil_cap"),
        m("coil_tower"),
        m("terminal", at=(16, 0, 0)),
        m("terminal", at=(-16, 0, 0)),
    ],
    "Advance weights awaiting their cam": [
        r("Swing-out timing weights"),
        r("Distributor weight spring"),
        r("Distributor weight spring", rot=(0, 0, 180)),
    ],
    "Distributor cam without points": [r("Advance weights awaiting their cam"), r(CAM)],
    "Distributor awaiting its rotor": [r("Distributor cam without points"), r(POINTS)],
    "Uncapped distributor": [r("Distributor awaiting its rotor"), r(ROTOR)],
    DISTRIBUTOR: [r("Uncapped distributor"), r(CAP)],
    SYSTEM: [r(DISTRIBUTOR, at=DIST), r(COIL_ITEM, at=COIL), m("ht_bridge"), m("rotor_flash", at=DIST, rot=(0, 0, 45))]
    + [m(f"arc_{i}", at=(x, -96, 41)) for i, x in enumerate(PLUGS)],
}
ITEMS["_Loose cap"] = [p for p in ITEMS[CAP] if p not in LEADS] + [m(f"loose_{i}") for i in range(4)]
ITEMS["_Loose distributor"] = [r("Uncapped distributor"), r("_Loose cap")]
ITEMS["_Loose ignition"] = [r("_Loose distributor", at=DIST), r(COIL_ITEM, at=COIL), m("ht_bridge")]
DISPLAY = {CAP: "_Loose cap", DISTRIBUTOR: "_Loose distributor"}
SCALE = {CAP: 1.06, DISTRIBUTOR: 1.06, SYSTEM: 1.06}
PX = 1.06
# Look down into the open distributor so the condenser clears the points.
VIEWS = dict.fromkeys(
    ("Swing-out timing weights", "Advance weights awaiting their cam", CAM,
     "Distributor cam without points", POINTS, "Distributor awaiting its rotor",
     ROTOR, "Uncapped distributor", CAP, DISTRIBUTOR, SYSTEM),
    (3.5, -9, 11),
)
# Look along the section under the cable sockets once the lid goes on.
VIEWS.update(dict.fromkeys((CAP, DISTRIBUTOR, SYSTEM), (7, -9, 4)))
REWARDS = {"Distributor awaiting its rotor": 2.4, SYSTEM: 3.2}
HIGHLIGHTS = {
    "Advance weights awaiting their cam": ["Distributor weight spring"],
    "Distributor cam without points": [CAM],
    "Uncapped distributor": [ROTOR],
}


def pose_part(reward, name, t, pose):
    if name == "weight" and t is not None:
        return turn("Z", 360 * t) @ pose @ turn("Z", -23 * sin(tau * t) ** 2, (10, -3, 0))
    return pose


def breaker_angle(angle):
    # Each lobe reaches the flat heel 15 degrees before its peak. Solve the
    # arm angle that keeps the lobe tip on the heel through the 30° opening.
    phase = angle % 90
    if not 0 < phase < 30:
        return 0
    a = radians(phase - 15)
    x = 26 - 11.4 * cos(a)
    y = 6.5 - 11.4 * sin(a)
    reach = 26 - 11.4 * cos(radians(15))
    return degrees(atan2(y, x) - acos(reach / hypot(x, y)))


def motion(reward, name, t):
    shaft = 360 * t
    angle = shaft + 8 * sin(tau * t) ** 2
    if name in ("weight_pivot", "drive_spindle", "Distributor weight spring"):
        return turn("Z", shaft)
    if name in (CAM, ROTOR):
        return turn("Z", angle)
    if name in ("point_moving", "point_heel", "moving_pad"):
        return turn("Z", breaker_angle(angle), pivot=(26, 6.5, 17))
    if name.startswith("arc_"):
        i = int(name[-1])
        size = 1 if (angle - 90 * i) % 360 < 24 else 0.001
        return stretch((size,) * 3, pivot=(PLUGS[i], -96, 41))
    if name == "rotor_flash":
        relative = angle % 90
        pivot = (DIST[0] + 25.46, DIST[1] + 25.46, DIST[2] + 41)
        return turn("Z", angle, pivot=DIST) @ stretch(
            (1, 1, 1) if relative < 14 else (0.05, 0.05, 0.05), pivot=pivot
        )


SCALE.update({"Distributor weight spring": 2.6, "Four-bump timing cam": 2.55})
