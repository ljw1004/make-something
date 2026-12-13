from math import radians

from later.ch09 import circle, tooth_profile
from later.workshop import m, r, turn

AXIS = (0, 90, 0)
LAY_Z = -76
INPUT_X = -201
THIRD_X = -277
SECOND_X = -352
FIRST_X = -425
OUTPUT_X = -539
NEAR_PRONG = -15


def helical(name, count, radius, width, bore, twist=11, material="metal", phase=0):
    # A loft resamples the tooth outline. Sweep that outline along the axis
    # so the teeth and the pitch at which the two gears meet are preserved.
    profile = tooth_profile(count, radius - 1.45, radius + 1.65, radians(phase - twist / 2))
    if not twist:
        return f"{name} = {material}(extrude2d({profile},{-width / 2},{width / 2},holes=[{circle(bore)}]))\n"
    rail = [(0, 0, width * (i / 4 - 0.5)) for i in range(5)]
    return (
        f"{name} = {material}(sweep({profile},{rail},twist={twist}) | "
        f"cut(cyl({bore},{width + 4},z0={-width / 2 - 2},segs=72)))\n"
    )


SOURCE = """
# Flared bellhousing, shallow visible side of the inspection section, and rear bearing wall.
def gearbox_window(p) = p | cut(box(567,178,220,at=(-102,-68,104)))
bell = alloy(gearbox_window(revolve([(136,0),(157,0),(159,-7),(157,-16),(150,-17),(144,-29),
  (130,-89),(100,-148),(87,-176),(71,-185),(24,-185),(24,-169),(69,-169),
  (77,-161),(90,-138),(119,-83),(133,-26),(136,-12),(136,0)],segs=100)
  | rot(0,90,0)))
def case_outline(ry,lo,hi,c) = [(-ry+c,lo),(ry-c,lo),(ry,lo+c),(ry,hi-c),
  (ry-c,hi),(-ry+c,hi),(-ry,hi-c),(-ry,lo+c)]
_case = loft([(-539,case_outline(66,-122,69,22)),(-523,case_outline(87,-135,79,22)),
  (-481,case_outline(98,-137,77,21)),(-210,case_outline(97,-132,76,19)),
  (-178,case_outline(83,-121,70,21))]) | rot(0,90,0) | rot(-90,0,0)
# Open the near side to the sump lip, including the near halves of the
# end walls. The far bearing seats and the bottom still locate both shafts.
def case_section(p) = p | cut(box(375,164,201,at=(-352,-80,-18)))
case = alloy(case_section(box(352,181,217,at=(-352,0,-29))
  | cut(box(326,165,195,at=(-352,0,-19)))
  | cut(box(314,190,43,at=(-352,0,77))))
  | cut(cyl(25,380,z0=-190,segs=64) | rot(0,90,0) | move(-352,0,0))
  | cut(cyl(13,380,z0=-190,segs=56) | rot(0,90,0) | move(-352,0,-76)))
case_rail = metal(box(316,10,5,at=(-353,84,79)))
case_rib = alloy(extrude2d([(-11,-132),(12,-132),(8,-108),(9,-44),(4,-22),(-5,-22),(-9,-60)],-5,5)
 | rot(90,0,0) | move(0,89,0))
bell_bolt = metal(cyl(6.5,6,z0=-3,segs=6) | rot(0,90,0))
front_bearing = metal(pipe(27,12,7,z0=-3.5,segs=64))
reverse_boss = alloy(pipe(16,10,34,z0=-17,segs=52))
end_bearing = metal(pipe(28,14.5,9,z0=-4.5,segs=64))
bearing_mark = ivory(box(11,2.4,2.4))
fixed_layshaft = metal(revolve([(0,-199),(11.8,-199),(12.5,-196),(12.5,170),(11.7,174),
  (0,174)],segs=64) | cut(box(28,27,5,at=(0,-13.5,-192))))
cluster_tube = iron(revolve([(12.9,-159),(18,-159),(19,-153),(19,-54),(27,-51),
  (27,12),(29,16),(29,100),(31,105),(31,151),(12.9,151),(12.9,-159)],segs=64))
roller = metal(cyl(1.85,15,z0=-7.5,segs=24))
gear_cone_second = metal(revolve([(15.3,-22),(26,-22),(31,-12),(31,2),
  (15.3,2),(15.3,-22)],segs=60))
gear_cone_third = metal(revolve([(14.7,3),(26,3),(26,12),(23,21),
  (14.7,21),(14.7,3)],segs=60))
input_cone = metal(revolve([(0,-23),(25,-23),(30,-13),(31,3),(16,8),(13,14),(13,199),
  (11.8,216),(8,216),(8,222),(0,222)],segs=64))
output_shaft = metal(revolve([(0,-250),(10,-250),(10.5,-247),(10.5,-192),(13.5,-192),(14.2,-186),(14.2,-117),(14.2,-91),(15.2,-87),
  (15.2,-31),(16.4,-28),(16.4,34),(14.4,40),(14.4,111),(12,118),(12,135),
  (8.5,139),(8.5,143),(0,143)],segs=72))
reverse_pin = metal(revolve([(0,-70),(9.8,-70),(10,-67),(10,22),(13,22),
  (13,27),(0,28)],segs=54))
SPLINE_TIP = 14
""" + "".join(
    (
        helical("cluster_constant", 42, 42, 22, 12.9, -12, phase=3.2),
        helical("cluster_third", 36, 36, 23, 12.9, -12, phase=3.7),
        helical("cluster_second", 29, 29, 21, 12.9, -12, phase=5.2),
        helical("cluster_first", 22, 22, 24, 12.9, 0, phase=5),
        helical("second", 47, 47, 22, 15.3, 12),
        helical("third", 40, 40, 23, 14.7, 12),
        helical("input", 34, 34, 23, 13.1, 12),
        helical("dogs_second", 26, 29, 6, 16, 0),
        helical("dogs_third", 25, 28, 6, 15.5, 0),
        helical("dogs_input", 25, 28, 6, 15.5, 0),
        helical("input_spline", 17, 15, 64, 12.4, 0),
        helical("carrier_spline", 20, 12, 27, 9.8, 0),
        helical("output_spline", 20, 17, 85, 13.5, 0),
        helical("reverse", 18, 20, 19, 10.15, 0, material="iron"),
    )
)

