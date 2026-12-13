"""Smiths magnetic drag speedometer and worm-driven rolling mile counter."""

from math import cos

from later.workshop import m, turn

SOURCE = """
def flat_spiral(i) = ((2+i*0.235)*cos(i*pi/13),(2+i*0.235)*sin(i*pi/13),0)
needle_return_spring = brass(tube([flat_spiral(i) for i in range(46)],r=0.42)
 | add(pipe(2.4,1.15,2,z0=-1,segs=36)))
cup_section = alloy(pipe(24,22,11,z0=-17,segs=72)
 | cut(box(52,28,22,at=(0,-20,-13))))
cup_back = alloy(cyl(24,1.8,z0=-7,segs=72)
 | cut(box(53,29,7,at=(0,-20,-6))))
needle_shaft = metal(cyl(1.25,19,z0=-16,segs=28))
speed_pointer = ivory(extrude2d([(-1.3,-8),(1.3,-8),(0.95,33),(0,42),(-0.95,33)],0,0.9))
pointer_hub = black(cyl(4,2.4,z0=-.8,segs=40))
speed_magnet = iron(extrude2d([(-20,-7),(16,-7),(21,-3),(21,3),(16,7),
 (-16,7),(-21,3),(-21,-3)],-2,2) | add(cyl(3,13,z0=-12,segs=32)))
magnet_poles = red(box(4,10,4.6,at=(19,0,0)) | bevel(all,1))
speed_drive = metal(revolve([(0,0),(9,0),(9,5),(6,7),(6,29),(4,31),(4,69),
 (0,69)],segs=48) | cut(box(4.3,4.3,7,at=(0,0,1))))
worm = brass(thread(5.75,8.5,5.1,5.5))
drive_collar = metal(pipe(8,4.3,8,z0=0,segs=48))
mileage_wheel = black(pipe(6.5,2.2,5.5,z0=-2.75,segs=60) | rot(0,90,0))
mileage_wheel_hub = metal(cyl(1.6,42,z0=-21,segs=28) | rot(0,90,0))
mileage_carry = brass(gear(12,m=.65,h=2,bore=1.25) | rot(0,90,0))
mileage_carry_shaft = metal(cyl(1.1,41,z0=-21,segs=22) | rot(0,90,0))
reduction_gear = brass(gear(25,m=.86,h=5,bore=2) | rot(90,0,0))
reduction_peg = metal(cyl(1.8,8,z0=-4,segs=24) | rot(90,0,0))
counting_lever = metal(extrude2d([(-2,-1),(3,-1),(4,16),(10,21),(8,24),
 (0,20),(-1,12)],-1.6,1.6) | cut(cyl(1.4,8,z0=-4,segs=22) | move(1,3,0))
 | rot(90,0,0))
dial_case = metal(pipe(50.8,46,55,segs=96,z0=-54)
 | cut(box(58,56,66,at=(37,-36,-37))))
dial_bezel = alloy(revolve([(46.3,-2.7),(51,-2.7),(52,-.7),(51.8,2.4),
 (50.2,3.7),(47,3.7),(46.3,2.6),(46.3,-2.7)],segs=96))
speed_dial = black(cyl(47.6,1.6,z0=-2,segs=96)
 | cut(box(34,9,8,at=(0,-18,-3))) | cut(cyl(1.5,8,z0=-4,segs=26)))
speed_tick = ivory(box(.75,3.4,.35,at=(0,39,0)))
speed_major_tick = ivory(box(1.1,5.9,.42,at=(0,38,0)))
speed_dial_glass = glass(cyl(47.4,.7,z0=2.6,segs=96))
def speed_line(a,b,c,d)= tube(bezier([(a,b,-56),(a+24,b+7,-82),(c-65,d+70,-116),
 (c+50,d-70,-47),(c,d,-11)],segs=58),r=2.8)
speed_cable = rubber(speed_line(0,0,81,-73))
cable_nut = metal(pipe(9.5,5.5,11,z0=-66,segs=8)
 | add(pipe(7.8,4.3,6,z0=-55,segs=48)))
speed_cable_tip = metal(box(3.6,3.6,14,at=(0,0,-50)))
"""

# Segments are legible in the totaliser slit even at the phone's resting scale.
SEGMENTS = {
    0: "abcfed",
    1: "bc",
    2: "abged",
    3: "abgcd",
    4: "fgbc",
    5: "afgcd",
    6: "afegcd",
    7: "abc",
    8: "abcdefg",
    9: "abcdfg",
}
BARS = {
    "a": (0, 2.6, 2.9, 0.55),
    "b": (1.5, 1.3, 0.55, 2.1),
    "c": (1.5, -1.3, 0.55, 2.1),
    "d": (0, -2.6, 2.9, 0.55),
    "e": (-1.5, -1.3, 0.55, 2.1),
    "f": (-1.5, 1.3, 0.55, 2.1),
    "g": (0, 0, 2.9, 0.55),
}
for digit, letters in SEGMENTS.items():
    bars = [f"box({w},{h},0.26,at=({x},{y},6.53))" for x, y, w, h in (BARS[key] for key in letters)]
    SOURCE += (
        f"odometer_{digit} = ivory({bars[0]}" + "".join(f" | add({bar})" for bar in bars[1:]) + ")\n"
    )
