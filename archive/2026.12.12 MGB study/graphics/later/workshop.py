"""Sculta mesh and assembly instances. Lengths are mm and angles are degrees."""

from dataclasses import dataclass
from math import cos, radians, sin

import numpy as np


@dataclass(frozen=True)
class Piece:
    name: str
    assembly: bool
    at: tuple
    rot: tuple


def m(name, at=(0, 0, 0), rot=(0, 0, 0)):
    return Piece(name, False, at, rot)


def r(name, at=(0, 0, 0), rot=(0, 0, 0)):
    return Piece(name, True, at, rot)


def slide(xyz):
    result = np.eye(4)
    result[:3, 3] = xyz
    return result


def turn(axis, degrees, pivot=(0, 0, 0)):
    axis = (
        np.eye(3)["XYZ".index(axis.upper())] if isinstance(axis, str) else np.asarray(axis, dtype=float)
    )
    x, y, z = axis / np.linalg.norm(axis)
    angle = radians(degrees)
    c, s, d = cos(angle), sin(angle), 1 - cos(angle)
    mat = np.eye(4)
    mat[:3, :3] = (
        (c + x * x * d, x * y * d - z * s, x * z * d + y * s),
        (y * x * d + z * s, c + y * y * d, y * z * d - x * s),
        (z * x * d - y * s, z * y * d + x * s, c + z * z * d),
    )
    return slide(pivot) @ mat @ slide(-np.asarray(pivot))


def stretch(xyz, pivot=(0, 0, 0)):
    return slide(pivot) @ np.diag([*xyz, 1]) @ slide(-np.asarray(pivot))


def placement(p):
    mat = slide(p.at)
    for axis, angle in zip("ZYX", reversed(p.rot)):
        if angle:
            mat = mat @ turn(axis, angle)
    return mat
