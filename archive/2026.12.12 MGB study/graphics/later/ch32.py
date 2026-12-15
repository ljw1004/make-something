"""Lucas-style charging circuit, adjustable light fittings and cloth-bound harness."""

from math import acos, atan2, cos, hypot, pi, sin, tau

from later.workshop import m, placement, r, slide, stretch, turn

SOURCE = """
def electrical_black(p) = p | smooth(34) | mat("black electrical enamel",
 color=(.075,.082,.086),metallic=.15,roughness=.55)
def chrome_lamp(p) = p | smooth(40) | mat("polished chrome",
 color=(.76,.81,.82),metallic=.94,roughness=.16)
def stop_red(p) = p | smooth(38) | mat("red lamp ruby",
 color=(.62,.041,.028),metallic=.18,roughness=.22)
def lit_red(p) = p | smooth(45) | mat("lit red warning bulb",
 color=(1,.19,.09),metallic=.13,roughness=.18)
def harness(p) = p | smooth(39) | mat("braided black loom",
 color=(.084,.101,.110),metallic=.04,roughness=.81)
def green_wire(p) = p | smooth(40) | mat("green wire insulation",color=(.12,.47,.22),roughness=.51)
def white_wire(p) = p | smooth(40) | mat("white wire insulation",color=(.73,.74,.60),roughness=.56)
def brown_wire(p) = p | smooth(40) | mat("brown wire insulation",color=(.47,.22,.088),roughness=.56)
def lamp_glass(p) = p | smooth(45) | mat("fluted optical glass",
 color=(.73,.79,.77),metallic=.36,roughness=.20)

dynamo_iron_case = iron(pipe(53,46,147,z0=-96,segs=90)
 | cut(box(167,103,75,at=(-87,-36,29)) | rot(0,0,15))
 | rot(0,90,0))
dynamo_pole = iron(revolve([(43,-85),(47,-85),(47,42),(41,42),(39,32),
 (39,-74),(43,-85)],segs=64) | intersect(box(31,51,131,at=(43,0,-20)))
 | rot(0,90,0))
dynamo_field_coil = copper(tube([(-38,-37,-23),(-52,-33,-10),(-56,-31,18),
 (-42,-33,30),(29,-35,30),(45,-34,22),(54,-30,3),(48,-29,-17),(35,-34,-23),
 (-38,-37,-23)],r=5.9))
dynamo_case_mounts = iron(box(23,75,13,at=(-73,0,-50)) | bevel(all,4)
 | add(box(26,75,14,at=(37,0,-50)) | bevel(all,4)))
dynamo_spindle = metal(revolve([(0,-130),(11,-130),(11,-110),(9,-110),(9,90),
 (6,95),(6,106),(0,106)],segs=60) | rot(0,90,0))
dynamo_armature = iron(gear(14,m=4.95,h=110,bore=9) | move(0,0,-26) | rot(0,90,0))
dynamo_armature_winding = copper(tube([(-84,0,24),(-83,3,33),(-71,4,36),
 (14,4,36),(30,1,34),(43,-2,26),(53,-3,15)],r=4.8))
dynamo_commutator_base = ivory(pipe(20,8.5,29,z0=57,segs=72) | rot(0,90,0))
dynamo_commutator_bar = copper(extrude2d([(15,-2.1),(21,-2.1),(22,-1.6),
 (22,1.6),(21,2.1),(15,2.1)],58,85) | rot(0,90,0))
dynamo_drive_end = alloy(cyl(51,12,z0=-108,segs=80)
 | cut(cyl(9.5,20,z0=-112,segs=48)) | rot(0,90,0))
dynamo_pulley = metal(revolve([(7,-130),(35,-130),(37,-127),(33,-121),(28,-119),
 (27,-116),(33,-112),(37,-108),(37,-105),(8,-105),(7,-130)],segs=72) | rot(0,90,0))
dynamo_brush_plate = alloy(pipe(53,40,13,z0=48,segs=84)
 | cut(box(115,68,35,at=(-10,-32,55)))
 | add(box(7,64,9,at=(0,0,60)))
 | rot(0,90,0))
dynamo_bearing_end = alloy(pipe(15,9.3,9,z0=85,segs=56) | rot(0,90,0))
dynamo_brush_holder = brass(box(26,14,14,at=(71,-37,0)) | bevel(all,2)
 | cut(box(17,15,10,at=(71,-39,0))))
dynamo_brush = electrical_black(box(17,13,9,at=(71,-26,0)) | bevel(all,1))
dynamo_brush_spring = metal(thread(4.2,5.7,3.5,4) | rot(90,0,0) | move(70,-41,0))
dynamo_terminal = brass(cyl(4.7,11,segs=36,z0=-5) | rot(0,90,0) | move(65,31,28)
 | add(box(8,7,2.4,at=(71,32,28))))
control_base = electrical_black(box(34,121,82) | bevel(all,7,segs=2))
control_cover = electrical_black(box(62,110,61,at=(24,0,8)) | bevel(all,10,segs=3))
control_terminals = brass(box(13,9,13,at=(24,-45,-37)) | bevel(all,1)
 | array(5,step=(0,22,0)))
control_fasteners = metal(cyl(4.5,5,z0=-2.5,segs=28) | rot(0,90,0) | move(56,-49,10)
 | add(cyl(4.5,5,z0=-2.5,segs=28) | rot(0,90,0) | move(56,49,10)))

headlight_reflector = chrome_lamp(revolve([(0,-63),(13,-62),(39,-53),(63,-35),
 (81,-12),(87,0),(86,7),(81,7),(80,3),(75,-10),(58,-28),(35,-46),
 (13,-54),(0,-55),(0,-63)],segs=112))
headlight_sealed_rim = chrome_lamp(revolve([(82,-5),(91,-5),(94,0),(93,8),
 (91,12),(87,15),(83,13),(83,9),(86,6),(85,1),(82,-5)],segs=112))
headlight_lens = lamp_glass(revolve([(0,7),(85,7),(85,10),(81,14),
 (68,20),(48,23),(22,26),(0,27)],segs=124))
def ridge(i) = tube([(i,-sqrt(70*70-i*i),21-.0012*i*i),
 (i,0,27-.00085*i*i),(i,sqrt(70*70-i*i),21-.0012*i*i)],r=.8)
headlight_ridges = lamp_glass(ridge(-60) | add(ridge(-48)) | add(ridge(-36))
 | add(ridge(-24)) | add(ridge(-12)) | add(ridge(0)) | add(ridge(12))
 | add(ridge(24)) | add(ridge(36)) | add(ridge(48)) | add(ridge(60)))
headlight_bulb = glass(revolve([(0,-61),(8,-60),(13,-43),(13,-21),(10,-9),
 (6,-3),(0,-3)],segs=56))
headlight_connector = electrical_black(box(26,22,12,at=(0,0,-64)) | bevel(all,3))
headlight_pins = brass(box(4,3,14,at=(-8,-4,-73)) | add(box(4,3,14,at=(8,-4,-73)))
 | add(box(11,3,4,at=(0,7,-76))))
headlight_mount_bowl = electrical_black(revolve([(0,-78),(25,-78),(62,-65),
 (85,-40),(101,-8),(105,0),(105,6),(96,7),(94,0),(94,-7),
 (79,-36),(57,-57),(24,-69),(0,-69),(0,-78)],segs=108)
 | cut(box(140,121,92,at=(84,-51,-38))))
headlight_cradle = metal(pipe(99,92,15,z0=-8,segs=104)
 | cut(box(54,102,24,at=(84,-51,-1))))
headlight_adjuster = metal(revolve([(0,-20),(3,-20),(3,15),(7,15),(7,18),
 (0,18)],segs=40) | cut(box(13,1.8,4,at=(0,0,18))))
headlight_mount_spring = metal(thread(4.1,6.4,4.5,6) | move(0,0,-20))

def rear_shape(w,h) = [(-w+10,-h),(w-10,-h),(w,-h+10),(w-3,h-21),
 (w-10,h-5),(w-20,h),(-w+20,h),(-w+10,h-4),(-w+3,h-19),(-w,-h+10)]
tail_chrome_rim = chrome_lamp(loft([(-7,rear_shape(48,98)),
 (3,rear_shape(50,101)),(14,rear_shape(47,97))]))
tail_lens_red = stop_red(loft([(12,rear_shape(39,92)),(23,rear_shape(37,91)),
 (37,rear_shape(34,87)),(43,rear_shape(28,83))]) | cut(box(48,78,66,at=(31,-38,33))))
tail_lens_full = stop_red(loft([(12,rear_shape(39,92)),(23,rear_shape(37,91)),
 (37,rear_shape(34,87)),(43,rear_shape(28,83))]))
tail_lens_divider = chrome_lamp(box(76,4,2.1,at=(0,18,40)) | bevel(all,1))
tail_bulb_socket = brass(pipe(15,10,18,z0=13,segs=48) | move(0,-41,0))
tail_bulb = glass(sphere(14) | scale(.85,1,1.13) | move(0,-39,33))
tail_filaments = copper(tube([(-8,-43,42),(-6,-48,46),(-3,-45,47),(0,-46,46),
 (3,-44,45),(6,-46,46),(8,-43,42)],r=1)
 | add(tube([(-8,-34,43),(-5,-32,47),(-2,-34,49),(1,-32,46),
 (4,-33,46),(8,-31,42)],r=1)))

main_loom = harness(tube([(1702,-591,671),(1568,-520,584),(1227,-470,579),
 (960,-444,602),(752,-449,685),(643,-445,728),(554,-467,715),
 (433,-572,631),(174,-618,449),(-273,-623,414),(-669,-618,432),
 (-958,-504,505),(-1310,-496,486),(-1578,-547,488),(-1799,-599,568)],r=12))
headlamp_feeder = harness(tube([(1702,-591,671),(1648,-528,555),(1670,-318,525),
 (1681,55,523),(1674,351,536),(1668,536,561),(1702,599,666)],r=10))
tail_feeder = harness(tube([(-1799,-599,568),(-1811,-478,473),(-1817,-288,465),
 (-1814,0,458),(-1811,288,465),(-1811,478,473),(-1799,599,568)],r=8))
dashboard_feeder = harness(tube([(643,-445,728),(543,-405,752),(480,-258,802),
 (478,-26,801),(486,218,782),(506,444,741)],r=11))
headlamp_branch = white_wire(tube([(1702,-592,666),(1705,-595,689),(1732,-601,695)],r=4.5)
 | add(tube([(1702,599,667),(1706,599,689),(1732,601,694)],r=4.5)))
rear_lamp_branch = green_wire(tube([(-1799,-599,568),(-1824,-607,605),(-1838,-648,644)],r=4.5)
 | add(tube([(-1799,599,568),(-1824,607,605),(-1838,648,644)],r=4.5)))
dashboard_ends = green_wire(tube([(501,425,746),(472,450,752),(462,472,772)],r=4.6)
 | add(tube([(481,216,785),(458,214,810),(441,215,837)],r=4.7))
 | add(tube([(479,-264,800),(456,-268,807),(447,-293,838)],r=4.7)))
fuse_box = electrical_black(box(46,104,67) | bevel(all,8,segs=2))
fuse_links = metal(cyl(6,49,z0=-25,segs=34) | rot(90,0,0)
 | move(26,0,-18) | add(cyl(6,49,z0=-25,segs=34) | rot(90,0,0) | move(26,0,14)))

warning_lamp_holder = metal(revolve([(0,-28),(9,-28),(10,-23),(10,1),
 (14,1),(14,5),(11,7),(0,7)],segs=54))
warning_lamp_lens = stop_red(revolve([(0,4),(10,4),(10,7),(8,10),(0,11)],segs=56))
warning_lamp_wire = brown_wire(tube([(-5,0,-23),(-13,-5,-43),(-25,-3,-65)],r=2.7)
 | add(tube([(4,0,-23),(4,7,-43),(26,15,-57)],r=2.7)))
warning_glow = lit_red(sphere(12.5) | scale(1,1,.34))
charge_leads = brown_wire(tube([(65,31,28),(102,39,29),(127,86,3),(133,116,-32)],r=4.5)
 | add(tube([(65,32,21),(97,47,13),(118,77,-5),(132,139,-34)],r=3.4)))
warning_leads = white_wire(tube([(135,143,-32),(179,144,-18),(206,125,20),
 (199,94,43),(197,87,57)],r=3.5)
 | add(tube([(135,165,-32),(192,166,-18),(219,131,21),(207,94,46),(202,87,50)],r=3)))
# The cloth-bound trunk is laid in a continuous flat coil on the bench.
def bench_turn(i) = (166*cos(i*pi/36),83*sin(i*pi/36),10+0.255*i)
bench_loom = harness(tube([bench_turn(i) for i in range(253)],r=8.5))
bench_lighting_front = harness(tube([(166,0,10),(162,-40,11),(123,-61,17),
 (57,-73,20),(0,-79,19),(-64,-80,18),(-118,-89,17)],r=7.8))
bench_lighting_back = harness(tube([(-166,0,74),(-169,36,70),(-133,63,57),
 (-84,74,35),(0,79,21),(65,77,22),(109,88,25)],r=7.8))
bench_fuse_branch = harness(tube([(152,34,53),(128,32,51),(88,21,36),
 (61,13,27),(28,13,26)],r=6.8))
bench_terminal = brass(revolve([(0,-7),(5,-7),(5,-2),(4,0),(3.5,12),(0,12)],segs=28))
bench_ferrule = rubber(pipe(7.5,3.5,15,z0=-13,segs=32))
bench_charging_branch = brown_wire(tube([(32,14,28),(105,38,47),(172,54,44),
 (218,67,29),(308,81,22),(428,91,23),(543,76,22)],r=4.8))
bench_lane_band = pipe(9.6,8,11,z0=-5.5,segs=28) | mat("ochre loom tape",color=(.51,.31,.12),roughness=.78)
# The two free battery terminals return to the fuse box and the earth lead.
battery_feed = brown_wire(tube([(-351,88,88),(-316,94,112),(-276,91,108),
 (-218,50,89),(-171,-4,91),(-109,-29,78),(-45,-18,75),(-16,0,54)],r=5.7))
battery_earth = electrical_black(tube([(-351,14,88),(-323,-10,119),(-283,-42,104),
 (-236,-65,92),(-179,-63,70),(-114,-45,44),(-43,-25,29),(-9,-19,28)],r=5.7))
diagram_feed = brass(sphere(8.6))
diagram_current = brass(sphere(5.2))
diagram_voltage = red(sphere(5.5))
"""

