"""Read the actual files and lay out each join at the player's 1:4 scale."""

import sys
from hashlib import sha256

import numpy as np
from bake import art, base, motion_frames, recipes, rows
from PIL import Image, ImageDraw, ImageFont, ImageSequence
from scipy.ndimage import label

INK = "#302520"

scratch = base.parents[1] / "runs/deux"
scratch.mkdir(parents=True, exist_ok=True)


def token(n, k):
    files = list((art / "items").glob(f"{n:02}-{k}.*"))
    assert files == [base / rows[n - 1]["files"][k]], (n, k, files)
    return Image.open(files[0])


def small(im):
    return im.convert("RGBA").resize(tuple(round(x / 4) for x in im.size), Image.Resampling.LANCZOS)


def contrast(image):
    pixels = np.asarray(image)
    rgb = pixels[pixels[:, :, 3] > 128, :3]
    assert len(rgb)
    y = rgb @ [0.2126, 0.7152, 0.0722]
    low, mid, high = np.percentile(y, [10, 50, 90])
    return round(mid), round(high - low)


def motion(seq, durations, name):
    # Compare displayed frames, including the return to the first pose.
    paper = Image.new("RGB", seq[0].size, "#f3e0b9")
    frames = []
    for f in seq:
        composite = paper.copy()
        composite.paste(f, mask=f)
        frames.append(np.asarray(composite, dtype=np.int16))

    def changed(x, y):
        return int((np.abs(x - y).max(axis=2) > 33).sum())

    steps = [changed(f, frames[i - 1]) for i, f in enumerate(frames)]
    first = max(changed(f, frames[0]) for f, time in zip(frames, np.cumsum([0] + durations)) if time < 1000)
    assert first > 12 and min(durations) > 0, name
    print(
        "motion",
        name,
        len(seq),
        "first second",
        first,
        "seam",
        steps[0],
        "peak",
        max(steps[1:]),
        "identical neighbours",
        steps.count(0),
    )
    if steps[0] > max(steps[1:]) * 1.5:
        print("inspect seam", name)
    return [contrast(f) for f in seq]


