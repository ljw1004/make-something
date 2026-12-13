"""Produce disposable contact sheets at 390 px reference scale using manuscript paths."""

import sys

from PIL import Image, ImageDraw

from plate import CHAPTERS, HERE, NAMES, RETURN_NAMES, path, returns, routes

SCRATCH = HERE.parents[2] / "runs" / "enfield-3d"
SCRATCH.mkdir(parents=True, exist_ok=True)


def thumb(k, n, t=0):
    with Image.open(path(k, n)) as im:
        im.seek(round((im.n_frames - 1) * t))
        return im.convert("RGBA").resize(
            (round(im.width / 4), round(im.height / 4)), Image.Resampling.LANCZOS
        )


def sheet(numbers, rows=False):
    grid = []
    for n in numbers:
        _title, items, recipes = CHAPTERS[n - 1]
        start = list(
            dict.fromkeys(
                x
                for a, b, k in recipes
                for x in [a, b]
                if x not in routes or returns.get(x) == n
            )
        )
        if rows:
            grid.extend(
                [[(x, n, 0) for x in start[i : i + 3]] for i in range(0, len(start), 3)]
            )
            grid.extend([[(x, n, 0) for x in (b, a, k)] for a, b, k in recipes])
            for x in items:
                if path(x, n).name.endswith("-animated.webp"):
                    grid.append([(x, n, t) for t in [0.16, 0.45, 0.7]])
        else:
            row = []
            for x in [k for k in start if k not in items] + items:
                if sum(thumb(*v).width + 20 for v in row) + thumb(x, n).width > 1100:
                    grid.append(row)
                    row = []
                row.append((x, n, 0))
            grid.append(row)
    heights = [max(thumb(*v).height for v in row) + 39 for row in grid]
    img = Image.new("RGB", (1120, sum(heights)), "#e9e7e1")
    d = ImageDraw.Draw(img)
    y = 0
    for row, h in zip(grid, heights):
        x = 8
        for i, (k, n, t) in enumerate(row):
            a = thumb(k, n, t)
            if rows:
                x = i * 370 + 180 - a.width // 2
            img.paste(a, (x, y + (h - 20 - a.height) // 2), a)
            label = RETURN_NAMES.get((n, k), NAMES[k]) if rows else k
            d.text((x, y + h - 18), f"{n} {label}", fill="#233048")
            x += a.width + 20
        y += h
    return img


if __name__ == "__main__":
    for n in map(int, sys.argv[1:] or range(1, 24)):
        sheet([n], True).save(SCRATCH / f"sheet-{n}.png")
