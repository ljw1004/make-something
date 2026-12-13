from math import cos, pi, sin, tau

from later.workshop import m, r, slide, turn


def tooth_profile(count, root, tip, phase=0):
    """A four-land profile with narrow tips and open dedenda."""
    return [
        (
            radius * cos(tau * (index + offset) / count + phase),
            radius * sin(tau * (index + offset) / count + phase),
        )
        for index in range(count)
        for offset, radius in (
            (-0.47, root),
            (-0.34, root),
            (-0.14, tip),
            (0.14, tip),
            (0.34, root),
            (0.47, root),
        )
    ]


def circle(radius, count=72):
    return [(radius * cos(tau * i / count), radius * sin(tau * i / count)) for i in range(count)]


SOURCE = (
    f"""
# Starter and flywheel share a pitch tangent at the open rear engine plate.
flywheel_ring = metal(extrude2d({tooth_profile(114, 130.4, 134.8)},-6,6,holes=[{circle(126, 114)}]))
pinion = metal(extrude2d({tooth_profile(10, 9.8, 13.4, pi / 10)},-10,10,holes=[{circle(7.8, 40)}]))
"""
    + """
def flybolt(i) = cyl(5.02,34,z0=-16,segs=30,at=(30*cos(i*pi/3),30*sin(i*pi/3),0))
flywheel = iron(revolve([(11,-19),(40,-19),(41,-15),(73,-9),(103,-7),(126,-10),
  (128,-8),(128,8),(126,10),(122,13),(29.2,13),(24.5,8),(11,8),(11,-19)],segs=112)
  | cut(flybolt(0)) | cut(flybolt(1)) | cut(flybolt(2)) | cut(flybolt(3)) | cut(flybolt(4)) | cut(flybolt(5)))
flywheel_bolt = metal(cyl(6.7,4.4,z0=12,segs=6))
flywheel_friction_face = metal(pipe(122,39,1.8,z0=12.4,segs=112))
bendix_sleeve = iron(pipe(8.2,5.5,50,z0=-8,segs=56))
def spiral(phase) = tube([(8.1*cos(phase-i*pi/18),8.1*sin(phase-i*pi/18),-5+i*41/52)
   for i in range(53)],r=1.35)
bendix_ridges = metal(spiral(0) | add(spiral(2*pi/3)) | add(spiral(4*pi/3)))
bendix_spring = metal(tube([(10*cos(i*pi/12),10*sin(i*pi/12),34+i*14/108)
  for i in range(109)],r=.81))
bendix_stop = metal(pipe(11.8,5.4,4,z0=47,segs=56))
starter_body = black(revolve([(0,-164),(36,-164),(41,-159),(41,-87),(39,-84),
  (28,-84),(0,-84)],segs=84))
starter_front = alloy(revolve([(0,-85),(38,-85),(43,-81),(43,-72),(31,-67),
  (23,-61),(21,-51),(15,-50),(11,-46),(0,-46)],segs=80))
starter_lug = metal(pipe(10.5,4.8,8,z0=-80,segs=38))
starter_rear = metal(revolve([(0,-169),(10,-169),(10,-167),(29,-166),(33,-164),(34,-159),
  (0,-159)],segs=64))
starter_shaft = metal(cyl(5.4,110,z0=-54,segs=56))
starter_stud = brass(cyl(5.5,19,z0=0,segs=6) | rot(90,0,0) | move(0,-36,-145))
battery_case = black(loft([(-77,[(-101,-66),(101,-66),(106,-61),(106,61),(101,66),(-101,66),(-106,61),(-106,-61)]),
  (69,[(-106,-69),(106,-69),(110,-64),(110,64),(106,69),(-106,69),(-110,64),(-110,-64)])]))
battery_top = iron(box(220,139,13,at=(0,0,74)))
battery_rib = black(box(8,6,128,at=(0,-69,-3)))
cell_cap = red(revolve([(0,80),(12,80),(12,83),(14,84),(14,89),(12,90),(0,90)],segs=32))
post = brass(revolve([(0,80),(11,80),(11,82),(8.5,82),(7.5,91),(0,91)],segs=52))
plus = ivory(box(20,5,2,at=(0,0,81)) | add(box(5,20,2,at=(0,0,81))))
minus = ivory(box(20,5,2,at=(0,0,81)))
link_cable = rubber(tube([(50,50,89),(50,70,103),(51,93,107),(49,108,102),(50,124,89)],r=6.5))
link_clamp = brass(pipe(11,7.7,7,z0=84,segs=40))
switch = black(cyl(29,53,z0=-26,segs=52) | cut(box(110,60,64,at=(0,52,0))))
switch_reset = red(cyl(11,5,z0=24,segs=40))
switch_post = brass(cyl(6.5,21,z0=-3,segs=6) | rot(90,0,0))
switch_wire = rubber(tube([(-50,-44,-362),(-55,-58,-342),(-61,-68,-330),(-74,-78,-325),
  (-93,-100,-299),(-113,-126,-285),(-118,-155,-266)],r=6))
motor_wire = rubber(tube([(-118,-155,-281),(-112,-175,-286),(-104,-184,-282),
  (-112,-190,-271),(-127,-192,-259),(-110,-195,-251)],r=6))
# In the car the two boxes flank the tunnel behind the seat backs.
installed_link = rubber(tube([(-1300,-125,-261),(-1300,-105,-239),
  (-1300,102,-239),(-1300,125,-261)],r=6.5))
installed_live = rubber(tube([(-1400,-125,-261),(-1420,-157,-255),(-1420,-245,-328),
  (-1328,-262,-441),(-570,-262,-441),(-295,-226,-413),(-185,-197,-370),
  (-142,-172,-295),(-118,-155,-266)],r=6))
installed_earth = copper(tube([(-1400,125,-261),(-1427,125,-240),
  (-1455,164,-246),(-1455,241,-285)],r=5.4))
earth_eye = copper(pipe(13,5,5,z0=-2.5,segs=32) | move(-1455,241,-285))
earth_strap = copper(tube([(-50,30,-362),(-66,30,-346),(-109,27,-340),(-154,10,-328),
  (-173,-19,-295),(-178,-52,-264),(-178,-106,-251)],r=5.4))
"""
)

