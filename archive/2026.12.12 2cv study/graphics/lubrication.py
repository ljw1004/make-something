"""Oil pump cutaway. Follow a single advancing liquid surface from sump to outlet."""

from math import pi

import numpy as np
from metal import BLACK, BRASS, ENAMEL, IRON, TIN, ZINC, radial

AMBER = ("f58a11", 0.24)
HONEY = ("ffe095", 0.10)
BORE = ("563824", 0.14)


def bend(points):
    t = np.linspace(0, 1, 75)[:, None]
    return np.hstack(((1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t**3)) @ points


def stream(p, rows, position, front, strength, t):
    """Shade a continuous sheet. Position measures travel along the oil circuit."""
    distance = np.broadcast_to(position[:, None], rows.shape[:2])
    # Recede at the walls to round the leading meniscus. A travelling reflection
    # curves across the oil without breaking the surface into separate marks.
    width = np.linspace(-1, 1, rows.shape[1])[None, :]
    wet = strength * np.clip((front - distance) * 120 + 0.55 - 2 * width**2, 0, 1)
    reflection = 0.47 * np.sin(13 * distance - 4 * t) + 0.16 * np.sin(29 * distance - 7 * t)
    shine = np.exp(-(((width - reflection) / 0.19) ** 2))
    glow = 0.18 * (1 - width**2) + 0.52 * shine
    rgb = np.array([1.0, 0.41, 0.008]) + glow[:, :, None] * [0, 0.76, 0.55]
    dry = np.array([0.21, 0.15, 0.12])
    colours = dry + wet[:, :, None] * (rgb - dry)
    p.skin(rows, BORE, False)
    faces = np.stack((colours[:-1, :-1], colours[:-1, 1:], colours[1:, 1:], colours[1:, :-1]), 2)
    p.data[-1][:, 6:9] = faces[:, :, [0, 1, 2, 0, 2, 3]].reshape(-1, 3)


def passage(p, path, radius, start, stop, front, strength, t):
    """A longitudinal section through the metal tube and its contents."""
    normal = np.gradient(path, axis=0)[:, [1, 0]] * [-1, 1]
    normal /= np.linalg.norm(normal, axis=1)[:, None]
    side = np.column_stack((normal, np.zeros(len(path))))
    axis = np.column_stack((path, np.full(len(path), 14.4)))
    for sign in (-1, 1):
        edge = axis + (sign * (radius + 0.94))[:, None] * side
        p.pipe(edge, 1.45, ZINC)
        p.pipe(edge - [0, 0, 2.4], 2.05, IRON)
    w = np.linspace(-1, 1, 17)
    sheet = axis[:, None, :] + (radius[:, None] * w)[:, :, None] * side[:, None, :]
    sheet[:, :, 2] += 0.55 * (1 - w**2)
    distance = np.r_[0, np.cumsum(np.linalg.norm(np.diff(axis, axis=0), axis=1))]
    stream(p, sheet, start + (stop - start) * distance / distance[-1], front, strength, t)


def sump(p, t):
    # Cut through a shallow bath so the screen visibly sits below the oil line.
    x = np.linspace(-82, -8, 101)
    level = -58 + 0.7 * np.sin(x * 0.23 - 2 * t) + 0.35 * np.cos(x * 0.45 + 3 * t)
    lower = -79 + 7 * ((x + 45) / 37) ** 8

    def edge(y, z):
        return np.column_stack((x, y, np.full_like(x, z)))

    top = edge(level, 11)
    back = edge(level, -3)
    back[:, 0] -= 5 * ((x + 82) / 74) ** 5
    p.skin([back, top], ("ffa919", 0.38), False)
    p.skin([top, edge(lower, 11)], AMBER, False)
    p.pipe(edge(lower, 11), 1.65, ENAMEL)
    for i in [0, -1]:
        p.rod((x[i], lower[i], 11), (x[i], -52, 11), 1.7, IRON)
    for i, j in [(0, 28), (79, 100)]:
        p.ink(top[i:j] + [0, 0.25, 0.6], 0.65, HONEY)
    p.ink(edge(lower + 3, 11.5)[8:-8], 0.7, BORE)


def passages(p):
    attached = p.has("abcd")
    # The moving plate shows two revolutions. The final wash fades for the
    # illustrative replay. Downstream stills keep the entire oil circuit full.
    moving = attached and "e" not in p
    t = p.t if moving else 0
    front = (t / (2 * pi) - 0.035) / 0.62 if moving else 1.1
    strength = np.clip((0.975 - t / (2 * pi)) / 0.11, 0, 1) if moving else float(attached)
    if "d" in p:
        if attached:
            sump(p, t)
        inlet = bend([[-47, -70], [-48, -36], [-14, -55], [-14, -17]])
        u = np.linspace(0, 1, len(inlet))
        passage(p, inlet, 4.3 + 12 * np.maximum(1 - u * 6, 0) ** 2, 0, 0.31, front, strength, t)
        # Fine wire across the flared mouth of the pickup.
        for x in range(-62, -30, 4):
            p.rod((x, -70, 16), (x + 2, -64, 16), 0.65, TIN)
        for y in [-70, -64]:
            p.rod((-64, y, 16), (-30, y, 16), 1.05, IRON)
        p.rod((-63, -67, 16), (-31, -67, 16), 0.47, BLACK)
    if "c" in p:
        outlet = bend([[-14, 17], [-16, 55], [-13, 50], [24, 50]])
        passage(p, outlet, np.full(len(outlet), 4.3), 0.71, 1, front, strength, t)
        for y in [43.4, 56.6]:
            p.box(20, y, 14, 7, 4, 7, BRASS)
    if attached:
        # The moving teeth occlude the oil. Only the gaps between them show
        # the wash. Both mouths meet the crescent on its open (left) side.
        angles = np.linspace(-2.23, 2.23 - 2 * pi, 120)
        sector = np.stack([radial(r, angles, 8.9) for r in np.linspace(13.4, 27.6, 25)], axis=1)
        # Bring the cut face up to the lips of the pipes at either end.
        # Across the left side the fluid remains behind the moving teeth.
        w = np.linspace(-1, 1, sector.shape[1])
        for end, y in [(sector, -17), (sector[::-1], 17)]:
            mouth = np.column_stack((-14 - 4.3 * w, np.full_like(w, y), 14.4 + 0.55 * (1 - w**2)))
            ramp = (0.5 + 0.5 * np.cos(np.linspace(0, pi, 11)))[:, None, None]
            end[:11] += ramp * (mouth - end[:11])
        stream(p, sector, np.linspace(0.31, 0.71, len(angles)), front, strength, t)
