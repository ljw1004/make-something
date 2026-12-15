"""An open cockpit, the boot tools and a last look through the running roadster."""

from math import cos, tau

from later import ch19, ch32, ch33, ch34, ch36
from later.workshop import m, r, slide, turn

SOURCE = """
def duck(p) = p | smooth(35) | mat("waxed canvas",color=(.55,.48,.32),roughness=.85)
def wood(p) = p | smooth(36) | mat("hickory",color=(.72,.47,.26),roughness=.72)
def pile(p) = p | smooth(42) | mat("charcoal carpet",color=(.22,.23,.22),roughness=.95)
carpet = pile(box(1030,1170,18,at=(-12,0,10)) | bevel(all,8)
 | add(pipe(146,130,1028,axis=x,at=(-12,0,14),segs=64) | cut(box(1200,340,330,at=(0,0,-150))))
 | cut(box(1100,263,30,at=(0,0,0))))
heel = rubber(box(330,315,14,at=(243,-358,20)) | bevel(all,6))
rib = black(box(270,9,5) | bevel(all,2))
binding = rubber(tube([(-522,570,21),(495,570,21),(495,144,21),(-522,144,21),(-522,570,21)],r=7))
foot = black(box(143,116,18,at=(0,0,10)) | bevel(all,8))
pillar = black(box(53,55,415,at=(0,0,216)) | bevel(all,6)
 | cut(box(50,22,336,at=(0,-25,214))))
screw = metal(cyl(11,360,z0=39,segs=40))
thread = metal(tube([(11*cos(i*pi/8),11*sin(i*pi/8),52+i*1.45) for i in range(220)],r=3))
head = iron(cyl(35,26,z0=418,segs=32) | add(cyl(18,20,z0=444,segs=6)))
nut = red(box(78,83,74,at=(0,0,105)) | bevel(all,7) | cut(box(54,57,100,at=(0,0,105))))
peg = metal(cyl(20,136,axis=x,at=(96,0,105),segs=40) | add(cyl(24,19,axis=x,at=(157,0,105),segs=32)))
handle = metal(tube([(0,0,455),(0,0,488),(6,0,501),(20,0,506),(114,0,506),
 (129,0,512),(136,0,526),(136,0,623)],r=8))
socket = metal(pipe(23,18,28,z0=445,segs=6))
grip = rubber(cyl(17,83,z0=536,at=(136,0,0),segs=36) | bevel(all,3))
hammer = wood(revolve([(0,0),(15,0),(19,6),(17,45),(15,106),(12,180),(15,239),(17,288),(0,288)],segs=40))
mallet = iron(cyl(30,68,axis=x,at=(0,0,273),segs=48) | bevel(all,4))
face = copper(cyl(27,26,axis=x,segs=48) | bevel(all,3))
canvas = duck(box(253,100,669,at=(55,31,306)) | bevel(all,29,segs=5)
 | cut(box(227,144,645,at=(55,-11,306)) | bevel(all,23,segs=5)))
flap = duck(box(247,13,153,at=(54,-50,50)) | bevel(all,6))
belt = rubber(box(255,130,31,at=(54,14,0)) | bevel(all,12)
 | cut(box(236,113,50,at=(54,14,0)) | bevel(all,10)))
buckle = brass(box(51,12,44,at=(52,-54,0)) | bevel(all,4) | cut(box(33,25,26,at=(52,-54,0))))
loom = rubber(tube([(-418,-48,-62),(-353,-91,-61),(-265,-110,-51),(120,-111,-62),
 (309,-108,-39),(426,-107,-43),(523,-110,-52)],r=12))
cable = green(tube([(-370,-109,-49),(0,-123,-45),(300,-119,-39),(460,-109,-44),(523,-110,-52)],r=5))
socket_end = brass(cyl(13,30,z0=-41,segs=24))
"""
DIALS = tuple(fit[0].at[0] for fit in ch36.OVERLAYS["Dashboard"])
BRANCHES = (-111, -67, -23, 21, 65, *DIALS)
for x in BRANCHES:
    SOURCE += f"branch_{x + 120} = red(tube([({x - 29},-110,-52),({x},-79,-41),({x},5,-32)],r=5))\n"

