"""The finished car at the farm gate, then a suspension test in a ploughed field."""

from collections import Counter
from math import pi, sin, tau
from subprocess import run

import numpy as np
from metal import ROOT
from bake import Plate, angle, art, build, extent, limits, picture, rx, ry, work
from chassis import jack, platform, roadwheel
from coach import car
from edition import stamp
from encode import publish
from PIL import Image


def cover():
    q = Plate(Counter("abcdefghi"))
    car(q)
    v = np.vstack(q.data)
    cam = rx(0.202) @ ry(-0.81)
    box = limits(v, cam)
    plate = picture(v, cam, 657 / (box[1, 0] - box[0, 0]), box)
    plate.save(work / "car.png")
    run(["node", ROOT / "graphics/cover.mjs", work / "car.png", work / "cover.png"], check=True)
    publish(work / "cover.png", art / "cover.webp", work)
    badge = Image.new("RGB", (700, 700), "#f4dfb8")
    stamp(badge, plate, (350, 350), 11, 111)
    badge.save(art / "icon.png")


# Advance by precisely two tyre revolutions per loop. Three ridges leave
# the two axles roughly half a furrow apart, so the suspension travel reads.
radius = 35.4
repeat = 2 * tau * radius
count = 96
# The movable car keeps the completed bench projection. Only the ground
# needs additional room. The working chapter sets the scale for both.
camera = angle(37)
bounds = limits(build(37, Counter("abcdefghi")), camera)
scale = 4 * extent[37] / np.max(bounds[1] - bounds[0])
box = bounds + [[-13, -56], [13, 9]]


def terrain(z, x=83):
    t = z * tau / repeat
    return (
        10 * np.cos(t * 3)
        + 2 * np.sin(t * 6)
        + 1.8 * np.sin(t * 2)
        + 1.3 * np.cos(x / 17 + t * 5)
        + 0.6 * np.sin(x / 9 - t * 26)
    )


def displacement(z, x):
    u = np.arange(-35, 36)
    return np.max(terrain(z + u, x) + np.sqrt(radius**2 - u**2)) - radius


def field(q, travel):
    # Continuous lines across the plough ridges, broken pen strokes on the soil.
    zs = np.linspace(-260, 260, 161)
    xs = np.linspace(-126, 145, 24)
    z, x = np.meshgrid(zs, xs, indexing="ij")
    surface = terrain(z + travel, x) - 7 - radius
    q.skin(np.stack((x, surface, z), axis=2), ("bb854b", 0.21), False)
    # Darken the ground under the chassis. Lift the wash just clear of the earth.
    for half in (-1, 1):
        x_shadow = np.linspace(0, half * 81, 14)
        rows = []
        for depth in np.linspace(-154, 155, 62):
            w = (1 - (depth / 160) ** 6) ** 0.5
            track = x_shadow * w
            y = terrain(depth + travel, track) - 6 - radius
            rows.append(np.column_stack((track, y, np.full_like(track, depth))))
        q.skin(rows, ("67452f", 0.09), False)
    edge = surface[:, -1]
    bank = np.column_stack((x[:, -1], edge, zs))
    low = bank.copy()
    low[:, 1] -= 19 + 5 * np.cos(7 * tau * (zs + travel) / repeat)
    q.skin([bank, low], ("945d39", 0.2), False)
    for i in range(6):
        at = ((i * repeat / 6 - travel + repeat / 2) % repeat) - repeat / 2
        for depth in (at, at - repeat, at + repeat):
            if abs(depth) < 255:
                y = terrain(depth + travel, xs) - 6.6 - radius
                q.ink(
                    np.column_stack((xs, y, np.full_like(y, depth))),
                    1.1,
                    ("75432d", 0.26) if i % 2 else ("e3b465", 0.19),
                )
    for j in range(125):
        at = (j * 71 - travel + repeat / 2) % repeat - repeat / 2
        x = 117 * sin(j * 37) + 11
        for z in (at, at - repeat, at + repeat):
            if abs(z) > 255:
                continue
            y = terrain(z + travel, x) - 6.8 - radius
            colour = ("865239", 0.15) if j % 4 else ("efc57d", 0.18)
            q.ball(x, y, z, 2.3, colour, 0.78, 1.7)
            if j % 4 == 0 and x > 95:
                for dx in [-6, 2, 7]:
                    height = 7 + (j + dx) % 10
                    q.ink(
                        [(x, y, z), (x, y + height * 0.72, z + dx / 2), (x, y + height, z + dx)],
                        1.3,
                        ("798539", 0.19),
                    )


def road(t, level=False):
    travel = 2 * radius * t
    q = Plate(Counter("bcdefghi"), t)
    # Low-pass the axle motions separately. Surface contact is geometric.
    lift = {(x, s): displacement(s * 112 + travel, x) for x in [-83, 83] for s in [-1, 1]}
    body = {
        s: np.mean([displacement(s * 112 + travel - lag, x) for lag in range(0, 41, 5) for x in [-83, 83]])
        for s in [-1, 1]
    }
    if level:
        lift = {key: 0 for key in lift}
        body = {-1: 0, 1: 0}
    hull = q.at((0, (body[1] + body[-1]) * 0.36, 0), rx((body[-1] - body[1]) * 0.0013))
    car(hull, driving=True)
    platform(Plate("abcdefgh", t, hull.data, hull.rot, hull.org), lift)
    jack(hull, True)
    for s in [1, -1]:
        for x in [-83, 83]:
            a = 1 if x > 0 else -1
            roadwheel(q.at((x, -7 + lift[x, s], 112 * s), ry(a * pi / 2)), spin=2 * t * a)
    if level:
        return q.data
    field(q, travel)
    return np.vstack(q.data)


def frame(i):
    v = road(i * tau / count)
    image = picture(v, camera, scale, box)
    # Let the moving earth wash out at the margins of the paper.
    alpha = np.asarray(image.getchannel("A"), dtype=float)
    x = np.linspace(-1, 1, image.width)
    y = np.linspace(0, 1, image.height)[:, None]
    alpha *= np.clip((0.99 - abs(x)) / 0.068, 0, 1) * np.clip(
        (0.97 - y + 0.018 * np.sin(21 * x)) / 0.115, 0, 1
    )
    image.putalpha(Image.fromarray(alpha.astype("uint8")))
    return image


def trip():
    frames = [frame(i) for i in range(count)]
    dest = art / "items/38-road.webp"
    frames[0].save(
        work / dest.name,
        save_all=True,
        append_images=frames[1:],
        method=3,
        quality=90,
        duration=65,
        loop=0,
    )
    publish(work / dest.name, dest, work)


def paper():
    rng = np.random.default_rng(1952)
    colour = np.full((1688, 780, 3), [249, 237, 205], dtype=float)
    for size, level in [(5, 2.2), (17, 2), (73, 1.9), (780, 4.5)]:
        noise = Image.fromarray(rng.normal(size=(2 * size, size)).astype("f4")).resize(
            (780, 1688), Image.Resampling.BILINEAR
        )
        colour += np.asarray(noise)[:, :, None] * level
    Image.fromarray(np.clip(colour, 0, 255).astype("uint8")).save(work / "road.png")
    publish(work / "road.png", art / "road.webp", work)


if __name__ == "__main__":
    publish(ROOT / "manivelle/art/turn.webp", art / "turn.webp", work)
    cover()
    paper()
    trip()
