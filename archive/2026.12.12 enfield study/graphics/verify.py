"""Audit the delivered manuscript, all recipes and the decoded images. No engine replay."""

import re
from collections import Counter
from itertools import permutations
from math import cos, hypot, pi, sin, tau

import numpy as np
from PIL import Image

from inventory import check_names, check_tree, survey
from motion import (
    PRIMARY,
    SECONDARY,
    TOP,
    brake_angles,
    cam_lift,
    crank_angle,
    crank_pose,
)
from plate import ART, CHAPTERS, path, pieces, returns, routes
from render import duration, frames
from review import thumb


def changes(im, other):
    def on_paper(a):
        p = Image.new("RGB", a.size, "#e9e7e1")
        p.paste(a, (0, 0), a)
        return np.asarray(p, dtype=np.int16)

    return np.count_nonzero(np.max(abs(on_paper(im) - on_paper(other)), axis=2) > 35)


def translated(reference, result, area):
    """Find a visible landmark at native resolution, allowing translation only."""
    left, top, right, bottom = (v * 4 for v in area)
    patch = np.asarray(reference.crop((left, top, right, bottom)), dtype=np.int16)
    y, x = np.where(patch[:, :, 3] > 150)
    assert len(x) > 80 * 16, area
    # Score possible origins on a sample of the solid surface. Narrow the
    # search as we go, then compare the entire region at playing size.
    image = np.asarray(result, dtype=np.int16)
    rows, cols = np.indices(
        (result.height - patch.shape[0] + 1, result.width - patch.shape[1] + 1)
    )
    rows, cols = rows.ravel(), cols.ravel()
    scores = np.zeros(len(rows), dtype=int)
    for i in np.linspace(0, len(x) - 1, 64, dtype=int):
        scores += np.abs(image[rows + y[i], cols + x[i]] - patch[y[i], x[i]]).sum(
            axis=1
        )
        if len(rows) > 512:
            best = np.argpartition(scores, len(rows) // 2)[: len(rows) // 2]
            rows, cols, scores = rows[best], cols[best], scores[best]
    best = scores.argmin()
    # Compression noise can put the sampled minimum one pixel off. Refine
    # the translation using the full landmark before testing all the fits.
    col, row = int(cols[best]), int(rows[best])
    h, w = patch.shape[:2]
    _, x0, y0 = min(
        (np.abs(image[j:j+h, i:i+w] - patch).sum(), i, j)
        for j in range(max(0, row - 1), min(result.height - h, row + 1) + 1)
        for i in range(max(0, col - 1), min(result.width - w, col + 1) + 1)
    )
    return x0 - left, y0 - top


def registered(reference, result, *areas):
    # Apply one translation to every landmark, including both indicators.
    dx, dy = translated(reference, result, areas[0])
    for area in areas:
        l, t, r, b = (v * 4 for v in area)
        size = ((r - l) // 4, (b - t) // 4)
        before = reference.crop((l, t, r, b)).resize(size, Image.Resampling.LANCZOS)
        after = result.crop((l + dx, t + dy, r + dx, b + dy)).resize(
            size, Image.Resampling.LANCZOS
        )
        delta = changes(before, after)
        assert delta < 40, (area, dx, dy, delta)
    return dx, dy


def check_cover_fit(a, k):
    """Measure the mounting point relative to the grab rail or kick starter."""
    if a in ("foam", "cover"):
        base, anchor = "pan", (6, 0, 29, 32)
    else:
        base, anchor = "unit", (63, 57, 93, 80)
    with Image.open(path(base, 20)) as source, Image.open(path(k, 20)) as target:
        dx, dy = registered(source.convert("RGBA"), target.convert("RGBA"), anchor)
    # Offset from the landmark to the top left of the fitted surface.
    # Compare the first of the two rocker covers.
    u, v = {
        "foam": (17, 32),
        "cover": (11, 28),
        "covers": (-70, 45),
        "rockercap": (80, -52),
    }[a]
    x, y = round(anchor[0] + u + dx / 4), round(anchor[1] + v + dy / 4)
    result = thumb(k, 20)
    loose = thumb(a, 20)
    solid = loose.getchannel("A").point(lambda v: 255 if v > 235 else 0)
    piece = loose.crop(solid.getbbox())
    fitted = result.crop((x, y, x + piece.width, y + piece.height))
    pixels = np.asarray(piece, dtype=np.int16)
    interior = pixels[:, :, 3] > 235
    difference = np.max(abs(pixels - np.asarray(fitted)), axis=2)
    # Fitting can cast shadows and alter the reflection from nearby parts.
    assert np.mean(difference[interior] > 35) < 0.10, a


def check_registration():
    """Track features on the rendered receiver, even when its outline grows."""
    # Each rectangle surrounds a feature that stays exposed on every route.
    # The selected area must contain actual artwork in the starting view.
    for n, origin, *areas in [
        (6, "slide", (0, 1, 62, 54)),
        (9, "gearcase", (75, 0, 210, 40)),
        (10, "oiled", (19, 6, 154, 99)),
        (15, "crown", (33, 7, 76, 65)),
        (15, "sliderleg", (15, 107, 41, 142)),
        (16, "framebare", (170, 27, 277, 134)),
        (17, "casque", (5, 62, 49, 112), (137, 35, 170, 91)),
        (17, "clamped", (3, 1, 288, 115)),
        (18, "frame", (89, 7, 168, 39)),
        (19, "tankbody", (189, 47, 258, 134)),
    ]:
        with Image.open(path(origin, n)) as source:
            original = source.convert("RGBA")
        for k in CHAPTERS[n - 1][1]:
            if not pieces[origin] < pieces[k]:
                continue
            # The slide moves into a different receiver after the needle fit.
            if n == 6 and k != "meter":
                continue
            with Image.open(path(k, n)) as result:
                registered(original, result.convert("RGBA"), *areas)

    # The bulb changes the middle of the reflector. The translucent lens
    # changes its whole face, so compare the outline of its rim instead.
    bowl, lit, lens, beam = [thumb(k, 17) for k in ("mirror", "lit", "lens", "beam")]
    assert bowl.size == lit.size and lens.size == beam.size
    assert changes(bowl.crop((0, 40, 83, 77)), lit.crop((0, 40, 83, 77))) < 10

    def outline(pic):
        return pic.getchannel("A").point(lambda a: 255 if a > 150 else 0).getbbox()

    assert outline(lens) == outline(beam)
    assert outline(bowl) == outline(lit)
    # Both mirrors stay the same distance apart when the bar is clamped.
    loose, fitted = (outline(thumb(k, 17)) for k in ("handle", "clamped"))
    assert abs((loose[2] - loose[0]) - (fitted[2] - fitted[0])) <= 1


# Clear space beneath the running bike, occupied by the parked stand in 22.
STAND_FEET = (128, 211, 159, 240)


def check_ride(poses):
    """Check both wheels through the fades and across the loop seam."""
    for name, area in [
        ("Rear", (44, 148, 114, 221)),
        ("Front", (271, 161, 327, 222)),
    ]:
        wheel = [p.crop(area) for p in poses]
        deltas = [changes(a, b) for a, b in zip(wheel, wheel[1:] + wheel[:1])]
        assert min(deltas) > 100, (name, "wheel paused")
        print(name, "wheel, minimum change and seam", min(deltas), deltas[-1])

    for name, area in [
        ("Front axle", (274, 193, 282, 202)),
        ("Rear axle", (72, 175, 78, 181)),
        ("Silencer", (38, 185, 92, 193)),
    ]:
        fixed = poses[0].crop(area)
        assert all(changes(fixed, p.crop(area)) == 0 for p in poses), (name, "moved")
    assert all(
        p.crop(STAND_FEET).getchannel("A").getextrema()[1] < 100 for p in poses
    ), "Stand down"


def check_installation():
    """Exercise every order of the controls, covers and final installation."""
    for n, base, target, additions, expected in [
        (17, "casque", "bars", ("beam", "speedo", "handle"), 6),
        (18, "steered", "roller", ("front", "rear", "bars"), 6),
        (20, "unit", "enclosed", ("covers", "rockercap"), 2),
        (
            21,
            "chainshield",
            "runner",
            ("airbox", "battery", "carb", "spark", "pipe"),
            60,
        ),
        (22, "runner", "bullet", ("tank", "tools", "saddle", "rests"), 24),
    ]:
        recipes = CHAPTERS[n - 1][2]
        fits = {(a, b): k for a, b, k in recipes}
        used = set()
        preliminaries = {
            17: [("bulb", "mirror", "lit"), ("lens", "lit", "beam")],
            18: [
                ("race", "frame", "neck"),
                ("backguard", "frame", "guarded"),
                ("backguard", "neck", "readyframe"),
                ("race", "guarded", "readyframe"),
                ("forks", "readyframe", "steered"),
            ],
            20: [("foam", "pan", "cushion"), ("cover", "cushion", "saddle")],
            21: [
                ("enclosed", "roller", "engined"),
                ("finalchain", "engined", "driven"),
                ("chainguard", "driven", "chainshield"),
            ],
        }
        for a, b, result in preliminaries.get(n, []):
            assert fits[a, b] == result
            used.add((a, b))
        count = 0
        for order in permutations(additions):
            receiver = base
            for item in order:
                if item == "battery" and "airbox" not in pieces[receiver]:
                    assert (item, receiver) not in fits
                    break
                used.add((item, receiver))
                receiver = fits[item, receiver]
            else:
                assert receiver == target, order
                count += 1
        assert count == expected and used == fits.keys()
    # The same assembly is rendered in different scenes. Allow sampling noise.
    for k, n, next_k, next_n in [
        ("roller", 18, "roller", 21),
        ("runner", 21, "runner", 22),
        ("bullet", 22, "running", 23),
    ]:
        before, after = thumb(k, n), thumb(next_k, next_n)
        assert before.size == after.size, k
        delta = changes(before, after)
        if next_k == "running":
            # Only the centre stand folds back at the handoff. Compare
            # everything outside its two silhouettes at the same coordinates.
            stand = (90, 179, 161, 240)
            delta -= changes(before.crop(stand), after.crop(stand))
            assert (
                np.count_nonzero(np.asarray(before.crop(STAND_FEET))[:, :, 3] > 150)
                > 200
            )
        assert delta < 100, (k, delta)


def main():
    manuscript = (ART.parent / "enfield.md").read_text()
    check_tree(manuscript, survey())
    check_installation()
    check_registration()
    wanted = set(re.findall(r"!\[[^\]]*\]\((assets/[^)]+|icon\.png)\)", manuscript))
    present = {
        str(p.relative_to(ART.parent))
        for p in ART.rglob("*")
        if p.is_file() and not p.name.startswith(".")
    }
    if (ART.parent / "icon.png").is_file():
        present.add("icon.png")
    assert wanted == present, (wanted - present, present - wanted)
    with Image.open(ART / "items" / "mountings.webp") as detail:
        assert detail.size == (1000, 688) and detail.n_frames == 1
        detail.load()
    # Compare the front tyre on every complete chassis, including alternate
    # fitting orders. Comparing mirrored wheel spacing would miss a reversal.
    tread = (260, 220, 318, 248)
    reference = thumb("roller", 18)
    assert np.count_nonzero(np.asarray(reference.crop(tread))[:, :, 3] > 150) > 400
    totals = Counter()
    animated = set()
    assert abs(TOP - 5.32) < 1e-8
    for n, (_, items, recipes) in enumerate(CHAPTERS, 1):
        start = {
            x
            for a, b, _ in recipes
            for x in (a, b)
            if x not in routes or returns.get(x) == n
        }
        if recipes:
            totals["states"] += check_names(n, start, recipes)
        assert len(start) <= 9, (n, start)
        totals["peak"] = max(totals["peak"], len(start))
        for k in items + [x for x in start if returns.get(x) == n]:
            dest = path(k, n)
            assert str(dest.relative_to(ART.parent)) in wanted, dest
            totals["views"] += 1
            if "framebare" in pieces[k]:
                view = thumb(k, n)
                if {"hub", "rearhub"} <= pieces[k] and "casque" not in pieces[k]:
                    # The front tyre stays aligned despite the shorter crop.
                    registered(
                        Image.open(dest).convert("RGBA"),
                        Image.open(path("roller", 18)).convert("RGBA"),
                        (260, 147, 318, 168),
                    )
                elif not {"hub", "rearhub"} <= pieces[k]:
                    # The steering head, then the handlebar, rises on the right.
                    y, x = np.where(np.asarray(view)[:, :, 3] > 150)
                    assert x[y < y.min() + 6].mean() > view.width / 2, (n, k)
                else:
                    assert view.size == reference.size, (n, k)
                    assert changes(reference.crop(tread), view.crop(tread)) < 30, (n, k)
            with Image.open(dest) as im:
                margins = np.array(im.size * 2)
                assert min(im.size) >= 176 and im.width <= 1480, (k, im.size)
                assert dest.name.endswith("-animated.webp") == (im.n_frames > 1), dest
                if im.n_frames > 1:
                    animated.add(k)
                    totals["motion"] += 1
                    assert im.info.get("loop") == 0
                poses = []
                elapsed = 0
                starts = []
                for i in range(im.n_frames):
                    im.seek(i)
                    pic = im.convert("RGBA")
                    x, y, x1, y1 = pic.getbbox()
                    gaps = (x, y, im.width - x1, im.height - y1)
                    assert min(gaps) > 0, (k, i)
                    margins = np.minimum(margins, gaps)
                    if i == 0 and max(x1 - x, y1 - y) < 200:
                        print("Small", n, k, round(max(x1 - x, y1 - y) / 4))
                    if im.n_frames > 1:
                        starts.append(elapsed)
                        elapsed += im.info["duration"]
                        totals["decoded"] += 1
                        poses.append(pic.resize((im.width // 4, im.height // 4)))
                # Allow the soft shadow and the 44 px minimum target. For
                # moving items the pickup rectangle covers all poses together.
                for gap, span in zip(margins, im.size * 2):
                    assert gap <= 32 or span <= 177, (n, k, gap, span)
                if poses:
                    motion = [
                        changes(a, b) for a, b in zip(poses, poses[1:] + poses[:1])
                    ]
                    first_second = [
                        delta for delta, t in zip(motion, starts[1:]) if t < 1000
                    ]
                    print(
                        k,
                        len(poses),
                        "frames. Max change first second, whole cycle, seam",
                        max(first_second, default=0),
                        max(motion),
                        motion[-1],
                    )
                    assert max(first_second, default=0) > 0, k
                    assert min(motion) > 0 and len(poses) == frames[k], k
                    assert starts == [i * duration(k) for i in range(frames[k])], k
                    if k == "running":
                        with Image.open(path("bullet", 22)) as still:
                            assert im.size == still.size
                        check_ride(poses)
        for a, b, k in recipes:
            totals["recipes"] += 1
            assert pieces[k] == pieces[a] | pieces[b] and not pieces[a] & pieces[b]
            before, after = thumb(b, n), thumb(k, n)
            if n == 20:
                check_cover_fit(a, k)
            if before.size == after.size:
                delta = changes(before, after)
                if a in ("finalchain", "chainguard"):
                    # Both far-side fits must be visible inside the cutaway.
                    window = (74, 145, 175, 187)
                    assert changes(before.crop(window), after.crop(window)) > 200, a
                if delta < 100:
                    print("Subtle", n, k, a, delta)
                assert delta > 0, (n, k, a)
            elif min(after.width - before.width, after.height - before.height) < -4:
                print("Check receiver scale", n, b, k, before.size, after.size)
    assert pieces["bullet"] == set(pieces) - set(routes) - {"running"}
    # The small gear, flywheel and small sprocket share one crank. During
    # the clutch demonstration the drum advances exactly 50 chain pitches.
    assert abs(crank_angle("chain", 1) / tau - 2) < 1e-9
    assert abs(crank_angle("chain", 1) / (tau * PRIMARY) * 56 - 50) < 1e-9
    assert abs(crank_angle("running", 1) / (tau * PRIMARY) - SECONDARY) < 1e-9
    # Opening the linked arms must spread the shoes only as far as the drum.
    for i in range(361):
        arm, swing = brake_angles(i / 360)
        reach = 87.7 + 2 * hypot(21, 70) * sin(swing / 2)
        assert 87.7 - 1e-8 <= reach <= 88.9 + 1e-8
        if i == 180:
            assert abs(reach - 88.9) < 1e-8
        contact = 9 * cos(arm + swing) + 8.5 * sin(arm + swing) + 1
        assert abs(contact + 11 - 21 * cos(swing) - 140 * sin(swing)) < 1e-8
    for i in range(720):
        t = i * pi / 180
        x, y, height = crank_pose(t)
        assert abs(hypot(x, height - y) - 175) < 1e-6 and 129.999 <= height <= 220.001
        if pi * 1.5 < t < 2.5 * pi:
            assert cam_lift(t, -1) == cam_lift(t, 1) == 0
    assert set(frames) == animated
    print(totals, len(returns), "returns", len(pieces["bullet"]), "leaf supplies")


if __name__ == "__main__":
    main()
