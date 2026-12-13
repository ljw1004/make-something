"""A continuous orthographic move from the finished roadster to its first mechanism and back."""

from functools import lru_cache
from math import cos, pi

import numpy as np
from PIL import Image

from . import ch35, ch37
from .raster import basis, extent
from .scene import early_engine, objects
from .workshop import slide

HERO = (6, -8, 3.9)
SIZE = (1396, 900)


def ease(a, b, t):
    return 0.5 - 0.5 * cos(pi * min(1, max(0, (t - a) / (b - a))))


@lru_cache(None)
def reference_poses():
    # Extents of a moving piston change every stroke. Keep the camera registered
    # to the casting throughout, allowing clearance for every crank angle.
    body = objects(37, ch37.FINAL, marks=())
    crank = [
        part
        for tick in range(12)
        for part in early_engine("Moving pistons and crank", slide(ch35.ENGINE), tick / 12, False)
    ]
    return body, crank


def shot(studio, t, size=SIZE):
    # All three views share one camera. The body fades to the driveline, then
    # the crank alone. A fixed registration keeps the crank on its bearings.
    seconds = 9 * t
    orbit = ease(0.65, 2.5, seconds) - ease(7.4, 8.15, seconds)
    view = basis(np.array(ch37.EYE) * (1 - orbit) + np.array(HERO) * orbit)
    cut = ease(1, 1.55, seconds) - ease(5.95, 6.65, seconds)
    detail = ease(1.55, 2, seconds) - ease(4.1, 4.7, seconds)
    zoom = ease(2, 2.68, seconds) - ease(3.42, 4.1, seconds)
    body = objects(37, ch37.FINAL, t, marks=())
    crank = list(early_engine("Moving pistons and crank", slide(ch35.ENGINE), 2 * t, False))
    path = [
        part
        for part in body
        if part[0] in {10, 11, 12, 13, 14, 15, 22, 23}
        or (part[0] == 19 and part[2][0, 3] < -800 and part[2][2, 3] < 450)
    ]
    # First chapter section in the same position as the full engine.
    path += crank
    # Two rotating details stay legible at the scale of the entire chassis.
    path = [
        (src, name, pose, (0.93, 0.77, 0.45) if name in ("shaft_witness", "spinner") else colour)
        for src, name, pose, colour in path
    ]
    shell, sweep = reference_poses()
    lo, hi = extent(shell, view)
    close_lo, close_hi = extent(sweep, view)
    centre = ((lo + hi) * (1 - zoom) + (close_lo + close_hi) * zoom) / 2
    lo[:2] = centre[:2] - 3000
    hi[:2] = centre[:2] + 3000
    span = (close_hi - close_lo)[:2]
    magnified = min((size[0] - 95) / span[0], (size[1] - 70) / span[1]) / 4
    scale = ch37.PX * (1 - zoom) + magnified * zoom

    def draw(parts):
        return studio.draw(parts, view, lo, hi, scale, size)

    def mix(a, b, amount):
        return Image.blend(a.convert("RGBa"), b.convert("RGBa"), amount).convert("RGBA")

    if cut < 1:
        image = draw(body)
        if cut == 0:
            return image
        return mix(image, draw(path), cut)
    if detail == 1:
        return draw(crank)
    if detail == 0:
        return draw(path)
    return mix(draw(path), draw(crank), detail)
