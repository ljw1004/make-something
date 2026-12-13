"""Workshop solids. X across the bench, Y up, Z towards the reader."""

import sys
from functools import lru_cache
from math import cos, pi, sin, tau
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "manivelle/src"))
import draw as renderer  # noqa: F401
import model

ZINC = model.ZINC
BRASS = model.BRASS
TIN = model.TIN
SHADOW = model.SHADE
ENAMEL = model.ENAMEL
BLACK = model.BLACK
IRON = model.IRON
RUBBER = model.GRAPHITE
RED = model.VERMILION
WHITE = model.IVORY
INK = model.INK
COPPER = ("b56943", 0.68)
GLASS = ("a4ced3", 0.84)
GREY = ("8e9999", 0.64)
LEATHER = ("805341", 0.16)
CLOTH = ("ae7051", 0.17)
CREAM = ("f4dfa6", 0.34)
SPARK = ("ffcd53", 0.4)


def rz(a):
    return np.array([[cos(a), -sin(a), 0], [sin(a), cos(a), 0], [0, 0, 1]])


def ry(a):
    return np.array([[cos(a), 0, sin(a)], [0, 1, 0], [-sin(a), 0, cos(a)]])


def rx(a):
    return np.array([[1, 0, 0], [0, cos(a), -sin(a)], [0, sin(a), cos(a)]])


eye = np.eye(3)
X = ry(pi / 2)
UP = rx(-pi / 2)


def polar(x, y, r, t, z):
    return x + r * cos(t), y + r * sin(t), z


def grid(n):
    return np.arange(n) * tau / n


def radial(r, a, z=0):
    return np.column_stack((r * np.cos(a), r * np.sin(a), z + np.zeros_like(a)))


@lru_cache(512)
def stock(profile, m, n):
    obj = model.Mesh()
    obj.turn(profile, m, n=n)
    return obj.data[0]


def pipepath(points, r, m, n=9):
    # Parallel transport with a reference chosen away from the tangents.
    p = np.array(points, float)
    t = model.unit(np.gradient(p, axis=0))
    ref = np.eye(3)[np.abs(t).max(0).argmin()]
    v = model.unit(np.cross(t, ref))
    u = np.cross(t, v)
    a = grid(n)
    pts = p[:, None, :] + r * (
        v[:, None, :] * np.cos(a)[None, :, None] + u[:, None, :] * np.sin(a)[None, :, None]
    )
    mesh = model.Mesh()
    mesh.skin(pts, m)
    return mesh.data[0]


