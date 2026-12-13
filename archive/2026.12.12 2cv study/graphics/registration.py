"""Compare recipes with the projected bounds and scale of their saved icons."""

import json
from collections import Counter
from hashlib import sha256
from math import pi, tau

import numpy as np
from bake import Plate, angle, base, families, motion_frames, picture, recipes, rows, work
from metal import UP, X, rx, ry
from PIL import Image, ImageSequence

# Non-additive fits have to explain the entire difference. Each triple
# counts meshes taken out of A, taken out of B, then added in their place.
# A zero in the middle means *every* existing receiver surface must survive.
# Keep this independent of the model. Reinspect changed rows before updating.
FITS = {
    1: {"145 19j": (13, 0, 13), "e56 ej7": (1, 0, 1), "f78": (35, 0, 35)},  # opposite bank
    2: {"d23 g67 g39": (0, 0, 2), "536 597": (0, 0, 4)},  # paired valve gear
    3: {"467": (46, 0, 46)},  # second head
    4: {"d23 193": (0, 0, 9), "536": (0, 3, 3)},  # oil section enters and leaves motion
    5: {"hg5": (0, 0, 7)},  # collector details
    6: {"fe4": (0, 0, 2), "h56": (0, 1, 1), "678": (27, 0, 27)},  # valves, first lift, reduced pump
    7: {"c12": (0, 0, 2)},  # float pivot
    9: {"536 5j7": (0, 0, 1), "h67 h3j": (0, 0, 3), "7i8": (53, 0, 59)},  # wiring, both plugs firing
    10: {"fe3": (1, 0, 6), "h45": (0, 0, 9), "7i8": (123, 0, 123)},  # springs, fingers, rear face
    13: {"ba1": (0, 0, 4), "c12": (0, 0, 2)},  # opposing bevels
    14: {"ba1": (0, 0, 1), "c12": (0, 0, 4), "3f4 398": (0, 0, 6)},  # cups, boots and shoes
    15: {"ba1": (0, 0, 3), "hi7": (13, 0, 26), "678": (42, 0, 84)},  # cups, drums, shafts
    16: {"567 538": (0, 0, 9)},  # both track rods
    17: {"ba1": (0, 0, 1), "ih7": (15, 0, 30), "678": (37, 0, 74)},  # second bush, bearings and arms
    18: {"gf6": (16, 0, 32), "567": (42, 0, 84)},  # rear corners
    19: {"3i7 398": (35, 0, 70), "678 6i9": (9, 0, 24)},  # friction and inertia dampers
    20: {"3f8": (0, 0, 7), "h89": (0, 0, 2)},  # second spring and eye
    21: {"ba1 b92": (0, 0, 4), "ed3": (0, 0, 1), "h34": (0, 0, 3), "467": (0, 0, 24),
         "g56 f86": (0, 0, 88)},  # mounts, ties and the rear set of dampers
    22: {
        "1c2 ac0": (1, 0, 1),
        "d23": (0, 6, 3),  # tube section closed by rim
        "3i6": (51, 0, 204),
        "e67 ej8": (1, 0, 24),
        "578 56j": (8, 0, 9),
    },  # wheels, nuts, stowed jack
    23: {"637 l38": (0, 0, 1), "h56 h4k": (0, 0, 3)},  # pushrod, fluid in feed ports
    24: {"5e6": (0, 0, 16)},  # second cable
    26: {"fe4": (0, 0, 20), "g45": (3, 0, 6)},  # three cells and two links
    27: {"367 34j": (24, 0, 48)},  # both lamps
    29: {"4g5": (0, 0, 17), "536 597": (0, 0, 3)},  # second wiper and crank connection
    30: {"cb1 d12": (0, 0, 1), "0b2": (0, 0, 2)},  # hooks and loops
    32: {"ba1 bjl 467 438": (0, 0, 3)},  # pairs of bows and straps
    33: {"i78": (0, 0, 7)},  # second rear wing
    34: {"gh5 hj6": (0, 0, 9)},  # second front wing
    35: {"ef4": (0, 0, 1)},  # horn lead
}