JACK = "Wheel jack"
TOOLS = "MGB wheel tools"
FINAL = "1966 MGB roadster"
DASH = "Dashboard assembly"
CARPET = "Cabin carpets and trim"
OPEN = "Cockpit awaiting carpet"
READY = "Cockpit ready for its dashboard"
NO_TOOLS = "MGB without its tool kit"
NO_DASH = "MGB awaiting its dashboard"
JACK_BAG = "Bag with jack"
STOWED = "Roadster with tools in the boot"
HEATED = "Uncarpeted cockpit with tools"
PANEL = r(DASH, at=(342, 0, 727), rot=(90, 0, -90))
BAG = r(TOOLS, at=(-1730, -288, 638), rot=(0, 90, 0))
ITEMS = {
    CARPET: [
        m("carpet"),
        m("heel"),
        m("binding"),
        m("binding", rot=(0, 0, 180)),
        *[m("rib", at=(243, y, 29)) for y in range(-483, -220, 29)],
    ],
    "Jack crank handle": [m("handle"), m("socket"), m("grip")],
    "Side-lifting jack": [m(n) for n in ("foot", "head", "pillar", "screw", "thread", "nut", "peg")],
    JACK: [r("Side-lifting jack"), r("Jack crank handle")],
    "Copper wheel hammer": [m("hammer"), m("mallet"), *[m("face", at=(x, 0, 273)) for x in (-47, 47)]],
    "Canvas tool bag": [m("canvas"), m("flap"), m("belt", at=(0, 0, 73)), m("buckle", at=(0, 0, 73))],
    "Tool bag awaiting its jack": [r("Canvas tool bag"), r("Copper wheel hammer", at=(95, -19, 4))],
    JACK_BAG: [r("Canvas tool bag"), r(JACK)],
    TOOLS: [
        r("Tool bag awaiting its jack"),
        r(JACK),
        m("belt", at=(0, 0, 439)),
        m("buckle", at=(0, 0, 439)),
    ],
    "_Dashboard branches": [
        m("loom"),
        m("cable"),
        *[m(f"branch_{x + 120}") for x in BRANCHES],
        *[m("socket_end", at=(x, 5, 0)) for x in DIALS],
    ],
    DASH: [r("36:_Full dashboard"), r("_Dashboard branches")],
    "_Open car": [r("35:MGB roadster"), r("19:_Road wheel complete", at=(-1370, 98, 568))],
    OPEN: [r("_Open car"), r("31:Installed cabin heater")],
    STOWED: [r("_Open car"), BAG],
    HEATED: [r(OPEN), BAG],
    READY: [r(OPEN), r(CARPET, at=(0, 0, 345))],
    NO_DASH: [r(READY), BAG],
    NO_TOOLS: [r(READY), PANEL, r("32:Engine bay harness"), r("32:Dashboard warning lamp")],
    FINAL: [r(NO_DASH), PANEL, r("32:Engine bay harness"), r("32:Dashboard warning lamp")],
}
DISPLAY = {"32:Wiring harness": "_Dashboard branches", "35:MGB roadster": "_Open car"}
EYE = (-4, -8, 7)
PX = 0.082
BENCH = (
    "Side-lifting jack",
    "Jack crank handle",
    JACK,
    "Copper wheel hammer",
    "Canvas tool bag",
    "Tool bag awaiting its jack",
    JACK_BAG,
    TOOLS,
)
SCALE = {
    **dict.fromkeys(BENCH, 0.314),
    CARPET: 0.135,
    "31:Cabin heater": 0.32,
    DASH: 0.275,
    "36:Dashboard": 0.275,
    "32:Wiring harness": 0.275,
}
VIEWS = {
    **dict.fromkeys(BENCH, (3, -9, 3)),
    DASH: (0, 0, 1),
    "36:Dashboard": (0, 0, 1),
    "32:Wiring harness": (0, 0, 1),
}
REWARDS = {JACK: 3.5}
# Keep the inspection window open from the empty cockpit to the last fit.
# The finished roadster has an intact scuttle.
SCUTTLE = {(24, "cowl"): "open_cowl", (24, "firewall"): "open_firewall"}
CUTAWAYS = dict.fromkeys(("_Open car", OPEN, STOWED, HEATED, READY, NO_TOOLS, NO_DASH), SCUTTLE)
FINE_MARKS = (OPEN, STOWED, HEATED)
HIGHLIGHTS = {
    DASH: ["_Dashboard branches"],
    OPEN: ["31:Installed cabin heater"],
    STOWED: [TOOLS],
    JACK_BAG: [JACK],
    NO_TOOLS: [DASH],
    "Tool bag awaiting its jack": ["Copper wheel hammer"],
}
# The installed heater uses rerouted pipes and ducts in the cutaway.
ALTERNATIVES = {HEATED: {STOWED: ["31:Installed cabin heater"]}}
UNMARKED = (FINAL,)


def motion(reward, name, t):
    if reward == JACK:
        rise = (1 - cos(tau * t)) / 2
        if name in ("Jack crank handle", "screw", "thread"):
            return turn("Z", rise * 1080)
        if name in ("nut", "peg"):
            return slide((0, 0, 225 * rise))
    if reward == FINAL:
        if name in ch32.ROTOR_NAMES:
            # Local +X points towards the rear of the installed dynamo.
            return turn("X", 1440 * t * ch32.PULLEYS[0][2] / ch32.PULLEYS[2][2])
        if name in ("Front brake disc", "_Far rotor"):
            return turn("Y", 360 * t)
        spin = ch19.motion(reward, name, t)
        if spin is not None:
            return spin
        return ch34.motion(reward, name, t)


def pose_part(title, name, t, pose):
    if title == FINAL and t is not None:
        return ch34.pose_part(ch34.POWERTRAIN, name, t, pose)
    # The same hinges and the same open boot throughout the last fitting bench.
    if title in ("_Open car", OPEN, STOWED, HEATED, READY, NO_TOOLS, NO_DASH):
        if name == "Hinged boot lid":
            return turn("Y", 68, ch33.BOOT_PIVOT) @ pose
        if name == "Complete driver's door":
            return turn("Z", 52, (545, -711, 572)) @ pose
    return pose