def draw(n):
    row = rows[n - 1]
    labels = row["labels"]
    recipes(row)
    pics = {}
    anim = []
    frames = 0
    signatures = {}
    for k in labels:
        im = token(n, k)
        assert min(im.size) >= 176 and max(im.size) < 1420, (n, k, im.size)
        pics[k] = small(im)
        assert im.getchannel("A").getextrema() == (0, 255), (n, k)
        key = sha256(pics[k].tobytes()).hexdigest()
        if key in signatures:
            print("same", n, k, signatures[key])
        signatures[key] = k
        half_rate = (n, k) in {(16, "7"), (17, "8"), (21, "7")}
        expected = motion_frames.get((n, k), 1)
        if (n, k) == (12, "8"):
            expected = 17  # WebP merges the still poses at each end of the throw.
        elif (n, k) == (28, "8"):
            expected = 40
        assert im.n_frames * (2 if half_rate else 1) == expected, (n, k, im.n_frames)
        if im.n_frames > 1:
            seq, times = [], []
            for frame in ImageSequence.Iterator(im):
                seq.append(small(frame))
                times.append(frame.info["duration"])
            assert im.info["loop"] == 0
            if (n, k) == (10, "8"):
                expected_times = [750, 350] + [80] * 38
                expected_times[14] = expected_times[27] = 300
                assert times == expected_times, times
            elif half_rate:
                assert times == [110] * (expected // 2), (n, k, times)
            elif n == 12:
                # Each stop spans nine 85 ms samples. One straddles the seam.
                assert times == [425] + [85] * 7 + [765] + [85] * 7 + [340], times
            elif n == 28:
                assert times == [40] * 40, (n, k, times)
            elif n == 29:
                assert times == [520] + [40] * (len(seq) - 1), (n, k, times)
            else:
                assert set(times) == {55 if n == 11 or len(seq) > 40 else 85}, (n, k, times)
            tones = motion(seq, times, f"{n}-{k}")
            if min(width for _, width in tones) < 40:
                print("moving contrast", n, k, min(tones))
            anim.append(seq[0 :: max(1, len(seq) // 3)][:3])
            frames += len(seq)
        a = np.asarray(pics[k])
        mask = a[:, :, 3] > 128
        yy, xx = np.where(mask)
        if max(np.ptp(xx), np.ptp(yy)) < 49:
            print("small", n, k)
        clusters = np.bincount(label(mask, np.ones((3, 3)))[0].ravel())[1:]
        if sum(clusters > 14) > 1:
            print("split", n, k, sorted(clusters)[-3:])
        median, spread = contrast(pics[k])
        if spread < 40 or median < 55 or median > 206:
            print("contrast", n, k, median, spread)
    paper = Image.open(art / "yard.webp").convert("RGB").resize((390, 844))
    groups = [[k for k in labels if k in "abcdefghi"]]
    groups = [groups[0][j : j + 3] for j in range(0, len(groups[0]), 3)] + [list(s) for s in row["recipes"]]
    h = [max(pics[k].height for k in g) + 36 for g in groups]
    panel = Image.new("RGB", (1050, 40 + sum(h) + sum(max(i.height for i in g) + 18 for g in anim)))
    for x in range(0, 1050, 390):
        for y in range(0, panel.height, 844):
            panel.paste(paper, (x, y))
    pen = ImageDraw.Draw(panel)
    pen.text(
        (16, 10),
        f"{n}   {row['title']}",
        INK,
        font=ImageFont.truetype("/System/Library/Fonts/Supplemental/GillSans.ttc", 19),
    )
    y = 40
    for j, (g, height) in enumerate(zip(groups, h)):
        for col, k in enumerate(g):
            im = pics[k]
            x = 175 + col * 350
            panel.paste(im, (x - im.width // 2, y + (height - 27 - im.height) // 2), im)
            pen.text(
                (x, y + height - 17),
                labels[k],
                INK,
                anchor="mm",
                font=ImageFont.truetype("/System/Library/Fonts/Supplemental/GillSans.ttc", 14),
            )
        y += height
        pen.line((0, y - 2, 1050, y - 2), "#acbbc0")
    for g in anim:
        for j, im in enumerate(g):
            panel.paste(im, (175 + 350 * j - im.width // 2, y + 6), im)
        y += max(i.height for i in g) + 18
    panel.save(scratch / f"{n:02}.png")
    return len(pics), len(row["recipes"]), frames


def returns():
    # Inspect every handoff at its actual scale, including changes of section.
    for j in range(0, len(rows), 6):
        pairs = [
            (n, k, path) for n, row in enumerate(rows[j : j + 6], j + 1) for k, path in row["returns"].items()
        ]
        if not pairs:
            continue
        sheet = Image.new("RGB", (710, len(pairs) * 365), "#f3e0b9")
        pen = ImageDraw.Draw(sheet)
        for i, (n, k, path) in enumerate(pairs):
            pen.text((12, i * 365 + 3), f"{path} to {n}-{k}   {rows[n - 1]['labels'][k]}", INK)
            for x, file in enumerate((path, rows[n - 1]["files"][k])):
                with Image.open(base / file) as im:
                    f = small(im)
                sheet.paste(f, (x * 355 + (355 - f.width) // 2, i * 365 + 15 + (350 - f.height) // 2), f)
        sheet.save(scratch / f"returns-{j + 1}.png")


def finale():
    import re

    paths = set(re.findall(r"\((assets/[^)]+)\)", (base / "2cv.md").read_text()))
    files = {f.relative_to(base).as_posix() for f in art.rglob("*") if f.suffix in (".png", ".webp")}
    assert files == paths, sorted(files ^ paths)
    size = (base / "2cv.md").stat().st_size + sum((base / path).stat().st_size for path in paths)
    print(f"Playable story {size / 1e6:.3f} MB")
    assert size < 100_000_000, size
    with Image.open(art / "wipers-by-hand.webp") as hand:
        assert hand.n_frames == 42 and hand.info["loop"] == 0
        motion_frames = []
        for frame in ImageSequence.Iterator(hand):
            motion_frames.append(small(frame))
        assert len({f.tobytes() for f in motion_frames}) == len(motion_frames)
    with Image.open(art / "turn.webp") as crank:
        assert crank.n_frames == 48 and crank.info["loop"] == 0
        for frame in ImageSequence.Iterator(crank):
            frame.load()
            assert frame.info["duration"] == 75
    assert (
        Image.open(art / "yard.webp").size == Image.open(art / "cover.webp").size == (780, 1688)
    )
    with Image.open(art / "icon.png") as im:
        assert im.width == im.height
    with Image.open(art / "items/38-road.webp") as im:
        seq, times = [], []
        for f in ImageSequence.Iterator(im):
            seq.append(small(f))
            times.append(f.info["duration"])
        motion(seq, times, "38-road")
        assert times == [130] * 48 and im.info["loop"] == 0
        assert len({f.tobytes() for f in seq}) == len(seq)
        bg = Image.open(art / "road.webp").convert("RGB")
        for j, f in enumerate(seq[::12]):
            bg.paste(f, ((bg.width - f.width) // 2, j * 205), f)
        bg.save(scratch / "38.png")
        print(len(paths), "art files including", len(seq), "road frames")


if __name__ == "__main__":
    full = len(sys.argv) == 1
    print(
        "views, recipes, moving frames",
        np.sum([draw(i) for i in list(map(int, sys.argv[1:])) or range(1, 38)], axis=0),
    )
    if full:
        returns()
        finale()
