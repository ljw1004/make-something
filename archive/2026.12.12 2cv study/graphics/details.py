"""Companion 2CV illustrations for discoveries and encyclopedia pages."""

import sys
from math import tau

import numpy as np
from bake import angle, art, limits, picture, work
from chassis import power, wheels
from encode import publish
from instruments import wipers
from metal import COPPER, Plate, rx, ry
from motor import tank
from transmission import rear


def brace_socket():
    # Same turned hexagons as the loose items. Compensate for the nut's
    # bench magnification to give its six flats clearance inside the brace.
    q = Plate("h")
    wheels(q)
    nut = Plate("e", data=q.data)
    wheels(nut.at((23, 46, 55), s=0.48))
    return q


ARM_VIEW = rx(0.46) @ ry(-0.68)


def rear_mounts():
    # A single rear arm before assembly. Circle the pivot and the seat on
    # the arm beside the hub. The rear axle on the bench stays bare.
    q = Plate("abcdeh")
    rear(q)
    for x, y, z, r in [(17, 0, 0, 22), (19, -9, -52, 14)]:
        # Keep the two annotation rings in the plane of the paper.
        mark = q.at((x, y, z), ARM_VIEW.T)
        mark.ink([(r * np.cos(t), r * np.sin(t), 100)
                  for t in np.linspace(0, tau, 81)], 1.2, COPPER)
    return q


def fuel_supply():
    # Section the floor over the tank. The deck has a short closing sheet
    # between the rear rails at z=-110. Leave the rails and crossbar intact.
    q = Plate("abcdefghi")
    power(q)
    sheet = q.data[1][:, :3]
    np.testing.assert_allclose(sheet.mean(axis=0), [0, 6, -110], atol=0.5)
    del q.data[1]
    # Chapter 6 tank, pickup and filler, using the original section. The
    # tank sits abaft the axle. A wider teaching pipe follows the right rail.
    p = Plate("abcd", data=q.data).at((17.4, -2, -111), s=0.58)
    tank(p)
    pickup = p.org + p.rot @ [-14, 44, 0]
    # Engine is reversed twice, once for the clutch, once for installation.
    # Meet the existing copper tail of the pump on the complete engine.
    pump = np.array([0, 25, 132.24]) + 0.26 * (
        np.array([69, 64, -23]) + 0.53 * np.array([-65, 13, -55]))
    q.pipe([pickup, (28, 23.52, -111), (37, 18, -100), (37, 16, -80),
            (37, 16, 48), (36, 36, 73), (33, 43, 101),
            (pump[0], pump[1], 108), pump], 2, COPPER)
    return q


def hand_sweep(t):
    q = Plate("abcdefgh")
    wipers(q, hand=t)
    return q


def render(name, frames, view, width):
    poses = [np.vstack(p.data) for p in frames]
    bounds = [limits(p, view) for p in poses]
    box = (np.min([lo for lo, _ in bounds], axis=0), np.max([hi for _, hi in bounds], axis=0))
    scale = width / (box[1][0] - box[0][0])
    images = [picture(v, view, scale, box) for v in poses]
    if len(images) == 1:
        source = work / f"{name}.png"
        images[0].save(source)
    else:
        source = work / f"{name}.webp"
        images[0].save(source, save_all=True, append_images=images[1:], loop=0,
                       lossless=True, duration=75, method=0)
    publish(source, art / f"{name}.webp", work)


if __name__ == "__main__":
    jobs = {
        19: lambda: render("rear-mounts", [rear_mounts()], ARM_VIEW, 830),
        22: lambda: render("brace-socket", [brace_socket()], rx(0.26) @ ry(0.83), 860),
        25: lambda: render("chassis-fuel", [fuel_supply()], rx(0.92) @ ry(-1.18), 1300),
        29: lambda: render("wipers-by-hand", [hand_sweep(tau * i / 42) for i in range(42)], angle(29), 1280),
    }
    for chapter in list(map(int, sys.argv[1:])) or jobs:
        jobs[chapter]()