EYE = (4, -8, 5)
PX = 0.53
HEAD_ROT = (90, 0, 90)
TAIL_ROT = (90, 0, -90)
# Leave the space inside the dynamo for the oil hoses and filter head.
DYNAMO_MOUNT = (818, -265, 535)
CONTROL_MOUNT = (690, -449, 686)
WARNING_LAMP_MOUNT = (339, -442, 707)
HEADLIGHT_CENTRES = [(1771, y, 692) for y in (-599, 599)]
TAIL_LAMP_CENTRES = [(-1847, y, 650) for y in (-650, 650)]

# All grooves share the X=935 belt plane. Use the two outer tangencies
# at each pulley, so neither straight span cuts into the smaller pulleys.
PULLEYS = ((0, 409, 51.55), (-20, 612, 38.6625), (*DYNAMO_MOUNT[1:], 31.75))


def belt_outline(offset):
    points = []
    normals = []
    for (y, z, radius), (v, w, other) in zip(PULLEYS, PULLEYS[1:] + PULLEYS[:1]):
        normals.append(atan2(w - z, v - y) - acos((radius - other) / hypot(v - y, w - z)))
    for i, (y, z, radius) in enumerate(PULLEYS):
        start = normals[i - 1]
        sweep = (normals[i] - start) % tau
        for j in range(25):
            a = start + sweep * j / 24
            points.append((round(y + (radius + offset) * cos(a), 4), round(z + (radius + offset) * sin(a), 4)))
    return points