SOURCE += """
mph_letter_m = ivory(extrude2d([(-10,-29),(-10,-24),(-9,-24),(-7.5,-26),(-6,-24),(-5,-24),(-5,-29),(-6,-29),(-6,-25.8),(-7.5,-27.9),(-9,-25.8),(-9,-29)],0,.5))
mph_letter_p = ivory(box(1,5,.5,at=(-1,-26.5,0)) | add(box(3.8,3.2,.5,at=(.4,-25.6,0))) | cut(box(1.8,1.4,3,at=(.4,-25.6,0))))
mph_letter_h = ivory(tube([(6,-29,0),(6,-25,0)],r=.41)
 | add(tube([(9,-29,0),(9,-25,0)],r=.41))
 | add(tube([(6,-27,0),(9,-27,0)],r=.41)))
"""

EYE = (2, -4, 7)
PX = 1.3
SPRING = [m("needle_return_spring", at=(0, 0, -5))]
NEEDLE = [m("speed_pointer", rot=(0, 0, 127)), m("pointer_hub")]
CUP = [m(name) for name in ("cup_section", "cup_back", "needle_shaft")] + NEEDLE
MAGNET = [m(name, at=(0, 0, -13)) for name in ("speed_magnet", "magnet_poles")]
DRIVE = [m("speed_drive", at=(0, 0, -67)), m("worm", at=(0, 0, -47)), m("drive_collar", at=(0, 0, -57))]
DRUMS = [m("mileage_wheel_hub", at=(0, -18, -8))]
for i, number in enumerate((0, 4, 1, 2, 8)):
    center = ((i - 2) * 6.1, -18, -8)
    DRUMS.append(m("mileage_wheel", at=center))
    DRUMS += [m(f"odometer_{(number + j) % 10}", at=center, rot=(j * 36, 0, 0)) for j in range(10)]
CARRY = [m("mileage_carry_shaft", at=(0, -25, -10))] + [
    m("mileage_carry", at=(x, -25, -10)) for x in (-10, -4, 2.1, 8.3)
]
REDUCTION = [
    m("reduction_gear", at=(13, -13, -31)),
    m("reduction_peg", at=(17, -13, -36)),
    m("counting_lever", at=(16, -13, -35)),
]
DIAL = [
    m(name)
    for name in (
        "dial_case",
        "dial_bezel",
        "speed_dial",
        "speed_dial_glass",
        "mph_letter_m",
        "mph_letter_p",
        "mph_letter_h",
    )
] + [
    m("speed_major_tick" if i % 4 == 0 else "speed_tick", rot=(0, 0, -128 + i * 6.4)) for i in range(41)
]
CABLE = [m(name) for name in ("speed_cable", "cable_nut", "speed_cable_tip")]
MECHANISM = [*CUP, *SPRING, *MAGNET, *DRUMS, *CARRY, *REDUCTION, *DRIVE]
INSTALLED = [*DIAL, *MECHANISM]
ITEMS = {
    "Needle return spring": SPRING,
    "Metal cup and needle": CUP,
    "Speedometer magnet": MAGNET,
    "Mileage carry gears": CARRY,
    "Mileage number wheels": DRUMS,
    "Mileage reduction gears": REDUCTION,
    "Speedometer drive shaft": DRIVE,
    "Speedometer dial and case": DIAL,
    "Speedometer cable": CABLE,
    "Needle cup awaiting its magnet": [*CUP, *SPRING],
    "Speed needle assembly": [*CUP, *SPRING, *MAGNET],
    "Counter awaiting its drive gear": [*DRUMS, *CARRY],
    "Mile counter": [*DRUMS, *CARRY, *REDUCTION],
    "Counter awaiting the speed needle": [*DRUMS, *CARRY, *REDUCTION, *DRIVE],
    "Uncased speedometer": MECHANISM,
    "Speedometer awaiting its cable": INSTALLED,
    "Speedometer": [*INSTALLED, *CABLE],
    "Installed speedometer": INSTALLED,
}
SCALE = {"Needle return spring": 3.2}
HIGHLIGHTS = {
    "Needle cup awaiting its magnet": ["needle_return_spring"],
    "Speed needle assembly": [p.name for p in MAGNET],
    "Counter awaiting its drive gear": [p.name for p in CARRY],
}
REWARDS = {"Mile counter": 3, "Speedometer": 4}


def pose_part(reward, name, t, pose):
    if t is not None and (name.startswith("odometer_") or name == "mileage_wheel"):
        # Show the units drum stepping through ten digits and carrying at 9.
        from math import floor
        step = 10 * t
        fraction = min(1, max(0, (step % 1 - .38) / .55))
        if pose[0, 3] > 10:
            return turn("X", -36 * (floor(step) + fraction), (0, -18, -8)) @ pose
        if 5 < pose[0, 3] < 8:
            carry = min(1, max(0, step - 1.5))
            return turn("X", -36 * carry, (0, -18, -8)) @ pose
    return pose


def motion(reward, name, t):
    from math import pi

    ang = (1 - cos(2 * pi * t)) / 2
    if reward == "Speedometer" and name == "speed_pointer":
        return turn("Z", -171 * ang)
    if reward == "Mile counter":
        if name == "reduction_gear":
            return turn("Y", t * 360, (13, -13, -31))
        if name == "reduction_peg":
            return turn("Y", t * 360, (13, -13, -31))
        if name == "counting_lever":
            return turn("Y", ang * 17, (16, -13, -35))
        if name == "mileage_carry":
            return turn("X", ang * 30, (0, -25, -10))
