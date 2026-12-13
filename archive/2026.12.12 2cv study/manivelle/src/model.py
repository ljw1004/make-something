"""Air collector, fan, wire screen and hand crank. Z runs out towards the handle."""

from functools import lru_cache
from math import cos, pi, sin, sqrt

import numpy as np

TAU = 2 * pi
# Paint colours at the lit midtone, then the strength of the metallic reflection.
ENAMEL = ("477a80", 0.45)
EDGE = ("739796", 0.46)
SHADE = ("364854", 0.33)
BLACK = ("27313c", 0.29)
ZINC = ("a6afb1", 0.91)
TIN = ("d8d5bd", 0.88)
IRON = ("788691", 0.69)
BRASS = ("d59549", 0.65)
BLADE = ("e89c43", 0.34)
VERMILION = ("b3472c", 0.4)
GRAPHITE = ("373330", 0.19)
INK = ("271c21", 0)
IVORY = ("fff1cc", 0)


def ring(n=80):
    return np.arange(n) * TAU / n


def circle(radius, z, n=80, x=0, y=0, phase=0):
    a = ring(n) + phase
    return np.column_stack((x + radius * np.cos(a), y + radius * np.sin(a), np.full(n, z)))


def unit(v):
    return v / np.maximum(1e-9, np.linalg.norm(v, axis=-1, keepdims=True))


def around_z(v, a):
    return np.asarray(v) @ np.array([[cos(a), sin(a), 0], [-sin(a), cos(a), 0], [0, 0, 1]])


class Mesh:
    def __init__(self):
        self.data = []

    def skin(self, points, mat, loop=True, smooth=True, flat=False):
        """Loft sections. Share normals over turned stock and keep folded edges sharp."""
        p = np.asarray(points, dtype=float)
        if loop:
            p = np.concatenate((p, p[:, :1]), 1)
        a, b, c, d = p[:-1, :-1], p[:-1, 1:], p[1:, 1:], p[1:, :-1]
        normals = unit(np.cross(c - a, d - b))
        n = np.zeros_like(p)
        for i, j in [(0, 0), (1, 0), (0, 1), (1, 1)]:
            n[i : i + a.shape[0], j : j + a.shape[1]] += normals
        if loop:
            n[:, 0] = n[:, -1] = n[:, 0] + n[:, -1]
        if not smooth:
            left = normals + np.roll(normals, 1, axis=1) if not flat else normals
            right = normals + np.roll(normals, -1, axis=1) if not flat else normals
            ns = [left, right, right, left]
        else:
            ns = [n[:-1, :-1], n[:-1, 1:], n[1:, 1:], n[1:, :-1]]
        xyz = np.stack([a, b, c, d], 2)[:, :, [0, 1, 2, 0, 2, 3]].reshape(-1, 3)
        norm = unit(np.stack(ns, 2)[:, :, [0, 1, 2, 0, 2, 3]].reshape(-1, 3))
        colour = [k / 255 for k in bytes.fromhex(mat[0])] + [mat[1]]
        self.data.append(np.column_stack((xyz, norm, np.broadcast_to(colour, (len(xyz), 4)))).astype("f4"))

    def turn(self, profile, mat, x=0, y=0, n=80, phase=0, smooth=False):
        self.skin([circle(r, z, n, x, y, phase) for r, z in profile], mat, smooth=smooth, flat=n < 10)

    def wire(self, path, r, mat, n=12):
        p = np.array(path, dtype=float)
        tang = unit(np.gradient(p, axis=0))
        ref = np.eye(3)[np.argmin(np.abs(tang[0]))]
        dirs = []
        for t in tang:
            ref = unit(np.cross(t, np.cross(ref, t)))
            dirs.append(ref)
        a = ring(n)
        self.skin(
            p[:, None, :]
            + r
            * (
                np.cos(a)[None, :, None] * np.asarray(dirs)[:, None, :]
                + np.sin(a)[None, :, None] * np.cross(tang, dirs)[:, None, :]
            ),
            mat,
        )

    def fastener(self, x, y, z, r=3.8):
        self.turn([(r * 1.25, z), (r * 1.25, z + 1), (r * 1.08, z + 1.5), (0, z + 1.5)], ZINC, x, y, 24)
        self.turn([(r, z + 1), (r, z + 3.2), (r * 0.85, z + 4), (0, z + 4)], TIN, x, y, 6, 0.33 + x)