SOURCE += f"""
fitted_belt = rubber(extrude2d({belt_outline(1.85)},-2.7,2.7,holes=[{belt_outline(-1.85)}])
 | rot(0,90,0) | rot(90,0,0) | move(935,0,0))
dynamo_support = iron(tube([(781,-265,485),(788,-232,485),(816,-196,485),(816,-135,485),(816,-85,512)],r=10)
 | add(tube([(891,-265,485),(891,-140,485),(853,-87,505)],r=10)))
dynamo_cables = brown_wire(tube([(753,-296,563),(712,-298,571),(687,-331,554),
 (668,-405,602),(714,-494,649)],r=4.5)
 | add(tube([(753,-296,556),(712,-298,560),(687,-331,544),(669,-405,593),(714,-472,649)],r=3.4)))
ignition_branch = white_wire(tube([(714,-450,649),(741,-455,681),(645,-444,728),
 (548,-421,753),(491,-419,733),(367,-442,704)],r=3)
 | add(tube([(367,-442,710),(482,-445,710),(488,-417,750),(543,-405,752)],r=3)))
"""

CASE = [m("dynamo_iron_case"), m("dynamo_case_mounts"), m("dynamo_drive_end")]
CASE += [
    m(name, rot=(a, 0, 0))
    for a in (0, 180)
    for name in (
        "dynamo_pole",
        "dynamo_field_coil",
    )
]
ROTOR = (
    [
        m(name)
        for name in (
            "dynamo_spindle",
            "dynamo_armature",
            "dynamo_commutator_base",
            "dynamo_pulley",
        )
    ]
    + [m("dynamo_armature_winding", rot=(i * 180 / 7, 0, 0)) for i in range(14)]
    + [m("dynamo_commutator_bar", rot=(i * 360 / 24, 0, 0)) for i in range(24)]
)
BRUSHES = [m(name) for name in ("dynamo_brush_plate", "dynamo_bearing_end", "dynamo_terminal")] + [
    m(name, rot=(a, 0, 0))
    for a in (0, 180)
    for name in (
        "dynamo_brush_holder",
        "dynamo_brush",
        "dynamo_brush_spring",
    )
]
CONTROL = [
    m(name) for name in ("control_base", "control_cover", "control_terminals", "control_fasteners")
]
CHARGE_CONTROL = (111, 144, 5)
HEADLIGHT = [
    m(name)
    for name in (
        "headlight_reflector",
        "headlight_sealed_rim",
        "headlight_lens",
        "headlight_ridges",
        "headlight_bulb",
        "headlight_connector",
        "headlight_pins",
    )
]
BOWL = [
    m("headlight_mount_bowl"),
    m("headlight_cradle"),
    m("headlight_mount_spring", at=(45, -84, 3)),
] + [m("headlight_adjuster", at=(x, y, 1)) for x, y in ((-93, 0), (0, 93))]
TAIL = [
    m(name)
    for name in (
        "tail_chrome_rim",
        "tail_lens_red",
        "tail_lens_divider",
        "tail_bulb_socket",
        "tail_bulb",
        "tail_filaments",
    )
]
TAIL_COMPLETE = [m("tail_lens_full") if p.name == "tail_lens_red" else p for p in TAIL]
FRONT_SET = [r("Adjustable headlight", at=pos, rot=HEAD_ROT) for pos in HEADLIGHT_CENTRES]
REAR_SET = [r("Fitted rear lamp", at=pos, rot=TAIL_ROT) for pos in TAIL_LAMP_CENTRES]
DASHBOARD_BRANCH = [m("dashboard_feeder"), m("dashboard_ends")]
FUSE_BOX = [m(name, at=(680, -424, 695)) for name in ("fuse_box", "fuse_links")]
LOOM = (
    [
        m(name)
        for name in (
            "main_loom",
            "headlamp_feeder",
            "tail_feeder",
            "headlamp_branch",
            "rear_lamp_branch",
        )
    ]
    + DASHBOARD_BRANCH
    + FUSE_BOX
)
# The fitted lighting references above retain their body positions. On the
# bench the same lamps meet the short branches of the coiled trunk.
BENCH_FRONT_ROT = (31, 0, 0)
BENCH_REAR_ROT = (-26, 0, 0)
BENCH_FRONT = [
    r("Adjustable headlight", at=(x, -158, 73), rot=BENCH_FRONT_ROT) for x in (-114, 114)
]
BENCH_REAR = [
    r("Fitted rear lamp", at=(x, 157, 42), rot=BENCH_REAR_ROT) for x in (-106, 106)
]
LOOM_BUNDLE = [m(name) for name in (
    "bench_loom", "bench_lighting_front", "bench_lighting_back", "bench_fuse_branch",
)] + [
    m(name, at=(0, 13, 26)) for name in ("fuse_box", "fuse_links")
] + [m("bench_lane_band", at=(x, 0, z), rot=(90, 0, 0)) for x, z in (
    (166, 28.4), (-166, 56),
)]
FRONT_CONNECTORS = []
REAR_CONNECTORS = []
for end, fittings, connectors, terminal_xyz, feet in (
    ("front", BENCH_FRONT, FRONT_CONNECTORS, (0, 0, -76), ((-118, -89, 17), (123, -61, 17))),
    ("rear", BENCH_REAR, REAR_CONNECTORS, (0, -54, -8), ((-133, 63, 57), (109, 88, 25))),
):
    for i, (fitting, foot) in enumerate(zip(fittings, feet)):
        x, y, z = (placement(fitting) @ (*terminal_xyz, 1))[:3]
        for j, (finish, shift) in enumerate((("green_wire", -5), ("brown_wire", 5))):
            name = f"bench_{end}_lead_{i}_{j}"
            shoulder = (x + shift, 0.55 * foot[1] + 0.45 * y, max(foot[2], z) + 7)
            tip = (x + shift, y, z)
            SOURCE += (
                f"{name} = {finish}(tube([{foot},"
                f"({shoulder[0]:.2f},{shoulder[1]:.2f},{shoulder[2]:.2f}),"
                f"({tip[0]:.2f},{tip[1]:.2f},{tip[2]:.2f})],r=2.7))\n"
            )
            LOOM_BUNDLE.append(m(name))
        connector_rot = (80 if end == "front" else -75, 0, 0)
        connectors.extend(m(name, at=(x, y, z), rot=connector_rot) for name in (
            "bench_terminal", "bench_ferrule",
        ))
