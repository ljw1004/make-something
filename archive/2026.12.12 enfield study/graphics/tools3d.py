"""Small solid-model library. X points forwards, Z upwards, Y through the axles."""

from math import cos, pi, sin, tau

import bpy
import numpy as np

from forge import (
    blue,
    group,
    mesh,
    metal,
    slab,
    sleeve,
    steel,
    turn,
)

paint = metal("Stove enamel", (0.005, 0.004, 0.003), (0.016, 0.022, 0.028), 0.12, 0.012)
copper = metal("Copper", (0.105, 0.037, 0.015), (0.52, 0.214, 0.104), 0.395, 0.07)
gold = metal("Gold leaf", (0.53, 0.21, 0.03), (1, 0.69, 0.21), 0.15, 0.015)


def finish(name, rgb, rough, relief=0.05, gloss=0):
    m = metal(name, tuple(v * 0.55 for v in rgb), rgb, rough, relief)
    p = m.node_tree.nodes.get("Principled BSDF")
    p.inputs["Metallic"].default_value = gloss
    return m


rubber = finish("Rubber", (0.024, 0.024, 0.025), 0.56, 0.19)
leather = finish("Vinyl", (0.026, 0.023, 0.021), 0.34, 0.14)
red = finish("Oxblood", (0.47, 0.016, 0.007), 0.16, 0.019, 0.28)
white = finish("Porcelain", (0.92, 0.89, 0.77), 0.23)
tan = finish("Cork", (0.36, 0.154, 0.047), 0.52, 0.2)
glass = finish("Fluted glass", (0.52, 0.66, 0.7), 0.09, 0.013, 0.65)
cream = finish("Cotton", (0.75, 0.56, 0.31), 0.55, 0.17)
paint.node_tree.nodes.get("Principled BSDF").inputs["Coat Weight"].default_value = 0.4
roots = {}
actions = []


def part(k, pos=(0, 0, 0), parent=None, angle=0):
    g = group(k)
    g.parent = parent
    g.location = pos
    g.rotation_euler.y = angle
    roots.setdefault(k, []).append(g)
    return g


def joint(p, pos=(0, 0, 0), angle=0):
    g = group("joint")
    g.parent = p
    g.location = pos
    g.rotation_euler.y = angle
    return g


def block(p, m, c, size, e=1):
    w, d, h = (v / 2 for v in size)
    obj = slab(
        p,
        m,
        [(-w, -h), (w, -h), (w, h), (-w, h)],
        d,
        0,
        min(e, w * 0.95, d * 0.95, h * 0.95),
    )
    obj.location = c
    return obj


def ring(p, m, c, r, b, d, axis="y", e=0.55, gap=0):
    obj = sleeve(
        p,
        m,
        r,
        max(0.02, b),
        -d / 2,
        d / 2,
        pos=c,
        shaft=axis == "y",
        edge=min(e, (r - b) * 0.45, d * 0.44),
        gap=gap,
    )
    if axis == "x":
        obj.rotation_euler.y = pi / 2
    return obj


def wheel(p, m, c, r, d, axis="y", e=0.6):
    return ring(p, m, c, r, 0, d, axis, e)


def path(p, m, coords, r, smooth=False, closed=False):
    data = bpy.data.curves.new("Bend", "CURVE")
    data.dimensions = "3D"
    data.resolution_u = 6
    data.bevel_depth = r
    data.bevel_resolution = 2
    data.use_fill_caps = True
    sp = data.splines.new("BEZIER" if smooth else "POLY")
    pts = sp.bezier_points if smooth else sp.points
    pts.add(len(coords) - 1)
    for pt, c in zip(pts, coords):
        if smooth:
            pt.co = c
            pt.handle_left_type = pt.handle_right_type = "AUTO"
        else:
            pt.co = (*c, 1)
    sp.use_cyclic_u = closed
    obj = bpy.data.objects.new("Tube", data)
    bpy.context.scene.collection.objects.link(obj)
    obj.parent = p
    data.materials.append(m)
    return obj


def bar(p, m, a, b, r):
    return path(p, m, [a, b], r)


def bolt(p, x, y, z, r=5, m=steel):
    wheel(p, blue, (x, y, z), r * 1.18, r * 0.38)
    return slab(
        p,
        m,
        [(x + r * cos(i * pi / 3), z + r * sin(i * pi / 3)) for i in range(6)],
        r * 0.42,
        y - r * 0.4,
        r * 0.14,
    )


def coil(p, m, x, y, z, r, h, count, wire, axis="z"):
    coords = []
    for t in np.linspace(0, 1, int(20 * count) + 1):
        a = t * tau * count
        u, v = r * cos(a), r * sin(a)
        coords.append(
            (x + u, y + v, z + h * t) if axis == "z" else (x + h * t, y + u, z + v)
        )
    return path(p, m, coords, wire)


def polar(c, r, a):
    return (c[0] + r * sin(a), c[1], c[2] + r * cos(a))


def gear(p, m, c, r, n, w, hole=5, axis="y", phase=0):
    g = joint(p, c)
    if axis == "x":
        g.rotation_euler.z = -pi / 2
    step = tau / n
    t = r / n * 1.65
    ring(g, m, (0, 0, 0), r - t * 0.72, hole, w, e=0.45)
    for i in range(n):
        a = step * i + phase
        tooth = block(
            g,
            m,
            polar((0, 0, 0), r, a),
            (step * r * 0.47, w, t * 1.95),
            min(0.8, t * 0.29),
        )
        tooth.rotation_euler.y = a
    return g


def arc(p, m, c, r, b, d, start, span):
    o = ring(p, m, c, r, b, d, gap=tau - span)
    o.rotation_euler.y = start - pi / 2 + 0.94 - (tau - span) / 2
    return o


def rounded(p, m, c, r):
    obj = turn(
        p,
        m,
        [
            (max(0.01, cos(a) * r[0]), sin(a) * r[2])
            for a in np.linspace(-pi / 2, pi / 2, 25)
        ],
        pos=c,
        shaft=False,
        edge=0,
    )
    obj.scale.y = r[1] / r[0]
    return obj


def loft(p, m, rows, power=0.76):
    # Cross sections normal to X, described by centre, half breadth and half depth.
    verts = []
    faces = []
    n = 48

    def curve(v):
        return (1 if v >= 0 else -1) * abs(v) ** power

    for i, (x, y, z, w, h) in enumerate(rows):
        for j in range(n):
            a = j * tau / n
            verts.append((x, y + w * curve(cos(a)), z + h * curve(sin(a))))
            if i:
                b = (i - 1) * n + j
                d = (i - 1) * n + (j + 1) % n
                faces.append((b, d, d + n, b + n))
    faces += [tuple(reversed(range(n))), tuple(range(len(verts) - n, len(verts)))]
    obj = mesh(p, m, verts, faces, (0, 0, 0), 0)
    for f in obj.data.polygons:
        f.use_smooth = True
    mod = obj.modifiers.new("Form", "SUBSURF")
    mod.levels = 1
    mod.render_levels = 2
    return obj
