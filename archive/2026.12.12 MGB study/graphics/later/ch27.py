"""Lucas-style rack drive with two geared wheelboxes."""

from math import asin, atan2, cos, degrees, pi, sin, sqrt

from later.workshop import m, r, slide, stretch, turn

SOURCE = """
wiper_pin = metal(revolve([(0,0),(8,0),(8,4),(5,4),(5,32),(4,34),(0,34)],segs=36))
large_wiper_gear = brass(gear(46,m=2.5,h=13,bore=6)
 | cut(cyl(5,17,z0=-2,segs=32) | move(0,25,0)))
motor_crank_rod = alloy(extrude2d([(-8,-12),(8,-12),(13,-4),(13,83),(9,107),
 (-8,107),(-13,83),(-13,-4)],-3,4)
 | cut(cyl(5.3,12,z0=-6,segs=32))
 | cut(cyl(4.2,12,z0=-6,segs=28) | move(0,95,0)))
motor_slider = metal(box(16,32,15) | bevel(all,2)
 | cut(box(20,34,8,at=(0,-4,0)))
 | add(cyl(4,16,z0=-8,segs=32)))
motor_case = iron(revolve([(0,-68),(30,-68),(36,-63),(39,-49),(39,48),
 (34,51),(0,51)],segs=52) | rot(0,90,0) | move(-89,0,0))
motor_end_plate = alloy(box(15,77,56,at=(-43,0,0)) | bevel(all,8,segs=2))
motor_gearbox = alloy(pipe(67,61,27,segs=72,z0=-17)
 | cut(box(98,121,43,at=(59,31,1)))
 | cut(box(104,26,32,at=(0,-65,1)))
 | add(cyl(67,6,z0=-17,segs=72))
 | add(cyl(5.9,18,z0=-11,segs=36))
 | add(box(83,24,7,at=(-39,-65,-13)) | bevel(all,2))
 | add(box(35,112,6,at=(0,84,-13)) | bevel(all,2))
 | add(box(34,62,21,at=(0,107,-1)) | bevel(all,3))
 | add(box(23,87,4,at=(0,98,11)) | cut(box(17,95,8,at=(0,98,11)))))
motor_screw = metal(cyl(5.5,103,segs=32,z0=-78)
 | add(thread(5.4,9.5,7.854,6) | move(0,0,-23.562)) | rot(0,90,0) | move(0,-65,0))
motor_terminals = copper(tube([(-146,-18,-22),(-152,-25,-23),(-170,-29,-29),
 (-173,-50,-31),(-180,-64,-32)],r=3.8)
 | add(tube([(-146,12,-22),(-155,15,-24),(-174,15,-30),(-184,27,-34)],r=3.5)))
def rack_x(y) = 36+0.000073*y*y
def rack_z(y) = -0.000025*y*y
def rack_path(a,b) = bezier([(rack_x(a),a,rack_z(a)),(36+0.000073*a*b,(a+b)/2,-0.000025*a*b),
 (rack_x(b),b,rack_z(b))],segs=24)
def conduit(a,b) = alloy(tube(rack_path(a,b),r=10.2)
 | cut(tube(rack_path(a-2,b+2),r=7.5)))
curved_wiper_tube = conduit(-500,456)
left_conduit = conduit(-487,-284)
centre_conduit = conduit(-216,216)
right_conduit = conduit(284,451)
rack_wire = metal(tube(rack_path(-533,471),r=5))
# Wind the teeth along the same centreline as the inner cable and its guide.
def winding(y,i) = (36+0.000073*y*y+5.6*cos(i*pi/4),y,-0.000025*y*y+5.6*sin(i*pi/4))
def rack_thread(a,n) = metal(tube([winding(a+i*1.06132,i) for i in range(n)],r=1.45))
left_rack_teeth = rack_thread(-526,45)
first_rack_teeth = rack_thread(-287,111)
second_rack_teeth = rack_thread(213,111)
right_rack_teeth = rack_thread(430,37)
loose_rack_teeth = rack_thread(-480,225) | add(rack_thread(-242.26432,225))
 | add(rack_thread(-4.52864,225)) | add(rack_thread(233.20704,225))
wheelbox = alloy(pipe(38,31,18,z0=-12,segs=52)
 | cut(box(62,71,25,at=(30,12,-8))))
wheelbox_gear = brass(gear(20,m=2.70263,h=9,bore=5.5) | move(0,0,1))
wheelbox_spindle = metal(revolve([(0,-17),(7,-17),(8,-10),(8,27),(6,31),(6,48),
 (0,48)],segs=36))
wheelbox_nut = metal(pipe(12,7,6,z0=32,segs=6))
blade_arm = alloy(tube([(0,0,0),(-21,-51,14),(-47,-161,12),(-55,-213,10)],r=5))
blade_frame = alloy(tube([(-45,-91,-3),(-49,-147,7),(-55,-213,10),
 (-58,-279,7),(-61,-335,-3)],r=4.8))
blade_rubber = rubber(tube([(-43,-73,-8),(-52,-213,-3),(-63,-353,-8)],r=5.5))
blade_hub = metal(sphere(12) | scale(0.7,1,1))
water_drop = glass(sphere(5.5) | scale(0.63,1,0.77))
"""