def shroud(m):
    # The press tool takes the rolled mouth through two shoulders into wide side cheeks.
    # Radial reliefs break the shoulder where the cooling air turns towards the heads.
    a = ring(168)
    u, v = np.cos(a), np.sin(a)

    def section(z, w, h, ex, relief=0, shift=0):
        q = (abs(u) ** ex + abs(v) ** ex) ** (-1 / ex)
        flutes = np.cos(a * 6 + 0.5) * 0.63 + 0.38 * np.sin(a * 13)
        x = (w + relief * (flutes - 10 * np.exp(-(((v - 0.57) / 0.15) ** 2)))) * u * q
        y = (h + relief * flutes) * v * q + shift
        return np.column_stack((x, y, z + relief * (np.sin(a * 4 - 0.1) * 3 + 2 * u)))

    shapes = [
        (0, 107, 107, 2),
        (-8, 105, 105, 2),
        (-15, 106, 106, 2),
        (-24, 111, 109, 2.1, 0.2),
        (-32, 123, 111, 2.45, 0.55),
        (-41, 144, 108, 2.9, 0.88, -2),
        (-58, 165, 104, 3.25, 1, -6),
        (-92, 173, 101, 3.5, 1, -9),
        (-113, 174, 101, 3.6, 1, -9),
        (-118, 176, 103, 3.6, 1, -9),
    ]
    outer = [section(*s) for s in shapes]
    m.skin(outer, ENAMEL)
    m.skin(
        [
            outer[-1],
            outer[-1] * [1.035, 1.045, 1],
            outer[-1] * [1.035, 1.045, 1] - [0, 0, 4],
            outer[-1] - [0, 0, 5],
        ],
        EDGE,
        smooth=False,
    )
    m.turn(
        [(103, -14), (102, -6), (102, 0), (103, 3), (106, 4), (109, 3), (110, 1), (109, -2), (107, -3)],
        EDGE,
        smooth=True,
    )
    m.turn([(103.3, -16), (104, -14), (103, -13), (103, -10)], BLACK)
    # Backplate and the protruding dynamo nose.
    m.turn([(0, -98), (78, -98), (77, -94), (71, -90), (54, -77), (42, -76), (0, -76)], BLACK)
    m.turn([(51, -83), (51, -71), (48, -68), (42, -66), (41, -57), (33, -51), (24, -50), (0, -51)], IRON)
    for t in ring(6):
        m.fastener(38 * cos(t), 38 * sin(t), -64)
    m.turn([(21, -56), (21, -49), (14, -48), (12, -33), (11, -31), (6, -31), (6, -45), (0, -45)], ZINC)
    # Rolled ears on the lip, with a pierced mounting hole.
    for t in [0.72, pi - 0.72, pi + 0.72, -0.72]:

        def tab(x, y, z):
            return around_z(np.column_stack((x, y, z + 0 * x)), t)

        def rim(rx, ry, z):
            b = ring(40)
            return tab(116 + rx * np.cos(b), ry * np.sin(b), z)

        m.skin(
            [rim(12, 10, 0), rim(12, 10, 3), rim(3, 3, 3), rim(3, 3, 0), rim(12, 10, 0)], ENAMEL, smooth=False
        )
        m.turn([(3, 0), (3, 2.8)], BLACK, 116 * cos(t), 116 * sin(t), 20)
    for s in [-1, 1]:
        # Folded mounting tongues over the outer ends of the collector.
        def flange(x, y, z):
            return np.array([[s * x, y, z], [s * x, y, z - 30]])

        p = [
            flange(x, y, z)
            for x, y, z in [
                (121, 68, -79),
                (135, 78, -79),
                (139, 94, -79),
                (145, 97, -79),
                (186, 97, -79),
                (190, 96, -80),
                (190, 92, -80),
                (144, 92, -79),
                (140, 75, -79),
                (123, 63, -79),
                (121, 68, -79),
            ]
        ]
        m.skin(p, ENAMEL, False, False, True)
        m.skin(
            np.stack([np.array(p[:5])[:, 0], np.array(p[:5])[:, 0] + [0, -5, 0]]), EDGE, False, False, True
        )
        for x in (154, 179):
            m.wire([(s * x, 96, -94), (s * x, 101, -94), (s * x, 101.6, -94)], 4.3, ZINC, 6)
            m.wire([(s * x - 2, 100, -94), (s * x + 2, 100, -94)], 2.7, IRON, 6)
            m.wire([(s * x - 3, 101, -94), (s * x + 3, 101, -94)], 0.7, BLACK, 5)
        # Sunk press lines along both flanks, drawn to the shoulder.
        for angle in [0.29, -0.5]:
            j = int((angle if s == 1 else pi - angle) * 168 / TAU) % 168
            pts = np.array([o[j] for o in outer[4:]])
            m.wire(pts, 2.3, EDGE)
            m.wire(pts - [0, 2, 0], 0.7, BLACK, 6)


