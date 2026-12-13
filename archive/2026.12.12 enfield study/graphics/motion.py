"""Kinematics shared by the renderer and the numeric checks."""

from math import acos, asin, atan2, cos, hypot, pi, sin, sqrt, tau

PRIMARY = 56 / 25
SECONDARY = 38 / 16
TOP = PRIMARY * SECONDARY


def crank_angle(key, t):
    """Crankshaft phase for every rigidly attached part, in radians."""
    turns = TOP if key == "running" else 2 if key in ("timed", "chain") else 1
    return t * tau * turns


def crank_pose(angle):
    x = 45 * sin(angle)
    z = 45 * cos(angle)
    return x, z, z + sqrt(175**2 - x * x)


# A tangent joins the base circle to an offset circular nose.
CAM_BASE = 16
CAM_OFFSET = 17
CAM_NOSE = 9


def cam_lift(angle, side):
    tilt = -side * angle / 2 - pi / 4
    return max(0, CAM_OFFSET * cos(tilt) + CAM_NOSE - CAM_BASE)


def exposure(t):
    """Cutaway opacity over one uninterrupted revolution of the back wheel."""
    x = min(1.0, max(0.0, (min(t, 1 - t) - 0.09) / 0.13))
    return x * x * (3 - 2 * x)


def brake_angles(t):
    """Cable-arm and shoe angles in the windowed front brake."""
    # At full pull the 87.7 mm lining reaches the drum's 88.9 mm inner
    # radius. Each shoe pivots about its heel, 21 mm across and 70 mm down.
    swing = 2 * asin((88.9 - 87.7) / (2 * hypot(21, 70)))
    shoe = swing * (1 - cos(tau * t)) / 2
    # The 20 x 19 cam with a 1 mm bevel bears on the shoe's flat end.
    # Match the rounded corner's projection onto the rotating shoe normal.
    distance = 21 * cos(shoe) + 140 * sin(shoe) - 12
    arm = atan2(8.5, 9) - acos(distance / hypot(9, 8.5)) - shoe
    return arm, shoe