EYE = (4, -8, 5)
PX = 0.083
MOTOR = [
    m("motor_gearbox"),
    m("motor_screw"),
    *[m(name, at=(-38, -65, 0)) for name in ("motor_case", "motor_end_plate", "motor_terminals")],
]
GEAR = [m("large_wiper_gear")]
PIN = [m("wiper_pin", at=(0, 25, -10.5))]
ROD = [m("motor_crank_rod", at=(0, 25, 17)), m("motor_slider", at=(0, 120, 17))]
WHEELBOX = [m(name) for name in ("wheelbox", "wheelbox_gear", "wheelbox_spindle", "wheelbox_nut")]
WIPE = [m(name) for name in ("blade_arm", "blade_frame", "blade_rubber", "blade_hub")]
TUBES = [m(name) for name in ("left_conduit", "centre_conduit", "right_conduit")]
TEETH = [
    m(name) for name in ("left_rack_teeth", "first_rack_teeth", "second_rack_teeth", "right_rack_teeth")
]
RACK = [m("rack_wire"), *TEETH]

WIPER_POSITIONS = ((559, -258, 827), (561, 242, 827))
MECHANISM_WIPERS = [r("Wiper arm and blade", at=(6.3, y, 44)) for y in (-250, 250)]
# Follow the local tangent of the wraparound glass at each spindle.
MOUNTED_WIPERS = [
    r("Wiper arm and blade", at=position, rot=(-0.015 * position[1], 63.6, 0))
    for position in WIPER_POSITIONS
]
MECHANISM_MOTOR = (36 + 0.000073 * 533**2, -653, -0.000025 * 533**2 - 17)
WATER = []
CLEAR_AT = {}
for row in range(4):
    for column in range(12):
        y = -525 + 94 * column + 17 * ((row + column) % 2)
        z = 877 + 63 * row + 12 * ((column + 3 * row) % 3)
        x = 558 - 0.000135 * y**2 - (z - 822 + 0.000056 * y**2) * 0.49 + 10
        key = f"drop_{row}_{column}"
        SOURCE += f"{key} = water_drop\n"
        WATER.append(m(key, at=(x, y, z)))
        for _, pivot, height in WIPER_POSITIONS:
            across = pivot - y
            up = (z - height) / cos(26.4 * pi / 180)
            radius = sqrt(across**2 + up**2)
            angle = degrees(atan2(up, across) - asin(min(1, 51 / radius)))
            if 84 < radius < 358 and 0 <= angle <= 106:
                CLEAR_AT[key] = angle


