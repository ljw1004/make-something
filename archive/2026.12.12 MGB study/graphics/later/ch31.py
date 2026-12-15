"""Heater matrix, centrifugal blower and cable-operated demister flap."""

from math import cos, pi, sin

from later.workshop import m, r, slide, stretch, turn

SOURCE = """
def heater_dark(p) = p | smooth(34) | mat("heater wrinkle paint",
 color=(.105,.119,.126),metallic=.28,roughness=.58)
def neck() = pipe(10.5,8,23,z0=0,segs=40) | add(pipe(12,8,3,z0=17,segs=40))
heater_valve = brass(box(31,38,32,at=(0,0,0)) | bevel(all,6,segs=2)
 | add(neck() | rot(90,0,0) | move(0,-13,0))
 | add(neck() | rot(0,90,0) | move(13,0,0))
 | add(cyl(8,10,z0=14,segs=36)))
heater_valve_lever = metal(tube([(0,0,22),(0,0,29),(-12,14,30),(-20,25,28)],r=3.5))
def hose(path) = rubber(tube(path,r=11.4))
heater_feed = hose(bezier([(13,6,-60),(15,3,-93),(72,5,-118),(90,66,-121),
 (82,155,-94),(39,192,-57)],segs=48))
# On the bench the separate return ends in an open pipe, clear of the valve.
heater_return = hose(bezier([(-13,17,-74),(-14,17,-127),(-63,92,-173),
 (-51,162,-188),(-48,229,-186)],segs=40))
heater_return_end = copper(pipe(9.5,7,96,z0=0,segs=36)
 | add(pipe(11,7,4,z0=87,segs=36)) | rot(-90,0,0) | move(-48,224,-186))

# Installed coordinates. The head valve's Y neck faces inwards. Its X
# outlet feeds one matrix stub; the other rises to the long return pipe.
fitted_feed = hose(bezier([(623,-298,640),(623,-298,590),(534,-286,568),
 (408,-182,644),(406,-107,707),(457,-107,707)],segs=40))
fitted_return = hose(bezier([(634,-272,640),(634,-272,596),(544,-255,592),
 (453,-220,774),(494,-182,789),(550,-157,789)],segs=40))
return_pipe = copper(tube([(542,-157,789),(807,-157,789),(830,-150,789),
 (854,-125,789),(863,-76,789),(863,48,789),(863,81,776),(863,101,750)],r=8.6))
return_elbow = hose(bezier([(863,98,754),(863,106,731),(863,112,620),
 (879,100,598),(900.34,99.26,598.26)],segs=32))
return_tee = metal(pipe(19.2,16.8,32,z0=-16,segs=44)
 | rot(44,0,0) | move(900.34,99.26,598.26))

heater_core_tanks = brass(box(64,27,91,at=(0,-4,-26)) | bevel(all,6,segs=2)
 | add(box(64,26,91,at=(0,150,-26)) | bevel(all,6,segs=2))
 | add(neck() | rot(180,0,0) | move(13,6,-67))
 | add(neck() | rot(180,0,0) | move(-13,17,-67)))
heater_core_tubes = copper(cyl(3.8,156,z0=-6,segs=20) | rot(-90,0,0)
 | move(-18,0,-58) | array(3,step=(18,0,0)) | array(5,step=(0,0,16)))
heater_core_fins = alloy(sheet([[(-33,0,-71),(-24,1.8,-71),(-13,0,-71),
 (-3,1.8,-71),(7,0,-71),(17,1.8,-71),(29,0,-71),(33,1,-71)],
 [(-33,0,17),(-24,1.8,17),(-13,0,17),(-3,1.8,17),(7,0,17),(17,1.8,17),
 (29,0,17),(33,1,17)]],t=.75) | move(0,9,0) | array(34,step=(0,4,0)))
heater_motor_can = heater_dark(revolve([(0,-117),(36,-117),(42,-109),(42,-49),
 (38,-43),(21,-42),(15,-35),(0,-35)],segs=60) | rot(0,90,0))
heater_motor_shaft = metal(cyl(6,56,z0=-42,segs=40) | rot(0,90,0))
heater_motor_wires = copper(tube([(-114,11,21),(-132,15,26),(-143,33,32),(-139,43,30)],r=2.6)
 | add(tube([(-113,-3,21),(-133,0,27),(-145,20,38),(-139,35,39)],r=2.6)))
heater_wheel_ends = alloy((pipe(63,55,3,z0=26,segs=72)
 | add(pipe(61,15,3,z0=-26,segs=72))
 | add(pipe(15,6,19,z0=-27,segs=44))) | rot(0,90,0))
def fan_blade() = extrude2d([(51,0),(54,-4),(61,-10),(65,-11),(66,-8),
 (61,-6),(55,2),(52,3)],-24,27)
heater_fan_blade = alloy(fan_blade() | rot(0,90,0))
heater_case = heater_dark(sheet([
 [(-38,-153,-70),(-38,-159,15),(-38,-145,54),(-38,-117,76),(-38,-72,84),
  (-38,-30,69),(-38,-1,31),(-38,171,31),(-38,179,20),(-38,179,-72)],
 [(37,-153,-70),(37,-159,15),(37,-145,54),(37,-117,76),(37,-72,84),
  (37,-30,69),(37,-1,31),(37,171,31),(37,179,20),(37,179,-72)]],t=4)
 | add(box(4,328,109,at=(-39,13,-18)) | bevel(all,2))
 | add(box(76,332,4,at=(0,13,-74)) | bevel(all,2))
 | cut(cyl(12,14,z0=-81,segs=32) | move(13,6,0))
 | cut(cyl(12,14,z0=-81,segs=32) | move(-13,17,0))
 | cut(box(62,86,12,at=(3,123,-74)))
 | add(pipe(78,66,5,z0=34,segs=84) | rot(0,90,0) | move(0,-79,0)))
heater_flap = alloy(box(62,88,4,at=(3,122,-75)) | bevel(all,1.5)
 | add(tube([(-43,79,-75),(41,79,-75)],r=3.6)))
heater_flap_seal = rubber(tube([(-30,81,-74),(-30,166,-74),(34,166,-74),
 (34,82,-74)],r=2.1))
heater_flap_lever = brass(tube([(43,79,-75),(48,94,-68),(50,108,-61)],r=3.2))
heater_control_sleeve = rubber(tube(bezier([(57,134,-70),(61,172,-65),(82,202,-45),
 (118,176,-44),(111,155,-57)],segs=28),r=3.9))
heater_control_inner = metal(tube([(50,108,-61),(55,123,-66),(57,134,-70)],r=1.7)
 | add(tube([(111,155,-57),(107,148,-65),(109,142,-66)],r=1.7)))
heater_foot_chute = heater_dark(sheet([
 [(-34,81,-77),(-33,81,-114),(-29,83,-122)],
 [(-34,172,-77),(-33,173,-110),(-29,174,-123)],
 [(8,174,-77),(11,177,-114),(14,177,-124)],
 [(33,168,-78),(37,170,-113),(38,171,-126)]],t=4))
def duct_path(y,end) = [(6,y,-68),(1,y,-43),(-29,y,-19),(-54,end,21),(-61,end,88)]
def duct(y,end) = heater_dark(tube(duct_path(y,end),r=18.4)
 | cut(tube([ (6,y,-73),(1,y,-43),(-29,y,-19),(-54,end,21),(-61,end,93) ],r=14.7)))
heater_duct_near = duct(95,57)
heater_duct_far = duct(145,208)
def nozzle(y) = heater_dark(loft([(79,[(-72,y-17),(-51,y-17),(-51,y+17),(-72,y+17)]),
 (105,[(-76,y-37),(-52,y-37),(-52,y+37),(-76,y+37)])],t=3.7))
heater_demister_near = nozzle(57)
heater_demister_far = nozzle(208)
# Flexible demister tubes open out across the scuttle in the car. The
# spigots are the two bench outlets after the installed quarter-turn.
def demist_run(path) = heater_dark(tube(path,r=12))
screen_right = demist_run([(712,-291,646),(712,-278,704),(710,-272,754),
 (691,-268,786),(640,-261,800),(589,-256,806),(560,-256,816)])
screen_left = demist_run([(762,-291,646),(762,-272,701),(752,-254,756),
 (717,-226,787),(672,-191,803),(658,-129,809),(658,127,809),(641,209,808),
 (591,253,807),(560,256,816)])
footwell_run = heater_dark(tube([(740,-282,605),(711,-279,587),(664,-268,563),
 (534,-253,554),(448,-245,549),(391,-234,542),(355,-218,513)],r=18))
heater_air_in = glass(sphere(4.7))
heater_air_out = red(sphere(5.8))
"""