LOWER_FIXED = "Fixed lower shaft"
CLUSTER = "Hollow gear cluster"
LOWER = "Lower gear cluster"
SECOND = "Second gear"
THIRD = "Third gear"
OUTPUT = "Gearbox output shaft"
INPUT = "Gearbox input shaft"
CASE = "Gearbox case"
SHAFTS = "Gearshaft assembly"
UPPER = "Gearbox without reverse"
REVERSE = "Reverse gear and pin"
TRAIN = "Gear train"
EYE = (-5, -9, 6.5)
PX = 0.59


def axle_part(name, x=0, y=0, z=0):
    return m(name, at=(x, y, z), rot=AXIS)


def needle_rollers(x):
    from math import cos, sin, tau

    return [
        axle_part("roller", x, 14.9 * cos(i * tau / 12), LAY_Z + 14.9 * sin(i * tau / 12))
        for i in range(12)
    ]


ITEMS = {
    LOWER_FIXED: [
        axle_part("fixed_layshaft", -352, 0, LAY_Z),
        m("bearing_mark", at=(-168, 0, LAY_Z + 4)),
    ],
    CLUSTER: [
        axle_part("cluster_tube", -352, 0, LAY_Z),
        axle_part("cluster_constant", INPUT_X, 0, LAY_Z),
        axle_part("cluster_third", THIRD_X, 0, LAY_Z),
        axle_part("cluster_second", SECOND_X, 0, LAY_Z),
        axle_part("cluster_first", FIRST_X, 0, LAY_Z),
        *needle_rollers(-505),
        *needle_rollers(-210),
        m("bearing_mark", at=(-428, -14, LAY_Z + 16)),
    ],
    SECOND: [
        axle_part("second", SECOND_X),
        axle_part("gear_cone_second", SECOND_X),
        axle_part("dogs_second", SECOND_X - 14),
        m("bearing_mark", at=(SECOND_X, -46, 3)),
    ],
    THIRD: [
        axle_part("third", THIRD_X),
        axle_part("gear_cone_third", THIRD_X),
        axle_part("dogs_third", THIRD_X + 13),
        m("bearing_mark", at=(THIRD_X, -39, 4)),
    ],
    OUTPUT: [
        axle_part("output_shaft", -347),
        axle_part("carrier_spline", -583),
        axle_part("output_spline", -449),
        axle_part("output_spline", -251),
        m("bearing_mark", at=(-489, 6, 13)),
    ],
    INPUT: [
        axle_part("input", INPUT_X),
        axle_part("input_cone", INPUT_X),
        axle_part("dogs_input", INPUT_X - 15),
        axle_part("input_spline", -34),
        m("bearing_mark", at=(INPUT_X, -33, 2)),
    ],
    CASE: [
        m("bell"),
        m("case"),
        m("case_rail"),
        axle_part("front_bearing", -180),
        axle_part("end_bearing", -533),
        axle_part("reverse_boss", -507, -43, -60),
    ]
    + [m("case_rib", at=(x, 0, 0)) for x in (-483, -414, -344, -275, -210)]
    + [m("bell_bolt", at=(-6, y, z)) for y, z in ((145, 0), (-145, 0), (0, -145), (0, 145))],
    REVERSE: [axle_part("reverse", -460, -43, -60), axle_part("reverse_pin", -460, -43, -60)],
    LOWER: [r(LOWER_FIXED), r(CLUSTER)],
    "Shaft awaiting third gear": [r(OUTPUT), r(SECOND)],
    "Output shaft awaiting its input shaft": [r("Shaft awaiting third gear"), r(THIRD)],
    SHAFTS: [r("Output shaft awaiting its input shaft"), r(INPUT)],
    "Gearbox awaiting its upper gears": [r(CASE), r(LOWER)],
    UPPER: [r("Gearbox awaiting its upper gears"), r(SHAFTS)],
    TRAIN: [r(UPPER), r(REVERSE)],
}
SCALE = {
    CLUSTER: 0.59,
    LOWER_FIXED: 0.59,
    LOWER: 0.59,
    CASE: 0.59,
    UPPER: 0.59,
    TRAIN: 0.59,
    REVERSE: 0.95,
}
HIGHLIGHTS = {
    "Shaft awaiting third gear": [SECOND],
    "Output shaft awaiting its input shaft": [THIRD],
    "Gearbox awaiting its upper gears": [LOWER],
    UPPER: [SHAFTS],
}
REWARDS = {TRAIN: 3.6}


def rotation(name, input_angle, output_angle=None):
    if name == INPUT:
        return turn("X", input_angle)
    if name == CLUSTER:
        return turn("X", -input_angle * 34 / 42, pivot=(0, 0, LAY_Z))
    if name == SECOND:
        return turn("X", input_angle * 34 / 42 * 29 / 47)
    if name == THIRD:
        return turn("X", input_angle * 34 / 42 * 36 / 40)
    if name == OUTPUT and output_angle is not None:
        return turn("X", output_angle)


def motion(reward, name, t):
    return rotation(name, 360 * 7 * t)
