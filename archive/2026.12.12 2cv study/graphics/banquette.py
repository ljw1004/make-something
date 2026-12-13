"""The removable two-place bench. The same bent tubes carry both sets of straps."""

from functools import lru_cache
from math import pi

import numpy as np

from metal import BLACK, BRASS, CREAM, IRON, RUBBER, TIN, Plate, rx

CANVAS = ("c6aa79", 0.08)
BINDING = ("434344", 0.12)
DRAP = ("797875", 0.06)
STEEL = ("727e82", 0.57)


def frame(q):
    for x in (-50, 50):
        q.pipe(
            [
                (x, 48, -32.6),
                (x, 0, -24),
                (x, -14, -22),
                (x, -18, -20),
                (x, -20, -16),
                (x, -20, 18),
                (x, -19, 22),
                (x, -16, 25),
                (x, -11, 27),
                (x, -5, 27),
                (x, -1, 25),
                (x, 0, 21),
                (x, 0, -24),
            ],
            1.45,
            STEEL,
        )
    q.pipe(
        [
            (-50, 48, -32.6),
            (-49, 52, -33.3),
            (-46, 54, -33.7),
            (-42, 55, -34),
            (42, 55, -34),
            (46, 54, -33.7),
            (49, 52, -33.3),
            (50, 48, -32.6),
        ],
        1.45,
        STEEL,
    )
    q.pipe([(0, 55, -34), (0, 3, -24.5), (0, 0, -21), (0, 0, 24)], 1.35, STEEL)
    for z in (-24, 24):
        q.rod((-50, 0, z), (50, 0, z), 1.45, STEEL)


def strap(q, back, hooked, elastic):
    # The front seat straps are longer. Each runs from a side tube to the centre.
    half = 13.4 if back else 16.2
    if "b" in q:
        x, z = np.meshgrid(np.linspace(-half, half, 21), np.linspace(-3.45, 3.45, 9))
        y = 1.1 - 2.4 * (1 - (x / half) ** 2) + 0.15 * np.cos(z * 1.6)
        rows = np.stack((x, y, z), axis=-1)
        q.skin(rows, CANVAS, False)
        for edge in (rows[0], rows[-1]):
            q.pipe(edge, 0.28, CREAM)
        for s in (-1, 1):
            q.rod((s * half, 1.1, -3.45), (s * half, 1.1, 3.45), 0.65, CANVAS)
    for s in (-1, 1) if "b" in q else (1,):
        p = q.at(rot=np.diag([s, 1, 1]))
        if hooked:
            p.pipe(
                [
                    (half, 1, -2.6),
                    (half + 2, 1, -2.5),
                    (half + 3.8, 1.6, -1),
                    (half + 4, 2, 0),
                    (half + 3.8, 2.4, 1),
                    (half + 2, 1, 2.5),
                    (half, 1, 2.6),
                    (half, 1, -2.6),
                ],
                0.52,
                TIN,
            )
        if elastic:
            a = np.linspace(0, 2 * pi, 26)
            start = half + 2.5
            p.pipe(
                np.column_stack(
                    (start + (26 - start) * (1 + np.cos(a)) / 2, 1.8 + 0.4 * np.cos(a), 2.25 * np.sin(a))
                ),
                0.83,
                BLACK,
            )


def sling(q, back):
    section = q.at((0, 27, -28.9), rx(1.39)) if back else q
    for x in (-25, 25):
        for z in np.linspace(-18, 18, 5):
            strap(section.at((x, 0, z)), back, True, True)


@lru_cache
def cloth():
    """One continuous quilt from the top hem round the knee."""
    q = Plate("")
    u, v = np.meshgrid(np.linspace(-1, 1, 89), np.linspace(0, 1, 201))
    # Interpolate the centre line over the lumbar bend and the rolled front lip.
    t = np.array([0, 0.025, 0.44, 0.48, 0.5, 0.52, 0.55, 0.92, 0.95, 0.972, 0.989, 1])
    y = np.interp(v, t, [52, 49, 9, 5, 3, 2, 2, 3, 3, 2, 0, -3])
    z = np.interp(v, t, [-30, -29.5, -22, -21, -19, -16, -13, 24, 26, 28, 29, 29])
    theta = np.interp(v, t, [1.39, 1.39, 1.39, 1.2, 0.83, 0.35, 0.12, 0, -0.2, -0.63, -1.15, -1.56])
    phase = v * 10 + 0.05 * np.sin(u * 4 + 18 * v) + 0.065 * u**2
    pleat = np.abs(np.sin(pi * phase)) ** 0.68
    taper = np.minimum(1, np.minimum(v, 1 - v) * 45)
    sag = (1 - u**2) * np.sin(2 * pi * v) ** 2
    loft = (1.1 + 2.75 * pleat) * (1 - 0.74 * u**8) * taper - 3.1 * sag
    y -= (1 - u**2) * 1.9 * (v**5 + (1 - v) ** 5)
    loft += 0.28 * np.sin(17 * u + 9 * v) * np.cos(33 * v)
    x = u * (22.4 + 0.44 * pleat - 1.1 * (1 - taper))
    rows = np.stack((x, y + loft * np.cos(theta), z + loft * np.sin(theta)), axis=-1)
    q.skin(rows, DRAP, False)
    # A recessed line of stitching at the bottom of each fold.
    for j in range(1, 10):
        seam = rows[np.argmin(abs(phase - j), axis=0), np.arange(u.shape[1])]
        q.pipe(seam, 0.17, BINDING, 5)
    for hem in (rows[:, 0], rows[:, -1], rows[0], rows[-1]):
        q.pipe(hem, 0.48, BINDING)
    for edge in (rows[:, 0], rows[:, -1]):
        q.pipe(edge + [0, 0.24, 0.21], 0.16, CREAM)
    return q.data


def covers(q):
    for x in (-24, 24):
        p = q.at((x, 0, 0))
        for mesh in cloth():
            p.add(mesh)
    q.rod((-2, 1.9, -16), (2, 1.9, -16), 0.8, BINDING)


def fittings(q, feet, catch, mounted):
    if feet:
        for x in (-50, 50) if mounted else (50,):
            q.pipe([(x, -20, 13), (x, -21, 19), (x, -23, 22), (x, -28, 22)], 1.75, IRON)
            q.box(x, -21, 17, 6, 3, 11, RUBBER)
    if catch:
        q.pipe(
            [(50, -17, -20), (50, -25, -21), (50, -28, -24), (50, -28, -28), (50, -25, -31), (50, -21, -31)],
            1.6,
            BRASS,
        )
        q.rod((48, -17, -20), (53, -17, -20), 2.5, IRON)


def bench(q):
    if "a" in q:
        frame(q)
        if "b" in q:
            sling(q, False)
            sling(q, True)
    elif any(k in q for k in "bcd"):
        strap(q, False, "c" in q, "d" in q)
    fittings(q, "g" in q, "h" in q, "a" in q)
    if "f" in q:
        covers(q)


@lru_cache
def complete_bench():
    seat = Plate("abcdfgh")
    bench(seat)
    return np.vstack(seat.data)


def upholstered(q):
    q.add(complete_bench())