ITEMS = {
    "Off-centre wiper pin": PIN,
    "Large wiper gear": GEAR,
    "Wiper rod and slider": ROD,
    "Wiper motor": MOTOR,
    "Curved wiper tube": [m("curved_wiper_tube")],
    "Toothed wiper cable": [m("rack_wire"), m("loose_rack_teeth")],
    "Wiper gear": WHEELBOX,
    "Wiper arm and blade": WIPE,
    "Gear awaiting its connecting rod": [*GEAR, *PIN],
    "Undriven wiper linkage": [*GEAR, *PIN, *ROD],
    "Push-pull wiper motor": [*GEAR, *PIN, *ROD, *MOTOR],
    "Cable awaiting its wiper gears": [*TUBES, *RACK],
    "Bare wiper shafts": [
        *TUBES,
        *RACK,
        *(r("Wiper gear", at=(6.3, y, -3)) for y in (-250, 250)),
    ],
    "Wipers awaiting their motor": [r("Bare wiper shafts"), *MECHANISM_WIPERS],
    "Windscreen wiper assembly": [
        r("Wipers awaiting their motor"),
        r("Push-pull wiper motor", at=MECHANISM_MOTOR),
    ],
    "Roadster with dry windscreen": [r("26:Fastened roadster roof"), *MOUNTED_WIPERS],
    "Roadster body": [r("Roadster with dry windscreen"), *WATER],
}
SCALE = {name: 0.24 for name in ITEMS}
for item in ("Roadster body", "Roadster with dry windscreen"):
    SCALE[item] = PX
for item in (
    "Off-centre wiper pin",
    "Large wiper gear",
    "Wiper rod and slider",
    "Wiper motor",
    "Gear awaiting its connecting rod",
    "Undriven wiper linkage",
    "Push-pull wiper motor",
):
    SCALE[item] = 0.68
SCALE["Off-centre wiper pin"] = 3.1
VIEWS = {"Roadster body": (7, -4, 5)}
HIGHLIGHTS = {
    "Gear awaiting its connecting rod": ["wiper_pin"],
    "Undriven wiper linkage": ["motor_crank_rod", "motor_slider"],
    "Cable awaiting its wiper gears": [part.name for part in TUBES],
    "Bare wiper shafts": ["Wiper gear"],
}
REWARDS = {"Push-pull wiper motor": 2.5, "Windscreen wiper assembly": 3, "Roadster body": 3}


def motion(reward, name, t):
    turns = 2 if reward == "Windscreen wiper assembly" else 1
    theta = 2 * pi * t * turns
    # The slider lies on the guide axis, one fixed rod length from the pin.
    x = -25 * sin(theta)
    y = 25 * cos(theta)
    travel = y + sqrt(95**2 - x**2) - 120
    stroke = -travel / 50
    if name.startswith("blade_"):
        # The entire installed wheelbox is inclined to the windscreen.
        return turn("Z", -106 * stroke)
    if name in CLEAR_AT and (106 * stroke >= CLEAR_AT[name] or 0.5 <= t < 0.95):
        return stretch((0.001, 0.001, 0.001), pivot=(480, 0, 990))
    if name in ("large_wiper_gear", "wiper_pin"):
        return turn("Z", 360 * t * turns)
    if name == "motor_screw":
        # One start of the worm advances one of the 46 wheel teeth.
        return turn("X", -46 * 360 * t * turns, pivot=(0, -65, 0))
    if name == "motor_slider":
        return slide((0, travel, 0))
    if name in {part.name for part in RACK}:
        # Translate along the quadratic conduit, including the exposed coils.
        pose = slide((0, travel, 0))
        for row, curvature in ((0, 0.000073), (2, -0.000025)):
            pose[row, 1] = 2 * curvature * travel
            pose[row, 3] = curvature * travel**2
        return pose
    if name == "motor_crank_rod":
        return slide((x, y - 25, 0)) @ turn("Z", degrees(asin(x / 95)), (0, 25, 17))
    if name == "wheelbox_gear":
        return turn("Z", -106 * stroke)


SCALE["Wiper gear"] = 0.74
ITEMS["Open tourer"] = [r("26:Roadster without a roof"), *MOUNTED_WIPERS]