EYE = (10, -4, -6)  # See the flap from the outlet side of the heater.
PX = 0.50
VALVE = [m("heater_valve"), m("heater_valve_lever")]
HOSE = [m("heater_feed")]
CORE = [m(name) for name in ("heater_core_tanks", "heater_core_tubes", "heater_core_fins")]
MOTOR = [
    m(name, at=(0, -79, 0))
    for name in (
        "heater_motor_can",
        "heater_motor_shaft",
        "heater_motor_wires",
    )
]
FAN = [m("heater_wheel_ends", at=(0, -79, 0))] + [
    m("heater_fan_blade", at=(0, -79, 0), rot=(i * 12, 0, 0)) for i in range(30)
]
FLAP = [m(name) for name in ("heater_flap", "heater_flap_seal", "heater_flap_lever")]
CABLE = [m("heater_control_sleeve"), m("heater_control_inner")]
OUTLETS = [
    m(name)
    for name in (
        "heater_foot_chute",
        "heater_duct_near",
        "heater_duct_far",
        "heater_demister_near",
        "heater_demister_far",
    )
]
AIR_SAMPLES = 8
AIR = [m(f"heater_air_{route}_{i}") for route in ("in", "screen", "foot") for i in range(AIR_SAMPLES)]
for route in ("in", "screen", "foot"):
    for i in range(AIR_SAMPLES):
        SOURCE += f"heater_air_{route}_{i} = heater_air_{'in' if route == 'in' else 'out'}\n"