def blades(m):
    m.turn([(21, -28), (49, -28), (50, -26), (48, -23), (38, -22), (34, -20), (21, -20), (21, -28)], BLADE)
    # The pitch changes along the blade. The root is narrow, the tip rolls back.
    for i, t in enumerate(ring(8) + 0.08):
        rows = []
        for x, y, w, pitch, z in [
            (39, 0, 9, 0.72, -25),
            (46, 1, 10, 0.76, -24),
            (52, 3, 13, 0.80, -23),
            (60, 6, 16, 0.72, -22),
            (76, 9, 18, 0.59, -20),
            (89, 10, 19, 0.50, -19),
            (94, 10, 17, 0.46, -19),
            (96, 10, 13, 0.42, -19),
            (97, 10, 7, 0.4, -19),
        ]:
            row = []
            for f in np.linspace(-1, 1, 16):
                row.append((x - 1.2 * f * f, y + w * f, z + pitch * w * f + 4 * (1 - f * f)))
            rows.append(row)
        face = around_z(rows, t)
        m.skin(face, BLADE, False)
        m.skin(face - [0, 0, 1.8], BRASS, False)
        for side in (face[0], face[-1], face[:, 0], face[:, -1]):
            m.skin([side, side - [0, 0, 1.8]], BRASS, False)
        # Drawn along the twist of each blade. The cream dry-brush edge
        # narrows towards the root and breaks just before the turned lip.
        for first, last, col, width, indices in [
            (3, 8, IVORY, 0.34, [13, 14, 14, 14, 13]),
            (1, 5, INK, 0.24, [1, 1, 1, 1]),
            (2, 5, INK, 0.21, [2, 2, 2]),
        ]:
            edge = np.array([face[j, k] for j, k in zip(range(first, last), indices)])
            m.wire(edge + [0, 0, 0.39], width, col, 6)
        for j in [0, 1]:
            x, y, z = around_z([43, (j - 0.5) * 9, -20], t)
            m.turn([(2.3, z - 3), (2.3, z), (1.7, z + 1), (0, z + 1.4)], TIN, x, y, 12)
    m.turn([(35, -23), (35, -21), (33, -20), (32, -22)], BRASS)


def hub(m):
    m.turn(
        [
            (15, -45),
            (20, -45),
            (20, -20),
            (30, -20),
            (31, -18),
            (30, -15),
            (22, -15),
            (18, -10),
            (17, -6),
            (8, -6),
            (8, -31),
            (13, -31),
            (15, -45),
        ],
        IRON,
    )
    for t in ring(6) + 0.22:
        m.fastener(25 * cos(t), 25 * sin(t), -15, 3.25)


