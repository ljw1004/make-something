from math import cos, sin, tau

from later.ch09 import AXIS, CLUTCH_FACE_X, CRANK_CENTER, circle, tooth_profile
from later.workshop import m, r, slide, stretch, turn

SOURCE = (
    f"""
disc_splines = metal(extrude2d({circle(28, 72)},-5,22,holes=[{tooth_profile(22, 9.8, 12)}]))
"""
    + """
def tangential_spring() = tube([(8.2*cos(t*pi/12),8.2*sin(t*pi/12),-16+32*t/144)
  for t in range(145)],r=1.8)
cushion = metal(tangential_spring() | rot(90,0,0) | move(39,0,0))
def window(i) = box(19,38,12,at=(39,0,2)) | rot(0,0,i*60)
hub_plate = iron(pipe(59,19,6,z0=-1,segs=84)
  | cut(window(0)) | cut(window(1)) | cut(window(2)) | cut(window(3)) | cut(window(4)) | cut(window(5)))
def sector_cut(p) = p | cut(box(112,137,92,at=(45,-62,14)))
disc_carrier = metal(pipe(107,52,2.4,z0=-1.2,segs=96))
def lining_blank() = pipe(107.5,77,3.4,z0=0,segs=96)
friction_lining = rubber(lining_blank() | cut(box(31,4,5,at=(92,0,2)))
  | cut(box(31,4,5,at=(92,0,2)) | rot(0,0,90))
  | cut(box(31,4,5,at=(92,0,2)) | rot(0,0,180))
  | cut(box(31,4,5,at=(92,0,2)) | rot(0,0,270)))
rivets = metal(cyl(2.4,7,z0=-3.5,segs=24))
pressure_ring = iron(sector_cut(revolve([(72,5.3),(105,5.3),(106,7),(106,16),
  (101,19),(94,18),(91,21),(87,21),(87,16),(72,16),(72,5.3)],segs=96)))
pressure_face = metal(sector_cut(pipe(103.7,73,1.2,z0=4.7,segs=96)))
retainer = blue(sector_cut(pipe(85,79,2.8,z0=18,segs=88)))
diaphragm_outer = metal(sector_cut(revolve([(49,24),(91,18),(92,20),(50,27),(49,24)],segs=96)))
finger = metal(loft([(0,[(-6.7,22),(-4.8,10),(4.8,10),(6.7,22),(6.8,51),(-6.8,51)]),
  (2.6,[(-6.7,22),(-4.8,10),(4.8,10),(6.7,22),(6.8,51),(-6.8,51)])]))
_cover = revolve([(37,36),(62,36),(88,35),(102,30),(111,17),(114,3),(123,3),(123,0),
  (111,0),(108,16),(99,27),(87,31),(63,32),(37,32),(37,36)],segs=96)
def flange_hole(i) = cyl(4.7,12,z0=-5,segs=32,at=(117*cos(i*pi/3),117*sin(i*pi/3),0))
cover = alloy(sector_cut(_cover | cut(flange_hole(0)) | cut(flange_hole(1))
  | cut(flange_hole(2)) | cut(flange_hole(3)) | cut(flange_hole(4)) | cut(flange_hole(5))))
release_bearing = rubber(revolve([(18,34),(32,34),(33,35),(33,44),(29,48),(19,48),(18,46),(18,34)],segs=72))
bearing_mount = metal(pipe(36,21,4,z0=43,segs=72))
_fork_outline = [(-53,29),(-39,21),(-26,16),(-17,15),(-12,21),(-24,29),(-34,44),
  (-28,56),(-17,64),(-12,71),(-20,76),(-30,70),(-44,58),(-59,55),(-167,55),
  (-179,50),(-177,42),(-58,40)]
# The slave pushes rearward, so the carbon bearing goes toward the flywheel.
thrust_pad = metal(pipe(31,18,8,z0=26,segs=72))
release_fork = iron(extrude2d(_fork_outline,-4,4) | rot(90,0,0) | rot(0,0,98))
pivot_pin = metal(cyl(5,32,z0=-16,segs=32) | add(cyl(8,4,z0=15,segs=6)))
# A slice of the near bell wall remains at the slave mounting flange.
# The fork swings through the window between its two pivot lugs.
bell_slice = alloy(revolve([(136,0),(157,0),(159,-7),(157,-16),(150,-17),(144,-29),
  (130,-89),(100,-148),(87,-176),(77,-161),(90,-138),(119,-83),(133,-26),(136,-12),
  (136,0)],segs=100) | rot(0,90,0) | move(-277,0,-251)
  | intersect(box(136,95,72,at=(-345,-132,-230)))
  | cut(box(37,89,25,at=(-331,-139,-231)))
  | cut(box(75,99,42,at=(-372,-132,-211)))
  | cut(box(43,99,77,at=(-409,-132,-247))))
fork_bracket = alloy(tube([(-326,-47,-233),(-349,-47,-233),(-366,-81,-231),
  (-378,-123,-230)],r=6) | add(tube([(-326,-47,-255),(-349,-47,-255),(-349,-47,-233)],r=6)))
slave_mount = alloy(box(24,23,32,at=(-291,-155,-227)) | bevel(vertical,3,segs=3))
mount_bolt = metal(cyl(5,7,z0=-3,segs=6))
slave = alloy(revolve([(5,-23),(15,-23),(17,-20),(17,19),(14,24),(8,27),
  (6,27),(5,-23)],segs=56) | cut(box(32,31,40,at=(3,-10,2))))
slave_piston = brass(cyl(11.8,11,z0=-4,segs=48) | add(cyl(4.5,31,z0=6,segs=36)))
master = iron(pipe(12,8.1,68,z0=-34,segs=56) | cut(box(26,27,67,at=(7,-6,0))))
master_piston = metal(cyl(7.8,15,z0=-8,segs=48) | add(cyl(4,29,z0=6,segs=36)))
reservoir = alloy(box(49,44,32) | add(cyl(18,7,z0=15,segs=48))
  | add(pipe(6,3,13,z0=-27,segs=36)))
reservoir_cap = black(cyl(19,7,z0=0,segs=28))
pedal_lever = iron(tube([(-337,-280,-54),(-353,-280,-81),(-382,-280,-118),
  (-412,-280,-179),(-417,-280,-237)],r=7.5))
pedal_pad = rubber(box(24,51,50,at=(-416,-280,-232)))
pedal_pivot = metal(cyl(6,37,z0=-18.5,segs=40) | rot(90,0,0) | move(-337,-280,-54))
clutch_line = copper(tube([(-294,-280,-81),(-273,-273,-94),(-260,-260,-134),
  (-258,-230,-190),(-261,-201,-221),(-269,-171,-227)],r=3.8))
"""
)

