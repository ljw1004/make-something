import itertools
from math import sin, tau

from later.workshop import m, r, slide, stretch, turn

SOURCE = """
# Sectioned SU rear pump. Working axis is Z. The section opens toward -Y.
def pump_alloy(s) = s | smooth(35) | mat("zinc_pump_casting",color=(0.44,0.47,0.46),metallic=0.68,roughness=0.48)
def steel(s) = s | smooth(32) | mat("valve_plate_steel",color=(0.61,0.63,0.59),metallic=0.78,roughness=0.33)
def pump_brass(s) = s | smooth(35) | mat("turned_z_brass",color=(0.63,0.46,0.18),metallic=0.78,roughness=0.38)
def pump_rubber(s) = s | mat("rubber_diaphragm",color=(0.105,0.113,0.112),roughness=0.73)
def pump_black(s) = s | mat("black_phenolic",color=(0.077,0.090,0.085),roughness=0.51)
def pump_copper(s) = s | smooth(32) | mat("shellac_copper_wire",color=(0.62,0.25,0.105),metallic=0.70,roughness=0.41)
def pump_section(s) = s | cut(box(118,120,160,at=(0,-64,28)))
def bolt(i, r, z) = cyl(3.3,10,z0=z,segs=18,at=(r*cos(i*pi/3),r*sin(i*pi/3),0))
def star(s,r) = s | cut(bolt(0,r,-6)) | cut(bolt(1,r,-6)) | cut(bolt(2,r,-6)) | cut(bolt(3,r,-6)) | cut(bolt(4,r,-6)) | cut(bolt(5,r,-6))
_cup = revolve([(0,-31),(30,-31),(37,-29),(41,-20),(41,-8),(47,-5),(47,0),
  (38.5,0),(38.5,-6),(35,-10),(35,-21),(31,-24),(0,-24)],segs=80)
_neck = pipe(10,5.4,25,z0=36,segs=42) | rot(0,90,0) | move(0,0,-17)
pump_chamber = pump_alloy(pump_section(star(_cup,43)) | add(_neck) | add(_neck | mirror(x)))
union_nut = pump_brass(pipe(11,4.9,8,z0=-4,segs=6) | rot(0,90,0))
valve_seat = pump_brass(pipe(11,7,3,z0=-1.5,segs=42))
valve_stop = steel(revolve([(7,-4),(9,-4),(9,3),(8,4),(4,4),(4,3),(7,3),(7,-4)],segs=48))
_valve_disc = steel(revolve([(0,-0.6),(7.7,-0.6),(8.1,0.3),(7.6,0.8),(0,0.8)],segs=48))
inlet_disc = _valve_disc
outlet_disc = _valve_disc
diaphragm = pump_rubber(pump_section(star(revolve([(0,2),(21,2),(29,1),(34,0),(39,1),(47,0),
  (47,2.2),(39,3.2),(33,2.1),(29,3.3),(21,4.2),(0,4.2)],segs=80),43)))
hub = steel(revolve([(0,-1),(22,-1),(23,0),(23,5),(19,6),(5,6),(5,75),
  (16,75),(17,77),(17,82),(14,83),(0,83)],segs=72))
spring = steel(tube([(13*cos(i*pi/12),13*sin(i*pi/12),7+22*i/144) for i in range(145)],r=1.25))
magnet_case = pump_black(pump_section(revolve([(35,1),(46.5,1),(46.5,5),(40,8),(38.8,77),
  (37,83),(19,90),(19,85),(32,78),(34,9),(35,1)],segs=88)))
magnet = steel(pipe(16.5,5.5,51,z0=25,segs=64))
bobbin = pump_black(pump_section(pipe(29,16.4,52,z0=23,segs=64)))
copper_coil = pump_copper(pipe(27.5,20,45,z0=27,segs=80) | cut(box(35,56,49,at=(16,-27,49))))
coil_turns = pump_copper(tube([(27.6*cos(i*pi/7),27.6*sin(i*pi/7),28+i*42/252)
  for i in range(253)],r=0.58) | cut(box(34,57,46,at=(17,-28,49))))
switch_base = pump_black(box(52,19,5,at=(0,0,88)))
switch_rocker = steel(tube([(-20,0,92),(-8,0,94),(14,0,97),(23,0,95)],r=1.8))
switch_contact = pump_brass(box(9,9,3.6))

# Tank and line sit in their installed coordinates relative to the engine block.
def tank_profile(x,y,c) = [(-x+c,-y),(x-c,-y),(x,-y+c),(x,y-c),(x-c,y),(-x+c,y),(-x,y-c),(-x,-y+c)]
def tank_form(x,y,h) = loft([(-h,tank_profile(x-15,y-15,42)),(-h+15,tank_profile(x,y,39)),
  (h-14,tank_profile(x,y,39)),(h,tank_profile(x-13,y-13,42))])
_tank = tank_form(281,242,83) | cut(tank_form(275,236,77))
petrol_tank = iron(_tank | cut(box(460,250,160,at=(5,-198,57))) | move(-2028,0,-535))
tank_seam = metal(loft([(-3,tank_profile(287,249,36)),(3,tank_profile(287,249,36))])
  | cut(loft([(-5,tank_profile(278,240,36)),(5,tank_profile(278,240,36))])) | move(-2028,0,-535))
pressing_rib = iron(tube([(-178,-170,-71),(-184,-170,-79),(-145,-170,-83),(147,-170,-83),
  (184,-170,-79),(192,-170,-71)],r=5.5))
filler = iron(pipe(25.5,20,71,z0=0,segs=64) | rot(-14,12,0))
filler_lip = metal(pipe(29,19.8,8,z0=63,segs=64) | rot(-14,12,0))
strap = black(box(27,468,6))
_pickup = [(-1747,-208,-487),(-1760,-208,-487),(-1815,-208,-489),(-1840,-208,-510),
  (-1849,-208,-551),(-1855,-201,-585),(-1850,-170,-600)]
pickup = pump_brass(tube(_pickup,r=8) | cut(tube([(-1742,-208,-487),(-1760,-208,-487),
  (-1815,-208,-489),(-1840,-208,-510),(-1849,-208,-551),(-1855,-201,-585),(-1849,-165,-602)],r=5.3)))
_inlet_feed = [(-1747,-208,-487),(-1730,-208,-487),(-1715,-208,-490),(-1701,-208,-492)]
tank_link = rubber(tube(_inlet_feed,r=7.5))
_long = [(-1579,-208,-492),(-1535,-208,-492),(-1510,-215,-497),(-1420,-265,-505),
  (-1330,-271,-485),(-1120,-271,-480),(-700,-271,-480),(-352,-271,-481),
  (-286,-261,-470),(-229,-230,-421),(-192,-185,-336),(-167,-166,-194),
  (-88,-229,-64),(-34,-250,16),(-22,-250,54),(-22,-250,87)]
line = copper(tube(_long,r=4.5))
clip = metal(box(14,21,5))
_fuel_pulse = green(sphere(10,segs=16))
pulse_0 = _fuel_pulse
pulse_1 = _fuel_pulse
pulse_2 = _fuel_pulse
pulse_3 = _fuel_pulse
pulse_4 = _fuel_pulse
pulse_5 = _fuel_pulse
pulse_6 = _fuel_pulse
pulse_7 = _fuel_pulse
"""