def expected_changes():
    fits = {
        (n, rule): delta
        for n, groups in FITS.items()
        for rules, delta in groups.items()
        for rule in rules.split()
    }
    for a, b, k in rows[29]["recipes"]:
        if a == "2":  # Ten representative straps on each of two surfaces.
            fits[30, a + b + k] = (9, 0, 180)
        elif a == "g":  # Two front feet.
            fits[30, a + b + k] = (0, 0, 2)
    return fits


def meshes(n, keys):
    plate = Plate(keys)
    families[n - 1](plate)
    return plate.data


def solids(data):
    # All vertices, in the assembly's coordinates, with normals and paint.
    # A bag preserves multiplicity even when two solids coincide exactly.
    return Counter(sha256(m).digest() for m in data)


def difference(a, b, result):
    # Reserve the receiver first. Never credit a single copy to both inputs.
    fitted = result - b
    return ((a - fitted).total(), (b - result).total(), (fitted - a).total())


def handoff(source, dest, rot, at):
    p = Plate("")
    p = p.at(at, rot)
    p.add(source)
    np.testing.assert_allclose(p.data[0], dest, rtol=0, atol=0.0001)


# Each new return has to match its source unless it is a reviewed change
# of section or a change in the physical span of an assembly.
SECTIONS = {
    (3, "a"): "9ad553a6778df7db",  # crank and barrels, close the cutaway
    (3, "f"): "d2c4fe38b788574d",  # valve gear, show the closed head
    (8, "i"): "a1aa304532e4f396",  # pump and forward pipe, tank stays at the rear
    (15, "h"): "31a1c6f1ec5710ed",  # shoes enclosed in the drum
    (21, "d"): "52c0d0df1d605ac9",  # spring pot closed, ties extended
    (25, "d"): "aae70a7f0a593a7e",  # drive shafts articulated towards the hubs
    (25, "h"): "977f1ac9e3143628",  # cables spread to the two brakes
    (36, "g"): "e4388d19e034a656",  # lower drive cable turned behind the shelf
}


def check_signwriting():
    # The same artwork can be consistently skewed in every return. Check its
    # straight strokes against the actual door axes before camera projection.
    from coach import egg_sign

    for hand in (-1, 1):
        sign = Plate("").at(rot=np.diag([hand, 1, 1]))
        egg_sign(sign)
        # A single straight stroke is a strip of two triangles. Its four
        # corners follow the sill and hinge pillar, in either order.
        strokes = [m for m in sign.data if len(m) == 6]
        assert strokes, "missing straight strokes on the egg sign"
        for m in strokes:
            edges = np.diff(m[:3, :3], axis=0)
            assert np.allclose(edges[:, 2], 0)
            assert np.allclose(np.min(np.abs(edges[:, :2]), axis=1), 0, atol=1e-5), "lettering skewed on door"