ITEMS = {
    "Heater water valve": VALVE,
    "Heater water hose": HOSE,
    "Little radiator with hose": [*CORE, *HOSE, m("heater_return"), m("heater_return_end")],
    "Little heater radiator": CORE,
    "Heater fan motor": MOTOR,
    "Barrel fan wheel": FAN,
    "Heater casing": [m("heater_case")],
    "Heater control cable": CABLE,
    "Air flap": FLAP,
    "Windscreen and foot outlets": OUTLETS,
    "Heater water line": [*HOSE, r("Heater water valve", at=(44, 204, -58))],
    "Heater core": [r("Heater water line"), *CORE, m("heater_return"), m("heater_return_end")],
    "Heater fan": [*FAN, *MOTOR],
    "Heater box awaiting its radiator": [m("heater_case"), r("Heater fan")],
    "Heater box without fan": [m("heater_case"), r("Heater core")],
    "Heater without an air flap": [r("Heater box awaiting its radiator"), r("Heater core")],
    "Air flap assembly": [*FLAP, *CABLE],
    "Heater without air ducts": [r("Heater without an air flap"), r("Air flap assembly")],
    "Cabin heater": [r("Heater without air ducts"), *OUTLETS, *AIR],
    "_Fitted box": [r("Heater box awaiting its radiator"), *CORE, r("Air flap assembly"), m("heater_foot_chute")],
    "Installed cabin heater": [
        r("_Fitted box", at=(617, -285, 714), rot=(0, 0, -90)),
        m("screen_right"), m("screen_left"), m("footwell_run"),
        m("heater_demister_near", at=(622, -313, 732)),
        m("heater_demister_far", at=(622, 48, 732)),
        r("Heater water valve", at=(483, -107, 707), rot=(0, 0, 180)),
        *[m(n) for n in ("fitted_feed", "fitted_return", "return_pipe", "return_elbow", "return_tee")],
    ],
}
SCALE = {"Heater water valve": 1.45, "Heater control cable": 1.28}
VIEWS = {}
HIGHLIGHTS = {
    "Heater water line": ["Heater water valve"],
    "Little radiator with hose": ["heater_feed"],
    "Heater without air ducts": [p.name for p in FLAP],
}
REWARDS = {"Heater fan": 2, "Cabin heater": 5}


def motion(reward, name, t):
    if name in ("heater_wheel_ends", "heater_fan_blade"):
        return turn("X", (96 if reward == "Heater fan" else 240) * t, (0, -79, 0))
    if reward != "Cabin heater":
        return None
    screen = (1 - cos(2 * pi * t)) / 2
    if name in {part.name for part in FLAP}:
        return turn("X", -63 * (1 - screen), (0, 79, -75))
    if name == "heater_control_inner":
        return slide((0, 7 * (1 - screen), -4 * (1 - screen)))
    if name.startswith("heater_air_"):
        _, _, route, i = name.split("_")
        i = int(i)
        phase = (3 * t + i / AIR_SAMPLES) % 1
        if route == "in":
            position = (72 - 31 * phase, -98 + 110 * phase, 27 + 12 * sin(phase * pi))
            opacity = 1
        elif route == "screen":
            position = (-61, (57, 208)[i % 2], 106 + 54 * phase)
            opacity = screen
        else:
            position = (18 + 20 * phase, 94 + 62 * (i % 3) / 2, -125 - 57 * phase)
            opacity = 1 - screen
        size = max(0.001, opacity * sin(pi * phase) ** 0.5)
        return slide(position) @ stretch((size, size, size))
