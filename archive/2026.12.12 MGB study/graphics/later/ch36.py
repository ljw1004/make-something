"""Right-hand-drive fascia and the two electrically indicated readings."""

from math import cos, tau

from later.workshop import m, r, turn

SOURCE = """
def instrument(p) = p | smooth(36) | mat("Smiths black",color=(0.074,0.088,0.091),roughness=.57)
def chrome(p) = p | smooth(36) | mat("bright bezels",color=(.77,.79,.78),metallic=.82,roughness=.22)
fascia = instrument(extrude2d([(-604,-52),(-524,-72),(-164,-72),(-134,-91),
 (72,-91),(94,-65),(518,-65),(603,-39),(614,43),(570,82),(220,95),
 (-220,95),(-570,82),(-614,43)],-16,0)
 | cut(cyl(50,50,at=(313,12,0),segs=72))
 | cut(cyl(50,50,at=(442,12,0),segs=72))
 | cut(cyl(27,50,at=(202,12,0),segs=56))
 | cut(cyl(27,50,at=(552,12,0),segs=56)))
dash_rail = rubber(tube([(-603,51,6),(-570,85,6),(-220,99,6),(220,99,6),(570,85,6),(603,51,6)],r=13))
glove_trim = chrome(box(387,115,6,at=(-349,5,0)) | bevel(all,2))
glove_lid = black(box(381,109,7,at=(-349,5,4)) | bevel(all,3))
lock = chrome(cyl(11,8,z0=7,segs=32,at=(-349,34,0)) | cut(box(2,12,7,at=(-349,34,15))))
switch_rim = chrome(cyl(13,6,z0=0,segs=32))
switch_knob = rubber(cyl(10,15,z0=5,segs=32) | add(cyl(12,7,z0=18,segs=32)))
radio_blank = black(box(156,57,8,at=(-36,30,0)) | bevel(all,3))
rev_case = iron(pipe(49,46,56,z0=-55,segs=96) | cut(box(110,65,45,at=(0,-30,-32))))
rev_board = green(cyl(45,3,z0=-41,segs=64))
resistor = brass(cyl(3,12,axis=x,segs=18))
rev_bezel = chrome(revolve([(45,0),(49,-1),(53,1),(53,4),(52,6),(47,6),(45,4),(45,0)],segs=96))
rev_face = instrument(cyl(47,3,z0=0,segs=96))
rev_tick = ivory(box(1.15,4,.6,at=(0,42,3.6)))
rev_major = ivory(box(2,8,.65,at=(0,40,3.6)))
rev_red = red(box(2.7,8,.65,at=(0,40,3.6)))
rev_hand = ivory(extrude2d([(-2,-10),(2,-10),(.8,37),(0,42),(-.8,37)],4.2,5.2))
cap = chrome(cyl(4.5,2,z0=5,segs=36))
pickup = metal(box(25,29,13,at=(1,1,-55)) | cut(box(20,17,22,at=(5,0,-55))))
induction = ivory(tube([(-38,-17,-65),(-24,-14,-65),(-16,-4,-65),(-10,6,-65),
 (6,8,-65),(16,4,-65),(19,-6,-65),(15,-17,-65),(-1,-23,-65),(-25,-28,-65)],r=2.5))
float = brass(cyl(12,43,axis=y,segs=40) | add(sphere(12,at=(0,-21,0))) | add(sphere(12,at=(0,21,0))))
arm = metal(tube([(0,0,0),(-16,0,0),(-35,-13,0),(-86,-20,0),(-101,-22,0)],r=1.7)
 | add(torus(13,1.8,segs=48) | rot(90,0,0) | move(-101,-22,0)))
wiper = brass(box(30,4,3,at=(12,0,1)) | add(cyl(5,5,z0=-2,segs=32)))
sender = iron(cyl(33,8,z0=-10,segs=64) | cut(box(34,66,17,at=(-25,0,-6))))
track = copper(tube([(25*cos(i*pi/48),25*sin(i*pi/48),-1) for i in range(-15,16)],r=3.6))
track_turn = brass(box(8,1,3,at=(25,0,1)))
fuel_case = iron(pipe(27,25,29,z0=-28,segs=64) | cut(box(34,45,22,at=(16,-11,-15))))
fuel_bezel = chrome(pipe(29,24,5,z0=0,segs=72))
fuel_face = instrument(cyl(25,3,z0=0,segs=64))
fuel_hand = ivory(extrude2d([(-1.3,-4),(1.3,-4),(0,22)],4,5))
fuel_tick = ivory(box(1.3,4,.5,at=(0,18,3.5)))
heater_strip = metal(box(3,34,2,at=(0,0,-15)))
coil = copper(tube([(3*cos(i*pi/9),i*.11-12,-15+3*sin(i*pi/9)) for i in range(217)],r=.58))
sender_wire = rubber(tube([(14,-14,-9),(30,-31,-21),(58,-30,-26),(82,-15,-19),(93,0,-12)],r=2))
"""