def check_returns():
    check_signwriting()
    # Compare all the earlier benches even without the full bake's metrics.
    # Chapter 37 has separate checks for installation and reflected copies.
    copies = {
        (4, "i"): (ry(pi), (0, 0, 0), 0),
        (5, "i"): (ry(pi), (0, 0, 0), 0),
        (8, "a"): (np.eye(3) * 0.4, (0, 89.8, 14), 0),
        (10, "i"): (ry(pi), (0, 0, 0), 0),
        (15, "i"): (np.eye(3) * 0.65, (7.8, 8.95, -4.4), 28),  # two output flanges
        (21, "f"): (np.eye(3) * (83/162), (0, -7 + 11*83/162, 112 - 77*83/162), 0),
        (21, "g"): (np.eye(3) * (83/147), (0, -7 + 13*83/147, -112 + 85*83/147), 0),
        (25, "e"): (ry(pi) * 0.26, (0, 25, 132.24), 0),
        (25, "g"): (np.diag([-1, 1, 1]) @ ry(-1.32) * 0.43, (25, 23, 13), 0),
        (34, "i"): (np.eye(3) * 0.52, (0, 66.7, 130.28), 0),
        (35, "h"): (np.eye(3) * 0.5, (-59, -42, 0), 0),
    }
    origins = {file: (n, k) for n, row in enumerate(rows, 1) for k, file in row["files"].items()}
    checked = set()
    sources = {}
    for n, row in enumerate(rows, 1):
        for key, file in row["returns"].items():
            src, k = origins[file]
            before = meshes(src, recipes(rows[src - 1])[k])
            if n == 37:
                sources[file] = np.vstack(before)
                continue
            after = meshes(n, Counter(key))
            pair = n, key
            checked.add(pair)
            if pair == (17, "h"):
                np.testing.assert_array_equal(angle(src, k), angle(n, key))
            if pair == (36, "g"):
                # The cable and sheath unfold. Check the entire linkage
                # and the lower ferrule and gear as two rigid groups.
                mount = Plate("").at((-28.56, 18.23, -10), s=0.22)
                tail = mount.at((104, -229, 21), rx(pi / 2)).at((80, 71, -31.5))
                assert len(before) == len(after) == 176
                for i, (loose, fitted) in enumerate(zip(before, after)):
                    if i not in (0, 7):
                        site = tail if i == 6 or 12 <= i < 20 else mount
                        handoff(loose, fitted, site.rot, site.org)
            if pair == (8, "i"):
                # The engine-end view leaves the tank behind. Preserve the
                # complete pump and distinguish it from its four connections.
                handoff(np.vstack(meshes(6, "efgh")), np.vstack(after[:-4]), np.eye(3)*0.53, (69, 64, -23))
            if pair == (25, "d"):
                # Check the transaxle before any changes to the joint angles.
                box = meshes(15, "i")
                handoff(np.vstack(box), np.vstack(after[:len(box)]), np.eye(3) * 0.42, (0, 16.327, 62))
                shaft = after[len(box)][:, :3]
                np.testing.assert_allclose((shaft.max(0) + shaft.min(0))[:2] / 2, [0, 25], atol=1e-4)
                assert shaft[:, 2].min() <= 85.541 and shaft[:, 2].max() >= 117
            if pair in SECTIONS:
                # A changed section has no one-to-one triangle mapping. Lock
                # both reviewed shapes, including paint and repeated parts.
                stamp = sha256()
                for side in (before, after):
                    for mesh in side:
                        stamp.update(np.rint(mesh * 1000).astype("<i4"))
                    stamp.update(b"|")
                assert stamp.hexdigest()[:16] == SECTIONS[pair], ("reinspect changed section", pair, file, stamp.hexdigest()[:16])
            elif pair in copies:
                rot, at, extra = copies[pair]
                handoff(np.vstack(before), np.vstack(after[: len(after) - extra]), rot, at)
            else:
                assert solids(before) == solids(after), ("changed returning assembly", pair, file)
    assert len(checked) == sum(len(r["returns"]) for r in rows[:-1])
    assert (SECTIONS.keys() | copies.keys()) <= checked
    check_car(recipes(rows[-1]), rows[-1], sources)
    print(len(checked) + len(sources), "returns checked including final assembly")