for angle in range(0, 360, 20):
    SOURCE += f"finger_{angle} = finger | rot(0,0,{angle})\n"
for angle in range(0, 360, 60):
    SOURCE += f"cushion_{angle} = cushion | rot(0,0,{angle})\n"

CLUTCH_CENTER = (CLUTCH_FACE_X - 1.4, 0, -251)
FORK_CENTER = (CLUTCH_CENTER[0], 0, -251)
MASTER_POS = (-313, -280, -81)
SLAVE_POS = (-289, -171, -227)
PX = 0.84
EYE = (-7, -8, 4.5)
HUB = "Clutch disc hub"
SPRING = "Clutch cushion spring"
LINING = "Clutch friction disc"
DISC = "Clutch disc"
DIAPHRAGM = "Clutch diaphragm spring"
PLATE = "Clutch pressure plate"
COVER = "Clutch cover"
PRESSURE = "Clutch pressure assembly"
RELEASE = "Release fork and bearing"
HYDRAULICS = "Clutch pedal and cylinders"
PEDAL = "Pedal-operated release fork"
ENGINE = "Engine"


def clutch(part, z=0):
    # Turn the Z-axis source so its working face points down the transmission.
    x, y, cz = CLUTCH_CENTER
    return m(part, at=(x - z, y, cz), rot=AXIS)


