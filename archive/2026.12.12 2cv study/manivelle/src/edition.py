"""The workshop surface, the cover plate, phone-size comparisons and the final turn."""

import re
import sys
from io import BytesIO
from math import tau as TAU
from pathlib import Path

import numpy as np
from draw import ART, WORK, assembly, bounds, parts, render, stage, view
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from resvg_py import svg_to_bytes
from scipy.ndimage import zoom


def paper():
    # A scrubbed beech worktop. Keep the quiet face of the wood under the parts.
    rng = np.random.default_rng(1952)
    h, w = 1688, 780
    y, x = np.indices((h, w))

    def rough(a, b):
        return zoom(rng.normal(size=(a, b)), (h / a, w / b), order=1)

    dist = np.hypot(0.42 * (x - 420), y - 880)
    warp = (
        y
        + rough(10, 4) * 4
        + rough(31, 5) * 1.1
        + np.sin(x * 0.005 + y * 0.02) * 2
        - 5 * np.exp(-dist * 0.015)
    )
    lines = rough(1450, 18) + rough(800, 6)
    wood = rough(40, 3) * 2.8 + rough(75, 8) * 1.9 + rough(12, 6) * 2
    wood += np.sin(warp * 0.31) * 1.8 + np.sin(0.53 * warp + rough(49, 6)) * 1.3
    wood += rough(h, w) * 3.1 + lines * 1.1
    for j in (213, 625, 1095, 1495):
        z = y - j + rough(3, 8) * 0.66
        wood += np.where(z > 0, 1.6, -1.6) - 22 * np.exp(-abs(z) * 0.61) + 11 * np.exp(-abs(z - 3))
    for cx, cy in [(34, 455), (725, 1248), (635, 1545)]:
        r = np.hypot((x - cx) * 0.34, (y - cy))
        wood -= np.exp(-r * 0.043) * (6 * np.cos(r * 0.58) + 10)
    wood -= ((x - 390) / 390) ** 2 * 9 + ((y - 790) / 900) ** 2 * 7
    colour = wood[:, :, None] * np.array([0.69, 1, 1.25]) + [244, 223, 184]
    im = Image.fromarray(np.uint8(colour.clip(0, 255)))
    pen = ImageDraw.Draw(im, "RGBA")
    for i in range(280):
        a, b = rng.integers([0, 0], [780, 1688])
        l = rng.uniform(8, 123)
        shade = (154, 92, 43, 18) if i % 2 else (255, 248, 219, 54)
        pen.polygon([(a, b), (a + l * 0.6, b + rng.uniform(-1, 2)), (a + l, b + 1)], fill=shade)
    linen = Image.open(
        BytesIO(svg_to_bytes(svg_string=Path(__file__).with_name("linen.svg").read_text()))
    ).convert("RGBA")
    stamp(im, linen, (390, 844), 11, 96)
    return im.convert("RGB")


