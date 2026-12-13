from math import sin, tau

from later.workshop import m, r, slide, stretch, turn

SOURCE = """
# Fixed-needle SU HS4 with the dashpot and float bowl facing the inspection window.
needle = brass(revolve([(0,-20),(0.45,-20),(0.68,-18),(1.30,4),(1.56,14),
  (2.85,15),(2.85,21),(0,21)],segs=48))
piston = alloy(revolve([(0,14.5),(16.1,14.5),(17.8,17),(17.8,38),(27.7,38),
  (28.3,39),(28.3,46),(16.8,46),(8.8,48),(8.8,75),(5.6,75),(5.6,48),
  (0,48)],segs=72) | cut(cyl(2.86,7,z0=14.2,segs=36)))
_HS_horizontal = revolve([(19.1,-46),(32,-46),(33,-42),(31,-36),(26,-33),
  (24,33),(32,36),(33,41),(32,45),(19.1,45),(19.1,-46)],segs=76) | rot(90,0,0)
_HS_tower = pipe(31,18,30,z0=3,segs=72)
_HS_carb = _HS_horizontal | add(_HS_tower)
  | cut(cyl(19.1,107,segs=72,z0=-53.5) | rot(90,0,0))
  | cut(box(55,50,52,at=(19,-14,34)))
  | cut(box(42,48,38,at=(21,-15,8)))
_HS_flange_bolt = cyl(4.4,15,segs=28,z0=-7.5) | rot(90,0,0)
body = alloy(_HS_carb | cut(_HS_flange_bolt,at=(-25,-42,0)) | cut(_HS_flange_bolt,at=(-25,42,0)))
throttle_plate = brass(cyl(18.85,1.55,z0=-0.775,segs=64) | rot(90,0,0))
throttle_spindle = metal(cyl(2.8,71,z0=-35.5,segs=32) | rot(0,90,0))
throttle_screw = brass(cyl(3.3,2,z0=-1,segs=6) | rot(90,0,0))
throttle_arm = metal(extrude2d([(0,-5),(21,-8),(26,-4),(26,2),(2,5),(-5,2)],-2,2,
  holes=[[(21+2*cos(i*pi/12),-2+2*sin(i*pi/12)) for i in range(24)]])
  | rot(0,90,0))
_bowl = revolve([(0,-30),(26,-30),(30,-28),(31,-24),(31,18),(33,19),(33,24),
  (29,24),(28,19),(27,-22),(25,-25),(0,-25)],segs=72)
bowl = alloy(_bowl | cut(box(40,38,46,at=(6,-20,5))))
bowl_boss = metal(box(25,14,14))
lid = alloy(revolve([(0,23),(33,23),(34,25),(34,28),(29,28),(27,31),
  (13,31),(11,34),(0,34)],segs=72)
 | cut(box(23,39,17,at=(4,-16,28))))
float_boss = metal(box(21,9,9,at=(5,4,18)))
float_pin = metal(cyl(2.1,28,z0=-14,segs=32) | rot(0,90,0) | move(4,4,15))
float_hinge = brass(tube([(4,4,15),(4,10,14),(4,12,8),(4,9,1),(4,2,-5)],r=2.7))
float_bob = brass(revolve([(0,-20),(15,-20),(20,-17),(21,-10),(20,-4),
  (15,1),(0,1)],segs=68))
float_seat = brass(pipe(7.5,2.5,12,z0=14,segs=6) | cut(box(18,10,15,at=(0,-5,20))))
float_needle = metal(revolve([(0,28),(2.1,24),(2.1,16),(3.3,15),(3.3,13),(0,13)],segs=32))
jet = brass(revolve([(1.7,-32),(7,-32),(7,-27),(5.25,-25),(5.25,-1),
  (3.7,1),(1.7,1),(1.7,-32)],segs=56))
jet_feed = black(tube([(61,-6,-27),(61,-10,-37),(49,-12,-43),(31,-9,-46),
  (14,-4,-45),(5,0,-40),(0,0,-30)],r=3.5))
bridge = alloy(extrude2d([(-18,-26),(18,-26),(16,-14),(8,-4),(-8,-4),(-16,-14)],-7,7,
  holes=[]) | rot(90,0,0) | cut(cyl(5.35,29,z0=-30,segs=44)))
dashpot = alloy(revolve([(28,29),(35,29),(35,35),(32,38),(31,57),(29,66),(25,72),
  (15,80),(11,81),(10,92),(8,92),(8,78),(14,76),(21,69),(27,57),(28,35),(28,29)],segs=84)
  | cut(box(58,59,79,at=(12,-24,61))))
damper_cap = black(revolve([(0,91),(10,91),(10,93),(14,93),(14,98),(12,100),(0,100)],segs=32))
damper = metal(revolve([(0,43),(4.8,43),(5,44),(5,49),(2.5,50),(2.5,94),(0,94)],segs=48))
_manifold_branch = [(0,-142,32),(0,-126,32),(0,-109,32),(0,-80,32)]
branch = iron(tube(_manifold_branch,r=24) | cut(tube([(0,-147,32),(0,-127,32),(0,-110,32),(0,-73,32)],r=18.5)))
flange = metal(pipe(30,19.2,6,z0=-3,segs=64) | rot(90,0,0))
balance = iron(tube([(-96,-111,29),(-65,-112,32),(0,-113,34),(65,-112,32),(96,-111,29)],r=8.6))
link_support = metal(tube([(0,-141,52),(0,-151,44),(0,-155,32)],r=4))
linkage = metal(tube([(-131,-155,32),(-62,-155,32),(0,-155,32),(130,-155,32)],r=2.9))
# Bow each hose outboard of its suction chamber, then into the central tee.
_rear_feed = tube([(-157,-191,70),(-157,-191,80),(-157,-196,91),(-153,-208,97),
  (-142,-222,98),(-126,-228,98),(-87,-228,98),(-55,-217,98),(-32,-217,98)],r=5)
_front_feed = tube([(-12,-217,98),(32,-217,98),(75,-228,98),(126,-228,98),
  (142,-222,98),(153,-208,97),(157,-196,91),(157,-191,80),(157,-191,70)],r=5)
fuel_spur = rubber(_rear_feed | add(_front_feed) | add(tube([(-34,-217,98),(-10,-217,98)],r=5)))
rear_feed = rubber(_rear_feed)
front_feed = rubber(_front_feed)
float_feed_nozzle = brass(pipe(4.2,1.6,12,z0=27,segs=32))
_air = blue(sphere(2.5,segs=18) | scale(1,2,1))
_spray = brass(sphere(1.7,segs=18))
float_fuel = brass(cyl(24.5,7,z0=-23,segs=60) | cut(box(32,30,10,at=(6,-15,-20))))
"""