# Stroke lettering stays on the dial even in the assembled fascia.
for label, strokes in {
    "rpm": [
        (-11, -13, -11, -20),
        (-11, -13, -6, -13),
        (-6, -13, -6, -16),
        (-6, -16, -11, -16),
        (-10, -16, -6, -20),
        (-3, -13, -3, -20),
        (-3, -13, 2, -13),
        (2, -13, 2, -16),
        (2, -16, -3, -16),
        (5, -20, 5, -13),
        (5, -13, 8, -17),
        (8, -17, 11, -13),
        (11, -13, 11, -20),
    ],
    "empty": [(-15, 2, -15, 8), (-15, 2, -11, 2), (-15, 8, -11, 8), (-15, 5, -12, 5)],
    "full": [(12, 2, 12, 8), (12, 8, 16, 8), (12, 5, 15, 5)],
}.items():
    for i, (x, y, u, v) in enumerate(strokes):
        SOURCE += f"{label}_{i} = ivory(tube([({x},{y},3.6),({u},{v},3.6)],r=.59))\n"

PX = 1.12
EYE = (2, -3, 10)
SCALE = {"Dashboard": 0.275, "29:Speedometer": 1.12, "30:Oil and temperature gauge": 1.12}
VIEWS = {
    "Dashboard": (0, 0, 1),
    **dict.fromkeys(("Engine-speed dial", "Spark pulse pickup", "Rev counter"), (2, -9, 6)),
}
FASCIA = [m(n) for n in ("fascia", "dash_rail", "glove_trim", "glove_lid", "lock", "radio_blank")]
FASCIA += [
    m(part, at=(x, -36, 0)) for x in range(-111, 70, 44) for part in ("switch_rim", "switch_knob")
]
REV = [m(n) for n in ("rev_bezel", "rev_face", "cap")] + [m(f"rpm_{i}") for i in range(13)]
REV += [
    m("rev_red" if i > 34 else "rev_major" if i % 5 == 0 else "rev_tick", rot=(0, 0, 130 - 6.5 * i))
    for i in range(41)
]
REV += [m("rev_hand", rot=(0, 0, 110))]
FUEL = [
    m("fuel_bezel"),
    m("fuel_face"),
    m("fuel_hand", at=(0, -7, 0), rot=(0, 0, 41)),
    m("cap", at=(0, -7, 0)),
]
FUEL += [m(f"{label}_{i}") for label, count in (("empty", 4), ("full", 3)) for i in range(count)]
FUEL += [m("fuel_tick", rot=(0, 0, i * 18)) for i in range(-2, 3)]
OVERLAYS = {
    "Dashboard": [
        [r("29:Installed speedometer", at=(313, 12, 3))],
        [r("_Installed rev counter", at=(442, 12, 2))],
        [r("30:Installed dual gauge", at=(202, 12, 2))],
        [r("_Installed fuel gauge", at=(552, 12, 2))],
    ]
}
ITEMS = {
    "Dashboard": FASCIA,
    "Spark pulse pickup": [m("pickup"), m("induction")],
    "Engine-speed dial": [
        *REV,
        m("rev_case"),
        m("rev_board"),
        *[m("resistor", at=(x, -20, -37)) for x in (-21, 0, 21)],
    ],
    "Rev counter": [r("Engine-speed dial"), r("Spark pulse pickup")],
    "Petrol float": [m("float", at=(-101, -22, 0))],
    "Fuel float arm": [m("arm"), m("wiper")],
    "Fuel sender track": [
        m("sender"),
        m("track"),
        *[m("track_turn", rot=(0, 0, i * 6)) for i in range(-9, 10)],
    ],
    "Fuel dial": [*FUEL, m("fuel_case"), m("heater_strip"), m("coil")],
    "Float arm awaiting its sender": [r("Petrol float"), r("Fuel float arm")],
    "Fuel level sender": [r("Fuel sender track"), r("Float arm awaiting its sender")],
    "Fuel gauge": [r("Fuel level sender"), m("sender_wire"), r("Fuel dial", at=(93, 0, 0))],
    "_Installed rev counter": REV,
    "_Installed fuel gauge": FUEL,
    "_Full dashboard": [r("Dashboard"), *[fit[0] for fit in OVERLAYS["Dashboard"]]],
}
REWARDS = {"Rev counter": 3, "Fuel gauge": 4}


def motion(reward, name, t):
    rise = 0.5 - 0.5 * cos(tau * t)
    if name == "rev_hand":
        return turn("Z", -143 * rise)
    if name == "Float arm awaiting its sender":
        return turn("Z", -48 * rise)
    if name == "fuel_hand":
        return turn("Z", -82 * rise, (0, -7, 0))


SLOT_LOOPS = {2: 3}