WARNING = [m(name) for name in ("warning_lamp_holder", "warning_lamp_lens", "warning_lamp_wire")]
# Recall the starter's linked supply in this demonstration only.
for kind in ("diagram_current", "diagram_voltage", "diagram_feed"):
    for i in range(7):
        SOURCE += f"{kind}_{i} = {kind}\n"
CURRENTS = [m(f"{kind}_{i}") for kind in ("diagram_current", "diagram_voltage") for i in range(7)]
DIAGRAM_POSITION = (410, -40, 54)
DIAGRAM = [
    r("Charging circuit", at=DIAGRAM_POSITION),
    *[m(p.name, at=DIAGRAM_POSITION) for p in CURRENTS],
    m("bench_charging_branch"),
    r("09:12-volt supply", at=(-401, 44, 451), rot=(0, 0, 180)),
    m("battery_feed"), m("battery_earth"),
    *[m(f"diagram_feed_{i}") for i in range(7)],
]

ITEMS = {
    "Dynamo outer casing": CASE,
    "Dynamo rotor": ROTOR,
    "Carbon brushes and end plate": BRUSHES,
    "Charge control box": CONTROL,
    "Dipping headlight": HEADLIGHT,
    "Adjustable lamp bowl": BOWL,
    "Brake and tail lamp": TAIL,
    "Main wiring bundle": [*LOOM_BUNDLE, *FRONT_CONNECTORS, *REAR_CONNECTORS],
    "Red warning lamp": WARNING,
    "Rotor in dynamo casing": [*CASE, *ROTOR],
    "Dynamo": [
        r("Rotor in dynamo casing"),
        *BRUSHES,
    ],
    "Charging circuit without a warning lamp": [
        r("Dynamo"),
        r("Charge control box", at=CHARGE_CONTROL),
        m("charge_leads"),
    ],
    "Adjustable headlight": [*BOWL, *HEADLIGHT],
    "Fitted rear lamp": TAIL_COMPLETE,
    "Harness awaiting tail lamps": [*LOOM_BUNDLE, *BENCH_FRONT, *REAR_CONNECTORS],
    "Harness awaiting headlights": [*LOOM_BUNDLE, *FRONT_CONNECTORS, *BENCH_REAR],
    "Front and rear light wiring": [*LOOM_BUNDLE, *BENCH_FRONT, *BENCH_REAR],
    "Charging circuit": [
        r("Charging circuit without a warning lamp"),
        m("warning_leads"),
        *[m(n, at=(219, 87, 67), rot=(0, 55, 0)) for n in ("warning_lamp_holder", "warning_lamp_lens")],
    ],
    "Wiring harness": [r("Front and rear light wiring"), *DIAGRAM],
    "Mounted headlights": FRONT_SET,
    "Mounted rear lamps": REAR_SET,
    "Engine bay harness": [
        *LOOM,
        r("Charge control box", at=CONTROL_MOUNT),
        r("Dynamo", at=DYNAMO_MOUNT, rot=(0, 0, 180)),
        m("dynamo_support"),
        m("dynamo_cables"),
        m("fitted_belt"),
        m("ignition_branch"),
    ],
    "Dashboard loom": DASHBOARD_BRANCH,
    "Dashboard warning lamp": [
        m(n, at=WARNING_LAMP_MOUNT, rot=TAIL_ROT) for n in ("warning_lamp_holder", "warning_lamp_lens")
    ],
}
SCALE = {
    name: 0.26
    for name in (
        "Main wiring bundle",
        "Harness awaiting tail lamps",
        "Harness awaiting headlights",
        "Front and rear light wiring",
        "Wiring harness",
    )
}
SCALE.update(
    {
        "Red warning lamp": 1.20,
        "Charge control box": 0.65,
        "Dipping headlight": 0.73,
        "Adjustable lamp bowl": 0.73,
        "Adjustable headlight": 0.73,
        "Brake and tail lamp": 0.73,
    }
)
VIEWS = {name: (2, -3, 9) for name in SCALE if SCALE[name] == 0.26}
VIEWS.update(
    {
        name: (4, -4, 9)
        for name in (
            "Dipping headlight",
            "Adjustable lamp bowl",
            "Adjustable headlight",
            "Brake and tail lamp",
        )
    }
)
UNMARKED = ("Front and rear light wiring",)
REWARDS = {"Dynamo": 3, "Charging circuit": 5, "Wiring harness": 5}
ITEMS["Charging circuit"] += [m("warning_glow", at=(226, 87, 72), rot=(0, 55, 0))]
ROTOR_NAMES = {p.name for p in ROTOR}
CURRENT_PATH = (
    (65, 31, 28),
    (102, 39, 29),
    (127, 86, 3),
    (135, 143, -32),
    (179, 144, -18),
    (206, 125, 20),
    (199, 94, 43),
    (197, 87, 57),
    (226, 87, 72),
)
VOLTAGE_PATH = tuple(
    tuple(a - b for a, b in zip(point, DIAGRAM_POSITION))
    for point in ((32, 14, 28), (105, 38, 47), (172, 54, 44), (218, 67, 29),
                  (308, 81, 22), (428, 91, 23), (543, 76, 22))
)