# Flow appears only on the running carburettor benches.
FLOW = []
for prefix, count in (("air", 5), ("spray", 3)):
    for i in range(count):
        SOURCE += f"{prefix}_{i} = _{prefix}\n"
        FLOW.append(m(f"{prefix}_{i}"))

PX = 1.25
EYE = (5, -8, 5)
FLOAT = (61, -6, 0)
THROTTLE = (0, 30, 0)
CARB_STATIONS = ((-96, -185, 32), (96, -185, 32))
INTAKE = "Twin-branch inlet pipes"
BODY = "Carburettor body and throttle"
METER = "Metering piston"
FLOAT_VALVE = "Float-operated fuel valve"
CARB = "Complete SU carburettor"
UNFED = "Unfed carburettors"
TWINS = "Twin SU carburettors"
ITEMS = {
    "Tapered fuel needle": [m("needle")],
    "Carburettor piston": [m("piston")],
    "Hinged float and lid": [
        m(part, at=FLOAT)
        for part in ("lid", "float_boss", "float_pin", "float_hinge", "float_bob", "float_feed_nozzle")
    ],
    "Float valve needle and seat": [m("float_seat", at=FLOAT), m("float_needle", at=FLOAT)],
    BODY: [
        m("body"),
        m("bridge"),
        m("bowl", at=FLOAT),
        m("bowl_boss", at=(38, -6, -9)),
        m("throttle_plate", at=THROTTLE, rot=(23, 0, 0)),
        m("throttle_spindle", at=THROTTLE),
        m("throttle_screw", at=(-7, 28, 0)),
        m("throttle_screw", at=(7, 28, 0)),
        m("throttle_arm", at=(34, 30, 0)),
    ],
    "Fuel jet": [m("jet"), m("jet_feed")],
    "Dome and oil damper": [m("dashpot"), m("damper_cap"), m("damper")],
    INTAKE: [m("balance"), m("linkage")]
    + [m("link_support", at=(x, 0, 0)) for x in (-96, 96)]
    + [m("branch", at=(x, 0, 0)) for x in (-96, 96)]
    + [m("flange", at=(x, y, 32)) for x in (-96, 96) for y in (-142, -80)],
    METER: [r("Carburettor piston"), r("Tapered fuel needle")],
    FLOAT_VALVE: [r("Hinged float and lid"), r("Float valve needle and seat")],
    "Carburettor with open float bowl": [r(BODY), r("Fuel jet")],
    "Carburettor awaiting its jet": [r(BODY), r(FLOAT_VALVE), m("float_fuel", at=FLOAT)],
    "Carburettor awaiting its piston": [r("Carburettor awaiting its jet"), r("Fuel jet")],
    "Open-topped carburettor": [r("Carburettor awaiting its piston"), r(METER)],
    CARB: [r("Open-topped carburettor"), r("Dome and oil damper")],
    "Inlet with one empty mount": [r(INTAKE), r("_Rear carb", at=CARB_STATIONS[0])],
    "_Rear carb": [r(CARB)],
    "_Second carb": [r(CARB)],
    "_Pair": [r("Inlet with one empty mount"), r("_Second carb", at=CARB_STATIONS[1])],
    UNFED: [r("_Pair"), m("fuel_spur")],
    "_Feed branches": [r("_Pair"), m("rear_feed"), m("front_feed")],
    TWINS: [r("_Feed branches"), r("06:Fuel supply"), r("_Union")],
}
SCALE = {INTAKE: 0.86, "Inlet with one empty mount": 0.86, UNFED: 0.86, TWINS: 0.86}
REWARDS = {CARB: 2.8, TWINS: 3.2}
HIGHLIGHTS = {
    FLOAT_VALVE: ["Float valve needle and seat"],
    METER: ["Tapered fuel needle"],
    "Carburettor with open float bowl": ["Fuel jet"],
    "Carburettor awaiting its jet": [FLOAT_VALVE],
    "Carburettor awaiting its piston": ["Fuel jet"],
    "Open-topped carburettor": [METER],
}


