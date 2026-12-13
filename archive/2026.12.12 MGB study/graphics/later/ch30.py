"""Two separate capillary and pressure Bourdon systems in one instrument."""

from math import cos, pi, sin

from later.workshop import m, r, stretch, turn
from later.ch22 import end_motion

SOURCE = """
def curved_tube(i,s,z) = (18*cos((45+2.5*i)*pi/180),s*18*sin((45+2.5*i)*pi/180),z)
oil_tube = brass(tube([curved_tube(i,-1,-16) for i in range(63)],r=2.1) | scale(1,.97,.62))
water_tube = brass(tube([curved_tube(i,1,-12) for i in range(63)],r=1.95) | scale(1,1,.63))
oil_tube_socket = brass(pipe(3.8,1.55,6,segs=6,z0=-3) | rot(39,0,0) | move(12.8,-12.5,-10))
water_tube_socket = brass(pipe(3.3,1.1,6,segs=6,z0=-3) | rot(-39,0,0) | move(12.8,12.8,-7.6))
gauge_needle = ivory(extrude2d([(-.62,-2.5),(.62,-2.5),(.51,13),(0,18),(-.51,13)],-.22,.22))
gauge_spindle = metal(cyl(1.0,14,z0=-12,segs=26)
 | add(cyl(2.6,1.2,z0=.1,segs=32)))
needle_lever = metal(tube([(0,0,-9),(-5,0,-9)],r=1.03))
oil_hose = rubber(tube(bezier([(12,-13,-13),(21,-18,-23),(35,-17,-27),(42,-14,-34)],segs=32),r=2.35))
hose_collar = metal(pipe(3.8,2,6,segs=6,z0=-3) | rot(60,0,0) | move(12,-13,-13)
 | add(pipe(3.8,1.4,6,segs=6,z0=-3) | rot(0,55,0) | move(42,-14,-34)))
oil_pipe = brass(tube([(42,-14,-34),(49,-14,-36),(54,-16,-38),
 (64,-20,-38),(74,-37,-32),(78,-49,-21),(78,-73,-15)],r=1.15))
oil_nut = metal(pipe(3.7,1.3,8,segs=6,z0=-4) | rot(90,0,0) | move(78,-73,-15))
temp_capillary = copper(tube(bezier([(12.8,12.8,-8),(19,9,-17),(32,17,-23),(39,37,-26),
 (50,47,-22),(57,29,-8),(45,25,-3),(40,43,2),(51,56,6),(66,48,10)],segs=73),r=.72))
temp_bulb = brass(revolve([(0,0),(3.6,1),(5.1,4),(5.4,20),(4.7,29),
 (3.1,35),(0,35)],segs=48) | rot(-63,12,0) | move(66,48,10))
bulb_hex = metal(pipe(7,4.2,6,z0=-3,segs=6) | rot(-63,12,0) | move(70,59,16))
twin_gauge_case = metal(pipe(28.4,25.8,26,segs=86,z0=-28)
 | cut(box(40,31,23,at=(18,-24,-21))))
twin_case_back = metal(cyl(28.3,1.6,z0=-28,segs=86)
 | cut(cyl(3,5,z0=-30,segs=32) | move(12,-11,0))
 | cut(cyl(2,5,z0=-30,segs=30) | move(12,11,0)))
twin_bezel = alloy(revolve([(26.3,-2.7),(28.4,-2.7),(29.3,-.7),(28.9,1.8),(27.9,2.4),
 (26.4,2.2),(26.3,-2.7)],segs=86))
twin_dial = black(cyl(26.3,1.2,z0=-1.5,segs=86))
twin_lens = glass(cyl(26.3,.7,z0=2,segs=86))
dual_tick = ivory(box(.45,2.3,.28,at=(0,22,0)))
dual_major_tick = ivory(box(.8,3.45,.32,at=(0,22,0)))
oil_mark = ivory(text3d("OIL",height=3.4,depth=.28) | move(-3.2,-13,0))
water_mark = ivory(text3d("WATER",height=3.2,depth=.28) | move(-6,11,0))
"""

