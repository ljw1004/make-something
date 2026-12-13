"""Measure distances between the actual triangulated parts of the final drive."""

from math import pi, tau

import fcl
import numpy as np
from metal import Plate, rx, ry, rz
from transmission import differential, gearbox


def shape(v):
    mesh = fcl.BVHModel()
    xyz = v[:, :3].astype("d")
    mesh.beginModel(len(xyz) // 3, len(xyz))
    mesh.addSubModel(xyz, np.arange(len(xyz), dtype="i4").reshape(-1, 3))
    mesh.endModel()
    return fcl.CollisionObject(mesh)


def gap(a, b):
    return fcl.distance(a, b, fcl.DistanceRequest(), fcl.DistanceResult())


def parts(keys, draw=differential):
    q = Plate(keys)
    draw(q)
    return q.data


def rotate(gear, rot):
    centre = np.array([-12.0, -23.0, 116.0])
    gear.setTransform(fcl.Transform(rot, centre - rot @ centre))


def check_pair(name, a, b, axis, mate, teeth, driven):
    # Sample an entire revolution. Also require engagement: advance either
    # flank into the backlash, and its partner must stop it within 6% of pitch.
    first, second = shape(a), shape(b)
    distances = []
    for step in range(32 * teeth):
        phase = tau * step / (32 * teeth)
        rotate(first, axis(phase))
        rotate(second, mate(-phase * teeth / driven))
        d = gap(first, second)
        assert 0.005 < d < 0.25, (name, step, d)
        distances.append(d)
        if step < 32:
            for side in (-1, 1):
                rotate(first, axis(phase + side * 0.06 * tau / teeth))
                assert gap(first, second) <= 0, ("disengaged", name, step, side)
    print(name, len(distances), "positions, face gap", round(min(distances), 4), round(max(distances), 4))


def audit():
    cage = parts("a")
    side = parts("ab")[len(cage) :]
    planets = parts("ac")[len(cage) :]
    pin = shape(parts("d")[0])
    for i, direction in enumerate([1, -1]):
        gear = side[4 * i]
        for j, sign in enumerate([1, -1]):
            small = planets[2 * j]
            check_pair(
                f"side {i + 1}, planet {j + 1}",
                gear,
                small,
                lambda t, s=direction: rx(s * t),
                lambda t, s=sign: ry(s * t),
                16,
                10,
            )
        # Each end of the pin passes through the planet, washer and cage bush.
        for seat in (planets[2 * i], planets[2 * i + 1], cage[6 * (1 - i) + 5]):
            assert 0.005 < gap(pin, shape(seat)) < 0.1
        assert gap(shape(side[4 * i + 1]), shape(cage[6 * (1 - i)])) <= 1e-4
    crown = parts("e")
    # Follow a single mesh from inside the gearbox to the working flanks.
    pinion = parts("e", gearbox)[0]
    assert pinion[:, 2].min() == -54 and 83 < pinion[:, 2].max() < 83.2
    assert any(np.array_equal(m, pinion) for m in parts("h"))
    check_pair("crown and pinion", crown[0], pinion, lambda t: rx(-t), lambda t: rz(-t), 31, 8)
    # Separate the back of the pinion from both races, on the same shaft.
    outer, inner, *balls = parts("f", gearbox)
    carrier = parts("h", gearbox)[-2]
    assert len(balls) == 12
    assert gap(shape(pinion), shape(inner)) < 1e-4
    assert gap(shape(outer), shape(carrier)) < 1e-4
    bevel = pinion[pinion[:, 2] >= 67]
    assert bevel[:, 2].min() - outer[:, 2].max() >= 8.99
    neck = pinion[pinion[:, 2] == 49]
    assert len(neck) and gap(shape(outer), shape(pinion)) > 4.5
    for i, ball in enumerate(balls):
        assert gap(shape(ball), shape(balls[i - 1])) > 0.5
        for race in outer, inner:
            assert -1e-6 <= gap(shape(ball), shape(race)) < 0.06
    # Surface contact alone cannot distinguish a seat from a penetration.
    for obj, expected in (
        (outer, (11.5 / np.cos(pi / 72), 14)),
        (inner, (5, 7.5)),
        (neck, (5, 7)),
        (carrier, (14, 18)),
    ):
        radius = np.linalg.norm(obj[:, :2] + [12, 23], axis=1)
        r = radius[radius > 0.001]
        np.testing.assert_allclose([r.min(), r.max()], expected, atol=1e-4)
    print("Both cross-pin seats, both side seats and twelve bearing balls checked")


if __name__ == "__main__":
    audit()