def fit_pose(name, pose):
    # The HS4 pair is handed. Keep each body centred on its manifold flange.
    return pose @ stretch((-1, 1, 1)) if name == "_Rear carb" else pose


def motion(reward, name, t):
    intake = (1 - sin(tau * (t + 0.25))) / 2
    damped = (1 - sin(tau * (t + 0.15))) / 2
    if name == METER:
        return slide((0, 0, 11 * damped))
    if name in ("throttle_plate", "throttle_spindle", "throttle_arm", "throttle_screw"):
        return turn("X", 44 * intake, pivot=THROTTLE)
    if name in ("float_hinge", "float_bob"):
        return turn("X", 5 * intake, pivot=(65, -2, 15))
    if name == "float_needle":
        return slide((0, 0, 1.7 * intake))
    if name == "float_fuel":
        return slide((0, 0, 3 * intake))
    if name.startswith(("air_", "spray_")):
        air = name.startswith("air_")
        phase = (t * 2 + int(name[-1]) / (5 if air else 3)) % 1
        size = max(.001, min(1, phase * 8, (1 - phase) * 8))
        if air:
            point = (6, -45 + 78 * phase, 4 + 3 * intake)
        else:
            point = (3, 22 * phase, 1 + 8 * phase)
            size *= .45 + .55 * intake
        return slide(point) @ stretch((size,) * 3)


# Follow the delivery end at carburettor scale. The full fuel system remains
# in TWINS for the installation in the car.
SOURCE += """
delivery_end = copper(tube([(-22,-250,36),(-22,-250,54),(-22,-250,87)],r=5))
hose_elbow = rubber(tube([(-22,-250,78),(-22,-250,88),(-22,-247,95),(-22,-240,98),
  (-22,-230,98)],r=7))
hose_nut = brass(pipe(12,5,13,z0=64,segs=6) | move(-22,-250,0))
hose_clip = metal(pipe(9,6,8,z0=-4,segs=32) | rot(90,0,0) | move(-22,-235,98))
hose_tee = brass((cyl(9,24,z0=-12,segs=32) | rot(0,90,0))
  | add(cyl(8,15,z0=0,segs=32) | rot(90,0,0))
  | cut(cyl(5,28,z0=-14,segs=32) | rot(0,90,0))
  | cut(cyl(5,18,z0=0,segs=32) | rot(90,0,0)) | move(-22,-217,98))
"""
# Split the continuous bench hose at the union during fitting.
ITEMS["_Union"] = [m("hose_elbow"), m("hose_clip"), m("hose_nut"), m("hose_tee")]
ITEMS["_Feed"] = [m("delivery_end"), r("_Union")]
SCALE["06:Fuel supply"] = 0.86
ITEMS["_Fed pair"] = [r("_Feed branches"), r("_Feed")]
ITEMS["_Flow"] = FLOW
ITEMS["_Running carb"] = [r(CARB), r("_Flow")]
ITEMS["_Running pair"] = [r("_Fed pair"), *(r("_Flow", at=station) for station in CARB_STATIONS)]
DISPLAY = {"06:Fuel supply": "_Feed", CARB: "_Running carb", TWINS: "_Running pair"}
SCALE["Float valve needle and seat"] = 2.65
