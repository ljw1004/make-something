"""Shared Blender camera settings for successive views of an assembly.

The camera projects to millimetres on the model plane. Each pair below gives
the centre on that plane, then the sensor size at four times playing size.
The exporter crops to the visible assembly before it goes on the board.
"""


def fixed_view(n, key, parts):
    if n == 6 and key in ("slide", "meter"):
        return (-2, 0), (264, 648)
    if n == 9 and "gearcase" in parts:
        return (-53, -3), (1416, 972)
    if n == 10 and "case" in parts:
        return (23, -6), (1264, 1144)
    if n == 15 and parts & {"sliderleg", "crown"}:
        return (41, -25), (784, 1120)
    if n == 16 and "framebare" in parts:
        return (7, -19), (1180, 984)
    if n == 17:
        # Capture both mirrors when fitted. The lens and reflector
        # also have one common centre while separate from the housing.
        if "casque" in parts:
            return (-28, 15), (1232, 1008)
        if key in ("mirror", "lit", "lens", "beam"):
            return (34, -180), (372, 384)
    if n == 18 and "framebare" in parts:
        return (-35.84, 131.06), (1425, 1038)
    if n == 19 and "tankbody" in parts:
        return (0, 0), (1200, 756)
    if n == 20:
        if "pan" in parts:
            return (0, 0), (924, 484)
        if "case" in parts:
            return (0, 0), (900, 832)
    return None