def stamp(sheet, pic, centre, drift=5, strength=70):
    pos = np.rint(np.array(centre) - np.array(pic.size) / 2).astype(int)
    mask = Image.new("L", sheet.size)
    mask.paste(pic.getchannel("A"), tuple(pos + [drift // 2, drift]))
    sheet.paste(
        (69, 38, 30),
        mask=mask.filter(ImageFilter.GaussianBlur(drift * 0.8)).point(lambda x: x * strength / 255),
    )
    sheet.paste(pic, tuple(pos), pic)


def face(name, sz):
    return ImageFont.truetype("/System/Library/Fonts/Supplemental/" + name, sz)


def cover(bench):
    im = bench.copy()
    pen = ImageDraw.Draw(im)
    navy = "#263d42"
    brick = "#ac442e"
    pen.text(
        (390, 258), "C I T R O Ë N    •    1 9 5 2", font=face("GillSans.ttc", 28), fill=brick, anchor="mm"
    )
    pen.text(
        (390, 345), "La Manivelle", font=face("Baskerville.ttc", 113), fill=navy, anchor="mm", stroke_width=1
    )
    pen.line([(157, 418), (623, 418)], fill=brick, width=2)
    pen.text((390, 469), "The starting handle", font=face("Baskerville.ttc", 46), fill=navy, anchor="mm")
    stamp(im, render(parts["fixed"][0], 1.91), (394, 1132), 13, 90)
    pen.text(
        (390, 1491), "2  C V     /     T Y P E   A", font=face("GillSans.ttc", 27), fill=navy, anchor="mm"
    )
    im.save(ART / "cover.jpg", quality=94, subsampling=0)
    badge = Image.new("RGB", (432, 432), "#f4dfb8")
    stamp(badge, render(parts["fan"][0], 1.92), (216, 216))
    badge.save(ART / "badge.png")


def preview(bench):
    manuscript = (ART.parent / "manivelle.md").read_text()
    im = bench.copy()
    pattern = r"art/(\w+)\.png\) \(center (\d+)px, (\d+)px\)"
    for key, x, y in re.findall(pattern, manuscript):
        obj = Image.open(ART / (key + ".png"))
        stamp(
            im, obj.resize(tuple(round(v / 2) for v in obj.size), Image.Resampling.LANCZOS), (int(x), int(y))
        )
    im.resize((390, 844), Image.Resampling.LANCZOS).save(WORK / "bench.png")


def review(bench):
    from PIL import ImageSequence

    loop = Image.open(ART / "turn.webp")
    poses = [im.convert("RGBA") for im in ImageSequence.Iterator(loop)]
    assert len(poses) == 48 and loop.info["loop"] == 0 and len({im.tobytes() for im in poses}) == 48
    for im in poses:
        l, t, r, b = im.getbbox()
        assert l > 0 and t > 0 and r < im.width and b < im.height
    specimens = [
        ["hub", "blades", "fan"],
        ["spider", "gauze", "guard"],
        ["fan", "shroud", "mounted"],
        ["dog", "mounted", "fixed"],
        ["guard", "fixed", "protected"],
        ["handle", "protected", 0],
        [12, 24, 36],
    ]
    sheet = Image.new("RGB", (840, 7 * 196))
    for x in (0, 390, 780):
        for y in (0, 844):
            sheet.paste(bench.resize((390, 844)), (x, y))
    for j, row in enumerate(specimens):
        for i, name in enumerate(row):
            im = poses[name] if isinstance(name, int) else Image.open(ART / (name + ".png"))
            assert min(im.size) >= 176
            icon = im.resize(tuple(round(k / 4) for k in im.size), Image.Resampling.LANCZOS)
            sheet.paste(icon, (i * 280 + 140 - icon.width // 2, j * 196 + 98 - icon.height // 2), icon)
    sheet.save(WORK / "review.jpg", quality=94)


def plate():
    # The same solids seen along a common centreline on the presentation plate.
    offsets = dict(handle=718, spider=538, gauze=538, dog=296, hub=296, blades=296)
    scale = 2.05
    lo, hi = bounds(list(stage(assembly, separate=offsets)))
    diagram = render(assembly, scale, separate=offsets)
    w, h = diagram.width + 136, diagram.height + 132
    rng = np.random.default_rng(1952)
    paper = np.clip([250, 242, 220] + rng.normal(0, 3.5, (h, w, 1)), 0, 255).astype("uint8")
    page = Image.fromarray(paper)
    pen = ImageDraw.Draw(page)
    origin = np.array([w / 2, h / 2]) + scale * (hi + lo) / 2 * [-1, 1]
    along = view[:2, 2] * [1, -1] * scale
    for z in range(12, 725, 17):
        pen.line([tuple(origin + along * z), tuple(origin + along * (z + 10))], fill="#a58565", width=2)
    pen.text((84, 66), "2  C V    •    T Y P E   A", font=face("GillSans.ttc", 26), fill="#ad442f")
    pen.text((78, 104), "La Manivelle", font=face("Baskerville.ttc", 89), fill="#243c40")
    pen.text(
        (w - 80, h - 91),
        "Ventilateur et manivelle de mise en marche",
        font=face("Baskerville.ttc", 31),
        fill="#243c40",
        anchor="rs",
    )
    stamp(page, diagram, (w / 2, h / 2), 7, 45)
    page.save(ART.parent / "plate.jpg", quality=95, subsampling=0)


def turn():
    # Complete revolution. The dog, fan and starting handle share a rigid axis.
    angles = TAU * np.arange(48) / 48
    limits = np.asarray([bounds(list(stage(assembly, a))) for a in angles])
    box = (limits[:, 0].min(0), limits[:, 1].max(0))
    frames = [render(assembly, 2.25, t=a, box=box) for a in angles]
    print(frames[0].size)
    frames[0].save(
        ART / "turn.webp", save_all=True, append_images=frames[1:], duration=75, loop=0, quality=92, method=4
    )
    frames[0].save(WORK / "pose.png")


if __name__ == "__main__":
    plate()
    bench = paper()
    bench.save(ART / "bench.jpg", quality=94, subsampling=0)
    preview(bench)
    cover(bench)
    if "turn" in sys.argv:
        turn()
    if "review" in sys.argv:
        review(bench)