class Plate:
    def __init__(self, keys, t=0, data=None, transform=eye, origin=(0, 0, 0)):
        self.keys = keys
        self.t = t
        self.data = data if data is not None else []
        self.rot = transform
        self.org = np.asarray(origin)

    def __contains__(self, k):
        return k in self.keys

    def at(self, p=(0, 0, 0), rot=eye, s=1):
        return Plate(self.keys, self.t, self.data, self.rot @ rot * s, self.org + self.rot @ p)

    def has(self, k):
        return all(x in self for x in k)

    def add(self, verts):
        dest = verts.copy()
        dest[:, :3] = verts[:, :3] @ self.rot.T + self.org
        dest[:, 3:6] = model.unit(verts[:, 3:6] @ self.rot.T)
        self.data.append(dest)

    def skin(self, rows, m=IRON, closed=True, smooth=True, flat=False):
        obj = model.Mesh()
        obj.skin(rows, m, closed, smooth, flat)
        self.add(obj.data[0])

    def turn(self, profile, m=IRON, n=40):
        self.add(stock(tuple(profile), m, n))

    def disc(self, x, y, z, r, length, m=ZINC, bore=0, n=36, axis=eye):
        b = min(r * 0.1, abs(length) * 0.22, (r - bore) * 0.35)
        self.at((x, y, z), axis).turn(
            [(bore, 0), (r - b, 0), (r, b), (r, length - b), (r - b, length), (bore, length), (bore, 0)], m, n
        )

    def box(self, x, y, z, w, h, d, m=ENAMEL, b=2):
        b = min(b, w * 0.23, h * 0.23, d * 0.23)

        def layer(k, r):
            return [
                (x + u * (w / 2 - r * aa), y + v * (h / 2 - r * bb), z + k)
                for u, v, aa, bb in [
                    (1, -1, 0, 1),
                    (1, 1, 0, 1),
                    (1, 1, 1, 0),
                    (-1, 1, 1, 0),
                    (-1, 1, 0, 1),
                    (-1, -1, 0, 1),
                    (-1, -1, 1, 0),
                    (1, -1, 1, 0),
                ]
            ]

        a = layer(-d / 2, b * 1.35)
        top = layer(d / 2, b * 1.35)
        self.skin(
            [
                [(x, y, z - d / 2)] * 8,
                a,
                layer(-d / 2 + b * 0.45, b),
                layer(d / 2 - b * 0.45, b),
                top,
                [(x, y, z + d / 2)] * 8,
            ],
            m,
            True,
            False,
            True,
        )

    def slab(self, points, z, d, m=ENAMEL, centre=None):
        p = np.array(points)
        c = p.mean(axis=0) if centre is None else np.array(centre)

        def face(p, l):
            return np.column_stack((p, np.full(len(p), l)))

        cap = np.tile(c, (len(p), 1))
        self.skin([face(cap, z), face(p, z), face(p, z + d), face(cap, z + d)], m, True, False, True)

    def pipe(self, points, r=2, m=IRON, n=9):
        self.add(pipepath(points, r, m, n))

    def ink(self, points, r=0.48, m=WHITE):
        self.pipe(points, r, m, 5)

    def rod(self, a, b, r=3, m=IRON, n=18):
        v = np.subtract(b, a)
        t = model.unit(v)
        x = model.unit(np.cross(t, np.eye(3)[np.abs(t).argmin()]))
        self.disc(*a, r, np.linalg.norm(v), m, 0, n, np.stack([x, np.cross(t, x), t], axis=1))

    def ball(self, x, y, z, r, m=ZINC, sy=1, sz=1):
        obj = self.at((x, y, z), np.diag([1, sy, sz]))
        obj.skin([radial(r * cos(a), grid(20), r * sin(a)) for a in np.linspace(-pi / 2, pi / 2, 13)], m)

    def bolt(self, x, y, z, r=3, m=TIN):
        self.disc(x, y, z, r * 1.24, 0.6 * r, IRON, 0, 14)
        self.disc(x, y, z + r * 0.42, r, r, m, 0, 6)

    def bolts(self, x, y, z, rad, count, r=3, m=TIN, phase=0):
        for a in grid(count) + phase:
            self.bolt(*polar(x, y, rad, a, z), r, m)

    def coil(self, x, y, z, r, length, pitch=7, m=ZINC, wire=1.65, axis=eye):
        t = np.linspace(0, 2 * pi * pitch, max(30, int(pitch * 15)))
        obj = self.at((x, y, z), axis)
        obj.pipe(radial(r, t, t * length / (2 * pi * pitch)), wire, m, 8)

    def gear(self, x, y, z, r, d, count=16, m=ZINC, phase=0, hole=5, holes=5):
        a = (np.arange(count * 4) + np.tile([0, 0.1, -0.1, 0], count)) * tau / (count * 4) + phase
        tooth = np.tile([0.87, 1, 1, 0.87], count) * r
        obj = self.at((x, y, z))
        obj.skin(
            [radial(hole, a), radial(tooth, a), radial(tooth, a, d), radial(hole, a, d), radial(hole, a)],
            m,
            True,
            False,
            True,
        )
        if hole > 0.72 * r:
            return
        obj.disc(0, 0, d, 0.76 * r, 1.7, m, hole)
        obj.disc(0, 0, d + 1, hole + 3, 2.5, IRON, hole)
        if r > 17:
            for t in grid(holes) + phase:
                obj.disc(*polar(0, 0, r * 0.54, t, d + 1.7), r * 0.09, 0.3, BLACK, 0, 12)

    def bearing(self, x, y, z, r, axis=eye):
        q = self.at((x, y, z), axis, r / 20)
        q.disc(0, 0, 0, 20, 10, IRON, 16)
        q.disc(0, 0, 0, 11, 10, ZINC, 7)
        for t in grid(13):
            q.ball(*polar(0, 0, 13.5, t, 6), 3, TIN)

    def pen(self, x, y, z, w, h, slant=0.4):
        # Tapered islands of short, broken hatching on a pressed or cast face.
        for j in range(6):
            v = h * (0.27 + 0.72 * sin(0.28 + j * 0.53))
            u = x + w * j / 6
            self.ink([(u, y, z), (u + slant * v, y + v, z)], 0.31, INK)

    def casting(self, x, y, z, w, h, d, m=ENAMEL):
        self.box(x, y, z, w, h, d, m, min(w, h) * 0.14)
        self.box(x, y, z + d * 0.43, w * 1.05, h * 1.06, d * 0.18, m)
        self.box(x, y, z + d * 0.54, w * 0.83, h * 0.77, d * 0.14, m)
        for i in [-1, 1]:
            for j in [-1, 1]:
                self.bolt(x + i * w * 0.436, y + j * h * 0.42, z + d * 0.52, min(w, h) * 0.05)
        self.pen(x + w * 0.13, y - h * 0.32, z + d * 0.61, w * 0.19, h * 0.21)
        self.ink(
            [(x - w * 0.33, y + h * 0.31, z + d * 0.615), (x + w * 0.07, y + h * 0.31, z + d * 0.615)], 0.54
        )

    def strip(self, x, y, z, w, h, theta, m=ZINC, d=4):
        self.at((x, y, z), rz(theta)).box(w / 2, 0, 0, w, h, d, m)

    def port(self, x, y, z, r, d, m=IRON, axis=eye):
        self.disc(x, y, z, r, d, m, r * 0.73, 30, axis)
        self.at((x, y, z), axis).disc(0, 0, d - 3, r * 1.18, 4, m, r * 0.73)