def dog(m):
    m.turn([(6, -33), (6, -6), (16, -6), (18, -4), (18, 0), (15, 1), (0, 1)], ZINC)
    m.turn([(16, 0), (16, 6), (14, 7), (8, 7), (8, 0)], TIN, n=6, phase=0.32)
    # The crosspin engages the opposed gaps left between the dogs.
    thread = np.linspace(0, TAU * 8, 340)
    m.wire(np.column_stack((6 * np.cos(thread), 6 * np.sin(thread), -32 + 0.38 * thread)), 0.63, IRON, 6)
    for t in [pi / 2, pi * 1.5]:
        a = np.linspace(t + 0.37, t + pi - 0.37, 29)

        def land(r, z):
            return np.stack((r * np.cos(a), r * np.sin(a), np.ones_like(a) * z), 1)

        m.skin([land(13, 5), land(13, 18), land(8, 18), land(8, 5)], ZINC, False, False)
        for j in [0, -1]:
            m.skin([[land(r, z)[j] for r in (8, 13)] for z in (5, 18)], TIN, False)


def gauze(m):
    m.turn([(104, 7), (107, 7), (108, 10), (107, 13), (103, 14), (102, 11), (104, 7)], IRON, smooth=True)
    m.turn([(17, 10), (17, 13), (14, 13), (14, 10), (17, 10)], ZINC)
    for a in (pi / 4, -pi / 4):
        for i in range(-13, 14):
            y = i * 7.6
            x = sqrt(105**2 - y * y)
            z = 11.5 + sin(a) * 0.6
            verts = [(-x, x)] if abs(y) > 16 else [(-x, -sqrt(16**2 - y * y)), (sqrt(16**2 - y * y), x)]
            for l, r in verts:
                m.wire(around_z([(l, y, z), (r, y, z)], a), 0.39, IRON, 6)


def spider(m):
    m.turn([(13, 20), (17, 20), (17, 30), (18, 31), (18, 36), (17, 38), (13, 38), (13, 20)], ZINC)
    for t in [0.72, pi - 0.72, pi + 0.72, -0.72]:
        rows = []
        for x, w, z in [
            (12, 5, 30),
            (19, 4, 30),
            (94, 3, 18),
            (103, 3, 15),
            (108, 4, 7),
            (111, 6, 5),
            (121, 6, 5),
            (123, 4, 5),
        ]:
            rows.append(
                around_z(
                    [(x, -w, z), (x, 0, z + 1), (x, w, z), (x, w, z - 2), (x, 0, z - 1), (x, -w, z - 2)], t
                )
            )
        m.skin(rows, IRON, False, False, True)
        m.fastener(116 * cos(t), 116 * sin(t), 5, 3.2)


def handle(m):
    # Hot-bent bar. A second sleeve turns freely in the driver's palm.
    p = [(0, 0, 7), (0, 0, 126)]
    p.extend((0, -14 + 14 * cos(t), 126 + 14 * sin(t)) for t in np.linspace(0.01, pi / 2, 16))
    p.extend((0, -78 - 14 * sin(t), 154 - 14 * cos(t)) for t in np.linspace(0, pi / 2, 16))
    p.append((0, -92, 236))
    m.wire(p, 5.7, IRON, 16)
    m.turn([(0, 7), (6, 7), (7, 8), (7, 33), (6, 36)], ZINC)
    m.wire([(0, -11.8, 13), (0, 11.8, 13)], 2.45, ZINC)
    m.turn([(6, 47), (7, 49), (7, 92), (6, 94)], ZINC)
    m.turn(
        [
            (6, 156),
            (8, 157),
            (10, 160),
            (10, 163),
            (8.5, 166),
            (9, 225),
            (11, 228),
            (11, 232),
            (9, 234),
            (0, 234),
        ],
        VERMILION,
        0,
        -92,
        smooth=True,
    )
    for z in [157, 231]:
        m.turn([(9, z), (11, z + 1), (11, z + 3), (9, z + 4)], TIN, 0, -92)
    m.turn([(8, 234), (8, 236), (5, 237), (0, 237)], ZINC, 0, -92)


@lru_cache(None)
def part(key):
    mesh = Mesh()
    globals()[key](mesh)
    return np.vstack(mesh.data)