def check_car(state, row, sources):
    # These views have no licence to simplify or substitute a previous bench.
    # Specify the placements independently of the car renderer.
    mounts = {
        "c": (np.eye(3), (0, 43, 9)),
        "e": (ry(pi), (0, 46, 43)),
        "f": (X, (64, 0, -9)),
        "g": (UP, (0, 27.5, -111)),
        "h": (np.eye(3) * 0.36, (0, 0, 0)),
    }
    # The dashboard, including its short blades, cannot reach the upper
    # windscreen rail. The glass and rubber must arrive once with the body.
    body = solids(meshes(37, state["b"]))
    pane = solids(meshes(33, "ef"))
    assert (body & pane) == pane and not ((body - pane) & pane)
    assert sources[row["returns"]["e"]][:, 1].max() < 62, "dashboard reaches the top rail"
    for k, path in row["returns"].items():
        handoff(sources[path], np.vstack(meshes(37, state[k])), *mounts.get(k, (np.eye(3), (0, 0, 0))))
    assert set(row["returns"]) == set("abcdefghi")
    assert {
        r for r in row["recipes"] if r[0].isalpha() and r[0] <= "i" and r[1].isalpha() and r[1] <= "i"
    } == {"ba1"}
    loose = {k: solids(meshes(37, k)) for k in "abcdefghi"}
    # The loom unrolls. Account independently for every rigid device from
    # the harness, plus the seven runs of wire connecting the terminals.
    wiring = Plate("")
    for key, position, yaw, size in (
        ("b", (36, 43, 66), 0, 0.24),
        ("h", (18, 60, 61), pi / 2, 0.48),
        ("f", (12, 55, 23), 0, 0.26),
        ("e", (-55, 23, 99), 0, 0.24),
        ("g", (91, 46, -155), pi, 0.36),
    ):
        mount = wiring.at(position, ry(yaw), size)
        for m in meshes(35, key):
            mount.add(m)
    deployed = solids(meshes(37, "bh")) - loose["b"]
    assert not (solids(wiring.data) - deployed), "missing electrical device"
    assert (deployed - solids(wiring.data)).total() == 7, "unaccounted wiring"
    for k, keys in state.items():
        expected = Counter()
        for key in keys:
            expected += deployed if key == "h" and "b" in keys else loose[key]
        if "b" in keys and "c" in keys:
            p = Plate("")
            p.at((0, 43, -60)).add(sources[row["returns"]["c"]])
            expected += solids(p.data)
        if "b" in keys and "f" in keys:
            p = Plate("")
            far = p.at((-64, 0, -9), np.diag([-1, 1, 1]) @ X)
            # Signwriting is readable on each side, so reflect the door
            # frame before the painter letters it.
            families[30](Plate("abcdefghi", 0, p.data, far.rot, far.org))
            expected += solids(p.data)
        assert expected == solids(meshes(37, keys)), ("wrong car contents", k)


def check_proximity(before, after, key):
    # Necessary but insufficient for contact. A visible overlap in projection
    # can hide a gap along the camera axis. Ignore wholly replaced sections.
    added = solids(after) - solids(before)

    def boxes(data):
        return np.asarray([(v[:, :3].min(0), v[:, :3].max(0)) for v in data])

    new = boxes(m for m in after if sha256(m).digest() in added)
    if not len(new):
        return
    old = boxes(before)
    gaps = np.maximum(new[:, None, 0] - old[None, :, 1], old[None, :, 0] - new[:, None, 1])
    distance = np.linalg.norm(gaps.clip(min=0), axis=2).min()
    assert distance <= 0.6, ("addition clear of receiver in model units", key, distance)


def phone(image):
    canvas = Image.new("RGB", image.size, (243, 224, 185))
    canvas.paste(image, mask=image)
    return np.asarray(
        canvas.resize(tuple(round(x / 4) for x in canvas.size), Image.Resampling.LANCZOS), dtype=np.int16
    )