FEED_PATH = (
    (-351, 88, 88), (-316, 94, 112), (-276, 91, 108), (-218, 50, 89),
    (-171, -4, 91), (-109, -29, 78), (-45, -18, 75), (-16, 0, 54),
)


def motion(reward, name, t):
    if reward == "Wiring harness":
        # Pause at the battery-only stage, then accelerate and slow smoothly.
        # Integrate a raised cosine speed curve for exactly two turns.
        phase = min(1., max(0., (t - .12) / .76))
        driven = (1 - cos(tau * phase)) / 2
        if name in ROTOR_NAMES:
            return turn("X", 720 * (phase - sin(tau * phase) / tau))
    else:
        driven = (1 - cos(2 * pi * t)) / 2
    if name in ROTOR_NAMES:
        return turn("X", 360 * (t - sin(2 * pi * t) * 0.115))
    if name == "warning_glow":
        size = max(0.001, (1 - driven) ** 2)
        return stretch((size, size, size), (226, 87, 72))
    if name.startswith(("diagram_current_", "diagram_voltage_", "diagram_feed_")):
        # Dots show the path of energy. Before cut-in the batteries supply
        # the lamps. Once charging, follow the generator back to the pair.
        if name.startswith("diagram_feed_"):
            path = FEED_PATH if driven < .5 else FEED_PATH[::-1]
            size = abs(1 - 2 * driven)
        elif name.startswith("diagram_voltage_"):
            path = VOLTAGE_PATH[::-1]
            size = driven
        else:
            path = CURRENT_PATH
            size = 1 - driven
        i = int(name.rsplit("_", 1)[1])
        p = (2 * t + i / 7) % 1 * (len(path) - 1)
        k = min(int(p), len(path) - 2)
        position = tuple(a + (b - a) * (p - k) for a, b in zip(path[k], path[k + 1]))
        size = max(.001, size)
        return slide(position) @ stretch((size, size, size))