CRANK_CENTER = (0, 0, -251)
FLYWHEEL_CENTER = (-264, 0, -251)
CLUTCH_FACE_X = -277
REAR_FACE = -244
STARTER_CENTER = (-255, -144, -251)
BATTERY_ONE = (0, -94, -451)
BATTERY_TWO = (0, 80, -451)
AXIS = (0, -90, 0)
EYE = (-7, -8, 4.5)
PX = 0.73
RING = "Flywheel tooth ring"
FLYWHEEL = "Toothed flywheel"
MOTOR = "Starter motor"
SUPPLY = "12-volt supply"
POWERED = "Battery-powered starter"
ENGINE = "Engine"


def battery(at):
    return [m("battery_case", at=at), m("battery_top", at=at)]
    # Individual moulded cells are assembled below with the rib and post pattern.


def battery_detail(at, reverse=False):
    x, y, z = at
    sign = -1 if reverse else 1
    return [
        *battery(at),
        *(m("battery_rib", at=(x + dx, y, z)) for dx in range(-90, 91, 18)),
        *(m("cell_cap", at=(x + dx, y, z)) for dx in (-64, 0, 64)),
        m("post", at=(x + 50 * sign, y + 50 * sign, z)),
        m("post", at=(x - 50 * sign, y + 50 * sign, z)),
        m("plus", at=(x + 50 * sign, y + 29 * sign, z)),
        m("minus", at=(x - 50 * sign, y + 29 * sign, z)),
    ]