EYE = (2, -3, 7)
PX = 1.65
OIL = [m("oil_tube"), m("oil_tube_socket")]
WATER = [m("water_tube"), m("water_tube_socket")]
LINKAGE = [m("gauge_spindle"), m("gauge_needle"), m("needle_lever")]
HOSING = [m("oil_hose"), m("hose_collar")]
PIPE = [m("oil_pipe"), m("oil_nut")]
PROBE = [m("temp_bulb"), m("bulb_hex")]
CAPILLARY = [m("temp_capillary")]
CASE = [m("twin_gauge_case"), m("twin_case_back")]
FACE = [m(name) for name in ("twin_bezel", "twin_dial", "twin_lens", "oil_mark", "water_mark")] + [
    m("dual_major_tick" if i % 4 == 0 else "dual_tick", rot=(0, 0, side * 180 + i * 8))
    for side in (0, 1)
    for i in range(-7, 8)
]
INSTALLED = [
    *CASE,
    *FACE,
    m("gauge_spindle", at=(0, 4, 0)),
    m("gauge_spindle", at=(0, -4, 0)),
    m("gauge_needle", at=(0, 4, 0), rot=(0, 0, 45)),
    m("gauge_needle", at=(0, -4, 0), rot=(0, 0, 213)),
]
# Face and linkage share a spindle. A short link joins the lever to
# the moving end of the spring tube. The opposite end stays at its socket.
PIVOTS = {"oil": (0, -4, -9), "water": (0, 4, -9)}
TIPS = {"oil": (-16.91, 5.97, -9.92), "water": (-16.91, -6.16, -7.56)}
for side, pivot in PIVOTS.items():
    SOURCE += f"{side}_link = metal(tube([ {(-5, *pivot[1:])}, {TIPS[side]} ],r=.86))\n"
OIL_LINK = [m("gauge_spindle", at=(0, -4, 0)), r("Oil pointer"), m("oil_link")]
WATER_LINK = [m("gauge_spindle", at=(0, 4, 0)), r("Temperature pointer"), m("water_link")]
ITEMS = {
    "Curved oil gauge tube": OIL,
    "Gauge needle and link": LINKAGE,
    "Curved temperature tube": WATER,
    "Short oil hose": HOSING,
    "Metal oil pipe": PIPE,
    "Temperature bulb": PROBE,
    "Fine sensor tube": CAPILLARY,
    "Twin-needle case": CASE,
    "Oil and water dial face": FACE,
    "Oil gauge awaiting its pipe": [*OIL, *OIL_LINK],
    "Temperature gauge awaiting its sensor": [*WATER, *WATER_LINK],
    "Oil pressure line": [*PIPE, *HOSING],
    "Oil pressure mechanism": [*OIL, *OIL_LINK, *PIPE, *HOSING],
    "Temperature probe": [*CAPILLARY, *PROBE],
    "Temperature mechanism": [*WATER, *WATER_LINK, *CAPILLARY, *PROBE],
    "Temperature needle in case": [*CASE, r("Temperature mechanism")],
    "Case awaiting its temperature needle": [*CASE, r("Oil pressure mechanism")],
    "Gauge without a dial face": [*CASE, r("Oil pressure mechanism"), r("Temperature mechanism")],
    "Oil and temperature gauge": [*CASE, *FACE, r("Oil pressure mechanism"), r("Temperature mechanism")],
    "Oil pointer": [INSTALLED[-1], m("needle_lever", at=(0, -4, 0))],
    "Temperature pointer": [INSTALLED[-2], m("needle_lever", at=(0, 4, 0))],
    "Installed dual gauge": INSTALLED,
}
UNMARKED = ("Gauge without a dial face",)
REWARDS = {"Oil pressure mechanism": 3, "Temperature mechanism": 3, "Oil and temperature gauge": 5}


def motion(reward, name, t):
    pressure = (1 - cos(2 * pi * t)) / 2
    temperature = (1 - cos(2 * pi * t - sin(2 * pi * t) * 0.55)) / 2
    for side, pointer, amount, sweep, socket in (
        ("oil", "Oil pointer", pressure, -52, (12.8, -12.5, -10)),
        ("water", "Temperature pointer", temperature, -61, (12.8, 12.8, -7.6)),
    ):
        pivot = PIVOTS[side]
        swing = turn("Z", sweep * amount, pivot)
        flex = stretch((1 + .065 * amount, 1 + .045 * amount, 1), socket)
        if name == pointer:
            return swing
        if name == side + "_tube":
            return flex
        if name == side + "_link":
            start, tip = (-5, *pivot[1:]), TIPS[side]
            return end_motion(start, tip, (swing @ [*start, 1])[:3], (flex @ [*tip, 1])[:3])


SCALE = {"Gauge needle and link": 2.45}