def check_motion(n, k, im, zoom, centre):
    if (n, k) not in {(11, "8"), (12, "8"), (13, "7"), (16, "7"), (17, "8"), (28, "8"), (29, "7")}:
        return
    assert im.n_frames > 1, ("motion missing", n, k)
    from instruments import CABLE_TURNS, DRIVE_FRAMES, PINION_TEETH, road_motion
    from transmission import gearbox, pinion_turn, selector_travel

    samples = motion_frames[n, k] if n == 12 else im.n_frames
    phases = np.linspace(0, tau, samples + 1)
    if (n, k) == (11, "8"):
        # One output turn. The 18-tooth gear advances half a tooth per frame.
        assert tau / im.n_frames <= pi / 18
        for t in phases:
            shaft = Plate("a", t)
            gearbox(shaft)
            marks = np.array([m[:, :2] for m in shaft.data[1:5]])
            centres = (marks.min(1) + marks.max(1)) / 2
            angles = 0.75 * t + np.arange(4) * pi / 2
            expected = [-12, 18] + 4.5 * np.column_stack((np.cos(angles), np.sin(angles)))
            np.testing.assert_allclose(centres, expected, atol=2e-5)

        # A fifth hole or a stray paint mark breaks the quarter-turn symmetry.
        # Render the next (omitted) pose and compare it with the opening pose.
        from bake import build
        half = (np.array(im.size) - 24.5) / (2 * zoom)
        box = centre - half, centre + half
        keys = recipes(rows[n - 1])[k]
        ends = [np.asarray(picture(build(n, keys, t), angle(n), zoom, box), dtype=int) for t in (0, tau)]
        assert np.count_nonzero(abs(ends[0] - ends[1]).max(2) > 30) < 10, "gearbox loop seam"
    if n == 12:
        # Locate the knob, fork and sleeve by matching their loose meshes.
        rest = meshes(12, "abcdefghi")
        tracked = []
        for key, multiplier in [("b", 1), ("d", 1), ("f", -2)]:
            part = Plate(key)
            (gearbox if key == "d" else families[11])(part)
            index = next(i for i, mesh in enumerate(rest) if np.array_equal(mesh, part.data[0]))
            tracked.append((index, multiplier))
        slide = np.array([selector_travel(t) for t in phases])
        np.testing.assert_allclose([slide[0], slide.max(), slide[-1]], [0, 8, 0])
        for t, travel in zip(phases, slide):
            moving = Plate("abcdefghi", t)
            families[11](moving)
            for index, multiplier in tracked:
                expected = rest[index][:, :3] + [0, 0, multiplier * travel]
                np.testing.assert_allclose(moving.data[index][:, :3], expected, atol=2e-5)
    if n == 13:
        # In neutral only the output shaft can move inside the gearbox.
        turns = pinion_turn(phases)
        np.testing.assert_allclose(-turns * 8, phases * 31)
        assert np.max(abs(np.diff(turns))) < pi / 16  # sixteen teeth on the output shaft
        fixed = meshes(12, "abcdefghi")
        output = solids(meshes(11, "e"))
        stationary = [i for i, m in enumerate(fixed) if sha256(m).digest() not in output]
        for t in phases:
            moving = Plate("abcdegh", t)
            families[12](moving)
            assert all(np.array_equal(moving.data[i], fixed[i]) for i in stationary), ("selector moved", t)
    if n in (16, 17):
        # Measure the exported model's eyes and sockets, independently of
        # the formula for the steering arms. The balls arrive only in 17.
        def centre_of(m):
            return (m[:, :3].min(0) + m[:, :3].max(0)) / 2

        for t in phases:
            assembly = Plate("abcdefgh" if n == 16 else "abcdefghi", t)
            families[n - 1](assembly)
            m = assembly.data
            for side, socket, ball in [(-1, 37, 150), (1, 46, 98)]:
                eye = centre_of(m[socket - 4]) - [0, 0, 0.5]
                tip = centre_of(m[socket])
                np.testing.assert_allclose(eye, [side * 13 + 14 * np.sin(t), -6, 16], atol=1e-4)
                np.testing.assert_allclose(np.linalg.norm(tip-eye), np.linalg.norm([115,16,17]), atol=1e-4)
                if n == 17:
                    np.testing.assert_allclose(tip, centre_of(m[ball]), atol=1e-4)
    if (n, k) not in {(28, "8"), (29, "7")}:
        return
    # Follow the three dark recesses in the exported pinion face. Rectify
    # the camera projection and take the phase of the threefold pattern.
    assert im.n_frames == (40 if n == 28 else DRIVE_FRAMES)
    angles = tau * np.arange(240) / 240
    ring = np.column_stack([9*np.cos(angles), 9*np.sin(angles), np.zeros_like(angles)])
    xy = (ring + [-80, -71, 38.1]) @ angle(n)[:2].T
    x, y = (np.array(im.size)/2 + (xy - centre) * [zoom, -zoom]).astype(int).T
    turns = []
    for frame in ImageSequence.Iterator(im):
        dark = 255.0 - np.asarray(frame.convert("L"))[y, x]
        turns.append(-np.angle(dark @ np.exp(3j * angles)))
    actual = np.unwrap(turns) / 3
    # The speedometer loops one uniform turn. With wipers the same cable
    # accelerates and coasts through three turns per complete sweep.
    target = phases if n == 28 else CABLE_TURNS * np.array([road_motion(t)[1] for t in phases])
    # Less than a third of a tooth per frame, including the loop seam.
    assert np.diff(target).max() < tau / (3 * PINION_TEETH)
    np.testing.assert_allclose(actual, target[:-1], atol=np.radians(2.5))
    im.seek(0)