ITEMS = {
    RING: [m("flywheel_ring", at=FLYWHEEL_CENTER, rot=AXIS)],
    "Flywheel": [
        m("flywheel", at=FLYWHEEL_CENTER, rot=AXIS),
        m("flywheel_friction_face", at=FLYWHEEL_CENTER, rot=AXIS),
    ]
    + [
        m(
            "flywheel_bolt",
            at=(FLYWHEEL_CENTER[0], 30 * sin(i * pi / 3), -251 + 30 * cos(i * pi / 3)),
            rot=AXIS,
        )
        for i in range(6)
    ],
    "Spiral starter sleeve": [
        m(part, at=STARTER_CENTER, rot=AXIS)
        for part in ("bendix_sleeve", "bendix_ridges", "bendix_spring", "bendix_stop")
    ],
    "Small starter gear": [m("pinion", at=(-286, *STARTER_CENTER[1:]), rot=AXIS)],
    "Electric starter motor": [
        m(part, at=STARTER_CENTER, rot=AXIS)
        for part in ("starter_body", "starter_front", "starter_rear", "starter_shaft", "starter_stud")
    ]
    + [
        m("starter_lug", at=(STARTER_CENTER[0], STARTER_CENTER[1] + dy, STARTER_CENTER[2]), rot=AXIS)
        for dy in (-43, 43)
    ],
    "Battery with linking cable": [
        *battery_detail(BATTERY_ONE),
        m("link_cable", at=BATTERY_ONE),
        m("link_clamp", at=(50, -44, -451)),
        m("link_clamp", at=(50, 30, -451)),
    ],
    "Six-volt battery": battery_detail(BATTERY_TWO, reverse=True),
    "_Switch": [
        m("switch", at=(-118, -134, -270)),
        m("switch_reset", at=(-118, -134, -270)),
        m("switch_post", at=(-118, -146, -266)),
        m("switch_post", at=(-118, -146, -282)),
        m("motor_wire"),
    ],
    "Starter switch and cables": [r("_Switch"), m("switch_wire")],
    "_Installed starter": [
        r(MOTOR), r("_Switch"),
        *battery_detail((-1350, -175, -350)),
        *battery_detail((-1350, 175, -350), reverse=True),
        *(m("link_clamp", at=(-1300, y, -350)) for y in (-125, 125)),
        m("installed_link"), m("installed_live"), m("installed_earth"), m("earth_eye"),
    ],
    FLYWHEEL: [r("Flywheel"), r(RING)],
    "Starter pinion": [r("Small starter gear"), r("Spiral starter sleeve")],
    MOTOR: [r("Electric starter motor"), r("Starter pinion")],
    SUPPLY: [r("Battery with linking cable"), r("Six-volt battery")],
    "Starter supply leads": [r(SUPPLY), r("Starter switch and cables")],
    POWERED: [r("Starter supply leads"), r(MOTOR), m("earth_strap")],
    "Engine without a starter": [r("05:Engine"), r(FLYWHEEL)],
    ENGINE: [r("Engine without a starter"), r(POWERED)],
}
SCALE = {
    RING: 0.74,
    "Flywheel": 0.74,
    FLYWHEEL: 0.74,
    "Spiral starter sleeve": 1.8,
    "Small starter gear": 1.8,
    "Starter pinion": 1.8,
    "Electric starter motor": 0.95,
    MOTOR: 0.95,
    "Battery with linking cable": 0.66,
    "Six-volt battery": 0.66,
    SUPPLY: 0.66,
    "Starter switch and cables": 0.66,
    "Starter supply leads": 0.66,
    POWERED: 0.66,
    "Engine without a starter": 0.375,
    ENGINE: 0.375,
}
# Look across the switch. Looking down the armature stacks it over the batteries.
VIEWS = dict.fromkeys(
    ("Six-volt battery", "Battery with linking cable", SUPPLY, "Starter switch and cables",
     "Starter supply leads", POWERED, MOTOR, "Electric starter motor", "Starter pinion",
     "Small starter gear", "Spiral starter sleeve"),
    (3, -9, 6),
)
REWARDS = {MOTOR: 2.2, ENGINE: 3.8}
HIGHLIGHTS = {
    FLYWHEEL: [RING],
    "Starter supply leads": ["Starter switch and cables"],
    POWERED: [MOTOR],
    "Engine without a starter": [FLYWHEEL],
}


# Three starts, each turning 52/36 revolutions along 41 mm of the sleeve.
SLEEVE_LEAD = 41 * 36 / 52
PINION_TRAVEL = 22


def crank_cycle(t):
    # The ring keeps driving the pinion as the motor slows on release.
    return max(0, min(1, (t - 1 / 7) / (.87 - 1 / 7)))


def motion(reward, name, t):
    engage = max(0, min(1, t * 7, (0.87 - t) * 7))
    # Two turns of the 114-tooth ring drive 22.8 turns of the pinion.
    # The last fifth-turn happens while it runs free of the ring.
    drive = crank_cycle(t)
    pinion = 360 * (22.8 * drive + .2 * max(0, (t - .87) / .13))
    # The sleeve runs ahead of the inertial pinion to screw it into mesh.
    # On overrun the faster pinion winds itself back towards the stop.
    travel = PINION_TRAVEL * engage
    sleeve = pinion + 360 * travel / SLEEVE_LEAD
    if name == FLYWHEEL:
        return turn("X", -720 * drive, pivot=CRANK_CENTER)
    if name == "pinion":
        return slide((travel, 0, 0)) @ turn("X", pinion, pivot=STARTER_CENTER)
    if name in ("starter_shaft", "bendix_sleeve", "bendix_ridges", "bendix_spring", "bendix_stop"):
        return turn("X", sleeve, pivot=STARTER_CENTER)