PUMP_LOC = (-1640, -208, -475)
LINE = [
    (-1579, -208, -492),
    (-1535, -208, -492),
    (-1510, -215, -497),
    (-1420, -265, -505),
    (-1330, -271, -485),
    (-1120, -271, -480),
    (-700, -271, -480),
    (-352, -271, -481),
    (-286, -261, -470),
    (-229, -230, -421),
    (-192, -185, -336),
    (-167, -166, -194),
    (-88, -229, -64),
    (-34, -250, 16),
    (-22, -250, 54),
    (-22, -250, 87),
]
FUEL_FEED = LINE[-1]
INLET = "One-way inlet valve"
OUTLET = "One-way outlet valve"
SEAT = "Open diaphragm seat"
PUMP = "SU electric fuel pump"
FUEL = "Fuel supply"
VALVE_ROT = (0, 90, 0)
PX = 1.35
EYE = (3, -9, 3)


def fuel_point(fraction, line=LINE):
    from math import dist

    lengths = [dist(a, b) for a, b in itertools.pairwise(line)]
    distance = sum(lengths) * fraction
    for start, end, length in zip(line, line[1:], lengths):
        if distance <= length:
            fraction = distance / length
            return tuple(a + (b - a) * fraction for a, b in zip(start, end))
        distance -= length
    return line[-1]