ITEMS = {
    HUB: [clutch("disc_splines"), clutch("hub_plate")],
    SPRING: [clutch("cushion")],
    LINING: [clutch("disc_carrier"), clutch("friction_lining", 1.25), clutch("friction_lining", -4.6)]
    + [
        m(
            "rivets",
            at=(CLUTCH_CENTER[0], 91 * cos(tau * i / 12), -251 + 91 * sin(tau * i / 12)),
            rot=AXIS,
        )
        for i in range(12)
    ],
    DIAPHRAGM: [clutch("diaphragm_outer"), clutch("thrust_pad")]
    + [clutch(f"finger_{angle}", 24) for angle in range(0, 360, 20) if angle not in (220, 240, 260)],
    PLATE: [clutch("pressure_ring"), clutch("pressure_face"), clutch("retainer")],
    COVER: [clutch("cover")],
    RELEASE: [
        clutch("release_bearing"),
        clutch("bearing_mount"),
        clutch("release_fork"),
    ],
    HYDRAULICS: [
        m("bell_slice"),
        m("fork_bracket"),
        m("pivot_pin", at=(-326, -47, -244)),
        m("slave_mount"),
        m("mount_bolt", at=(-292, -161, -211)),
        m("slave", at=SLAVE_POS, rot=AXIS),
        m("slave_piston", at=SLAVE_POS, rot=AXIS),
        m("master", at=MASTER_POS, rot=(0, 90, 0)),
        m("master_piston", at=MASTER_POS, rot=(0, -90, 0)),
        m("reservoir", at=(-311, -280, -45)),
        m("reservoir_cap", at=(-311, -280, -26)),
        m("pedal_lever"),
        m("pedal_pad"),
        m("pedal_pivot"),
        m("clutch_line"),
    ],
    "Hub awaiting its friction disc": [r(HUB)] + [clutch(f"cushion_{a}") for a in range(0, 360, 60)],
    DISC: [r("Hub awaiting its friction disc"), r(LINING)],
    "Pressure plate awaiting its cover": [r(PLATE), r(DIAPHRAGM)],
    PRESSURE: [r("Pressure plate awaiting its cover"), r(COVER)],
    "Unclamped clutch disc": [
        r("05:Engine"),
        r("09:Toothed flywheel"),
        r("09:Battery-powered starter"),
        r(DISC),
    ],
    "Clutch without a release fork": [r("Unclamped clutch disc"), r(PRESSURE)],
    PEDAL: [r(HYDRAULICS), r(RELEASE)],
    ENGINE: [r("Clutch without a release fork"), r(PEDAL)],
}
SCALE = {
    RELEASE: 0.65,
    HYDRAULICS: 0.65,
    PEDAL: 0.65,
    "Unclamped clutch disc": 0.355,
    "Clutch without a release fork": 0.355,
    ENGINE: 0.355,
}
VIEWS = dict.fromkeys((RELEASE, HYDRAULICS, PEDAL), (-10, -5, 8))
HIGHLIGHTS = {
    "Hub awaiting its friction disc": [f"cushion_{a}" for a in range(0, 360, 60)],
    "Unclamped clutch disc": [DISC],
    "Clutch without a release fork": [PRESSURE],
}
REWARDS = {PEDAL: 3.0, ENGINE: 4.0}


def motion(reward, name, t):
    press = (1 - cos(tau * t)) / 2
    if name in ("pedal_lever", "pedal_pad"):
        return turn("Y", -12 * press, pivot=(-337, -280, -54))
    if name == "master_piston":
        return slide((7 * press, 0, 0))
    if name == "slave_piston":
        return slide((-13 * press, 0, 0))
    if name == RELEASE:
        return turn("Z", -6 * press, pivot=(-326, -47, -244))
    spin = turn("X", -720 * t, pivot=CRANK_CENTER)
    if name == "09:Toothed flywheel":
        return spin
    if name == PLATE:
        return slide((-4 * press, 0, 0)) @ spin
    if name == DIAPHRAGM:
        return spin @ stretch((1 - 0.37 * press, 1, 1), pivot=(-299, 0, -251))
    if name == DISC:
        return turn("X", -720 * (t - sin(tau * t) / (4 * tau)), pivot=CRANK_CENTER)


SCALE["Clutch cushion spring"] = 1.75