def audit(benches):
    changes = []
    exceptions = {}
    for n, row in enumerate(rows, 1):
        if n not in benches:
            continue
        state = recipes(row)
        parts = {}
        models = {}
        geometry = {}
        pose = json.loads((work / f"{n}.json").read_text())
        objects = {}
        for k, path in row["files"].items():
            zoom, centre, model_hash, file_hash = pose[k]
            data = meshes(n, state[k])
            model = np.vstack(data)
            assert np.isfinite(model).all()
            assert sha256(model).hexdigest() == model_hash, ("stale model", n, k)
            assert sha256((base / path).read_bytes()).hexdigest() == file_hash, ("stale file", path)
            if (n, k) == (26, "b"):
                # A second short cylinder once stopped shy of the windings.
                shaft = data[0][:, 0]
                np.testing.assert_allclose([shaft.min(), shaft.max()], [-122, -16])
            parts[k] = solids(data)
            models[k] = model
            geometry[k] = data
            with Image.open(base / path) as im:
                check_motion(n, k, im, zoom, centre)
                objects[k] = im.convert("RGBA")
        for a, b, k in row["recipes"]:
            assert state[a] + state[b] == state[k]
            assert pose[a][0] >= pose[b][0] == pose[k][0], (n, a, b, k)
            assert np.array_equal(angle(n, b), angle(n, k)), ("camera changed", n, b, k)
            if pose[a][0] == pose[k][0]:
                assert np.array_equal(angle(n, a), angle(n, k))
            check_proximity(geometry[b], geometry[k], (n, a + b + k))
            delta = difference(parts[a], parts[b], parts[k])
            if n != 37 and any(delta):
                exceptions[n, a + b + k] = delta
            # Draw B alone into the exact crop of the saved result. Even a
            # half-pixel rounding error can make an invisible fit look real.
            after = objects[k]
            zoom, centre = pose[k][:2]
            half = (np.array(after.size) - 24.5) / (2 * zoom)
            crop = (centre - half, centre + half)
            before = picture(models[b], angle(n, k), zoom, crop)
            assert before.size == after.size
            change = np.max(abs(phone(before) - phone(after)), axis=2)
            changes.append((int((change > 33).sum()), n, a + b + k))
    print(len(changes), "joins")
    expected = {k: v for k, v in expected_changes().items() if k[0] in benches}
    errors = {
        key: (expected.get(key), exceptions.get(key))
        for key in expected.keys() | exceptions.keys()
        if expected.get(key) != exceptions.get(key)
    }
    assert not errors, ("unexplained geometry, expected and observed", errors)
    print(len(expected), "reviewed changes for copies, installation and motion")
    print("Smallest changes to the receiver", sorted(changes)[:12])
    assert min(changes)[0] > 0
    if 37 not in benches:
        return
    # Hold the landing view to the Chapter 37 projection. At rest, taking
    # out the moving terrain must leave the very same set of painted parts.
    from journey import camera, road, scale

    np.testing.assert_array_equal(camera, angle(37))
    np.testing.assert_allclose(scale, pose["8"][0], rtol=1e-6)

    # The moving axles have an additional transform into body coordinates.
    # Quantise its floating-point roundoff, including negative zero.
    def at_rest(data):
        return solids(np.rint(m * 1000).astype("i4") for m in data)

    assert at_rest(road(0, level=True)) == at_rest(meshes(37, state["8"])), "car changed for the drive"


if __name__ == "__main__":
    import sys

    check_returns()
    if "--returns" not in sys.argv:
        audit(set(map(int, sys.argv[1:])) or set(range(1, 38)))