ITEMS = {
    INLET: [
        m("valve_seat", at=(-34, 0, -17), rot=VALVE_ROT),
        m("inlet_disc", at=(-32, 0, -17), rot=VALVE_ROT),
        m("valve_stop", at=(-31, 0, -17), rot=VALVE_ROT),
    ],
    OUTLET: [
        m("valve_seat", at=(31, 0, -17), rot=VALVE_ROT),
        m("outlet_disc", at=(33, 0, -17), rot=VALVE_ROT),
        m("valve_stop", at=(34, 0, -17), rot=VALVE_ROT),
    ],
    "Fuel pump chamber": [
        m("pump_chamber"),
        m("union_nut", at=(-58, 0, -17)),
        m("union_nut", at=(58, 0, -17)),
    ],
    "Diaphragm rod and spring": [m("hub"), m("spring")],
    "Flexible pump diaphragm": [m("diaphragm")],
    "Switched electromagnet": [
        m(part)
        for part in (
            "magnet_case",
            "magnet",
            "bobbin",
            "copper_coil",
            "coil_turns",
            "switch_base",
            "switch_rocker",
        )
    ]
    + [m("switch_contact", at=(20, 0, 91)), m("switch_contact", at=(20, 0, 96))],
    "Tank pickup tube": [m("pickup")],
    "Rear petrol tank": [
        m("petrol_tank"),
        m("tank_seam"),
        m("filler", at=(-2250, 163, -453)),
        m("filler_lip", at=(-2250, 163, -453)),
    ]
    + [m("pressing_rib", at=(-2028, dy, -535)) for dy in (0, 115, 230, 345)]
    + [m("strap", at=(x, 0, -621)) for x in (-2200, -1860)],
    "Long petrol pipe": [m("line"), m("union_nut", at=(-1577, -208, -492))]
    + [
        m("clip", at=xyz)
        for xyz in ((-1320, -271, -482), (-1120, -271, -477), (-650, -271, -477), (-357, -271, -478))
    ],
    "Pump with open inlet": [r("Fuel pump chamber"), r(OUTLET)],
    "Pump with open outlet": [r("Fuel pump chamber"), r(INLET)],
    SEAT: [r("Fuel pump chamber"), r(INLET), r(OUTLET)],
    "Pump diaphragm": [r("Flexible pump diaphragm"), r("Diaphragm rod and spring")],
    "Diaphragm drive": [r("Pump diaphragm"), r("Switched electromagnet")],
    PUMP: [r(SEAT), r("Diaphragm drive")],
    "Tank with open outlet": [r("Rear petrol tank"), r("Tank pickup tube")],
    "Tank and pump": [r("Tank with open outlet"), m("tank_link"), r(PUMP, at=PUMP_LOC)],
    "Pump and delivery pipe": [r(PUMP, at=PUMP_LOC), r("Long petrol pipe")],
    FUEL: [r("Tank and pump"), r("Long petrol pipe")]
    + [m(f"pulse_{i}", at=fuel_point(i / 8)) for i in range(8)],
}
# Inspect the rigid pipe at its pump union. Keep its full run in all installed references.
BENCH_LINE = LINE[:4] + [(-1350, -270, -489)]
SOURCE += f"line_end = copper(tube({BENCH_LINE},r=6))\n"
SOURCE += f"union_end = copper(tube({LINE[:3]},r=6))\n"
SOURCE += """
outlet_sleeve = metal(pipe(9,5,24,z0=-12,segs=48) | rot(0,90,0) | move(-1562,-208,-492))
union_collar = pump_brass(pipe(12,5,12,z0=-6,segs=6) | rot(0,90,0) | move(-1548,-208,-492))
"""
ITEMS["_Outlet pipe"] = [m("line_end"), m("outlet_sleeve"), m("union_collar"), ITEMS["Long petrol pipe"][1]]
# Keep the union on the pump bench until the pair goes on the tank.
ITEMS["_Union detail"] = [m("union_end"), *ITEMS["_Outlet pipe"][1:]]
ITEMS["_Pump outlet"] = [r(PUMP, at=PUMP_LOC), r("_Union detail")]
ITEMS["_Supply at pump"] = [
    r("Tank and pump"), r("_Outlet pipe"),
    *[m(f"pulse_{i}", at=fuel_point(i / 4, BENCH_LINE)) for i in range(4)],
]
DISPLAY = {
    "Long petrol pipe": "_Union detail",
    "Pump and delivery pipe": "_Pump outlet",
    FUEL: "_Supply at pump",
}
SCALE = {
    "Rear petrol tank": 0.245,
    "Tank pickup tube": 0.51,
    "Tank with open outlet": 0.245,
    "Tank and pump": 0.245,
    FUEL: 0.245,
}
HIGHLIGHTS = {
    "Pump with open inlet": [OUTLET],
    "Pump with open outlet": [INLET],
    "Pump diaphragm": ["Diaphragm rod and spring"],
    "Tank with open outlet": ["Tank pickup tube"],
    "Tank and pump": [PUMP, "tank_link"],
    "_Pump outlet": ["_Union detail"],
}
REWARDS = {PUMP: 2.0, FUEL: 4.0}


def motion(reward, name, t):
    active = t if reward == PUMP else min(t / 0.7, 1)
    lift = (1 - sin(tau * (3 * active + 0.25))) / 2
    if reward == "_Supply at pump" and t > 0.7:
        lift = min(1, (t - 0.7) * 13) if t < 0.93 else max(0, (1 - t) / 0.07)
    if name in ("diaphragm", "hub"):
        return (
            stretch((1, 1, 1 + 1.4 * lift), pivot=(0, 0, 0))
            if name == "diaphragm"
            else slide((0, 0, 3.5 * lift))
        )
    if name == "switch_rocker":
        return turn("Y", -11 * lift, pivot=(-10, 0, 94))
    if name == "inlet_disc":
        return slide((2.0 * max(0, sin(tau * 3 * active)), 0, 0))
    if name == "outlet_disc":
        return slide((2.0 * max(0, -sin(tau * 3 * active)), 0, 0))
    if name.startswith("pulse_"):
        index = int(name.rsplit("_", 1)[-1])
        start = fuel_point(index / 4, BENCH_LINE)
        end = fuel_point((index / 4 + min(t / 0.7, 1) * 2) % 1, BENCH_LINE)
        return slide(tuple(b - a for a, b in zip(start, end)))


SCALE.update({INLET: 2.35, OUTLET: 2.35})

ALTERNATIVES = {SEAT: {"Pump with open inlet": [INLET], "Pump with open outlet": [OUTLET]}}

# Both check discs lift with the stream. Inspect the matching seats from
# their respective pipe ends, looking into the inlet and back at the outlet.
VIEWS = {INLET: (-8, -4, 4), OUTLET: (8, -4, 4)}
