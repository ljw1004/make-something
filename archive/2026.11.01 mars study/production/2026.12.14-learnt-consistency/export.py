# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow==13.0.0", "numpy==2.5.5"]
# ///
"""Register selected paintings with the existing Mars plates. Run from the repo."""
import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
LIVE = HERE.parent / "live-feedback"
ASSETS = HERE.parents[3] / "stories/mars/assets"
SCENES = ASSETS / "live-feedback"
LANCZOS = Image.Resampling.LANCZOS


def read(path):
    return Image.open(path).convert("RGBA")


def trim(im, threshold=32):
    bounds = im.getchannel("A").point(lambda x: 255 if x > threshold else 0).getbbox()
    return im.crop(bounds)


def centered(im, size):
    plate = Image.new("RGBA", size)
    plate.alpha_composite(im, ((size[0] - im.width) // 2, (size[1] - im.height) // 2))
    return plate


def loose(name, size):
    im = trim(read(HERE / f"{name}.png"))
    im.thumbnail((size[0] - 24, size[1] - 24), LANCZOS)
    centered(im, size).save(ASSETS / "items" / f"{name}.png")


def rack():
    path = SCENES / "compact-sample-rack"
    # Register the full profile including both new foil bands to the old core.
    core = trim(read(HERE / "remote-ice-core.png")).resize((368, 71), LANCZOS)
    centered(core, (384, 128)).save(path / "remote-ice-core.png")
    scene = read(path / "the-things-we-take.webp")
    slot = Image.new("RGBA", scene.size)
    slot.alpha_composite(core.resize((168, 33), LANCZOS), (384, 315))
    # Repeat the compact rack's teal strap selection in front of the core.
    mask = Image.new("L", scene.size)
    ImageDraw.Draw(mask).rectangle((461, 319, 477, 359), fill=255)
    pixels = np.asarray(scene).astype("int16")
    teal = Image.fromarray(((pixels[:, :, 1] - pixels[:, :, 0] > 2) * 255).astype("uint8"))
    scene.putalpha(ImageChops.darker(mask, teal).filter(ImageFilter.GaussianBlur(.25)))
    slot.alpha_composite(scene)
    layer = slot.crop((173, 301, 569, 435)).resize((792, 268), LANCZOS)
    assert not layer.crop((0, 0, 396, 268)).getbbox()
    layer.save(path / "stowed-remote-core.png")


def fitting(source, points):
    # Traces are measured on the half-size proof, applied at source resolution.
    mask = Image.new("L", source.size)
    ImageDraw.Draw(mask).polygon([(x * 2, y * 2) for x, y in points], fill=255)
    part = source.copy()
    part.putalpha(ImageChops.darker(source.getchannel("A"), mask.filter(ImageFilter.GaussianBlur(.8))))
    return trim(part)


def cell():
    path = SCENES / "fuel"
    original = read(LIVE / "fuel/cell-sprites.png")
    body = trim(original.crop((0, 0, round(original.width * .65), original.height)))
    body.thumbnail((424, 320), LANCZOS)
    vessel = centered(body, (600, 480))
    outlet = read(path / "cell-oxygen-outlet.png")
    assert vessel.crop((356, 124, 520, 348)).tobytes() == outlet.tobytes()
    donor = read(HERE / "water-cell-fittings.png")
    plug = fitting(donor, [(253, 78), (291, 74), (299, 109), (297, 159),
                            (308, 171), (306, 180), (295, 186), (269, 189),
                            (248, 184), (244, 177), (245, 171), (250, 161), (248, 111)])
    lead = fitting(donor, [(9, 61), (181, 21), (254, 22), (280, 47),
                           (285, 76), (258, 81), (225, 62), (87, 100), (9, 96)])
    # The station lead disappears behind the vessel. Its plug sits on the left contact.
    base = Image.new("RGBA", vessel.size)
    base.alpha_composite(lead.resize((205, 42), LANCZOS), (12, 12))
    base = base.rotate(55, center=(210, 50), resample=Image.Resampling.BICUBIC)
    base.alpha_composite(vessel)
    base.alpha_composite(plug.resize((49, 87), LANCZOS), (185, 51))
    right = fitting(donor, [(560, 189), (580, 185), (615, 184), (615, 241),
                             (570, 239), (560, 233), (557, 210)])
    left = fitting(donor, [(153, 189), (191, 186), (203, 189), (209, 206),
                            (208, 224), (202, 236), (172, 240), (150, 232)])
    one = base.copy()
    one.alpha_composite(right.resize((44, 42), LANCZOS), (446, 139))
    one.save(path / "cell-hydrogen.png")
    empty = one.copy()
    empty.alpha_composite(left.resize((44, 42), LANCZOS), (109, 140))
    empty.save(path / "cell-empty.png")
    # Compare the second fill to an uncovered right spout under the same outlet.
    for state in (base, one):
        state.alpha_composite(outlet, (356, 124))
    delta = ImageChops.difference(base, one)
    assert max(hi for _, hi in delta.getextrema()) <= 4


def garden():
    path = SCENES / "garden"
    cloth = read(path / "storm-covered-crops.png")
    red = cloth.getchannel("R")
    contrast = ImageChops.subtract(red.filter(ImageFilter.MaxFilter(11)), red)
    mesh = contrast.point(lambda x: min(255, max(0, (x - 30) * 6)))
    # Keep the tops of the three nets and their cords. Below these outlines
    # the same colours occur in the hems, exposed leaves and ceramic edges.
    tops = [
        [(10, 412), (39, 334), (90, 291), (144, 294), (222, 344), (244, 427),
         (215, 413), (140, 427), (71, 450), (26, 422)],
        [(292, 416), (377, 385), (477, 388), (537, 416), (536, 445),
         (473, 437), (406, 442), (316, 444)],
        [(558, 490), (587, 458), (653, 446), (719, 480), (746, 531),
         (674, 543), (615, 518)],
    ]
    region = Image.new("L", cloth.size)
    draw = ImageDraw.Draw(region)

    def mapped(points):
        return [(x * 2, (y - 132) * 2) for x, y in points]

    for polygon in tops:
        draw.polygon(mapped(polygon), fill=255)
    # Restore the contrast of the mesh seen through the translucent cloth.
    # Apply the stronger contrast only over the beds, leaving the ties alone.
    top = region.copy()
    geometry = json.loads((LIVE / "garden/geometry.json").read_text())
    for bed in geometry["stormMasks"].values():
        for cord in bed["mask"]["cords"]:
            draw.line(mapped(cord), fill=255, width=28)
    mesh = ImageChops.darker(mesh, region.filter(ImageFilter.GaussianBlur(2)))
    alpha = ImageChops.darker(cloth.getchannel("A"), mesh)
    dark = cloth.convert("RGB").point(lambda x: round(x * .42)).convert("RGBA")
    cloth = Image.composite(dark, cloth, top)
    cloth.putalpha(alpha)
    cloth = Image.composite(cloth, Image.new("RGBA", cloth.size),
                            cloth.getchannel("A").point(lambda x: 255 if x else 0))
    cloth.save(path / "storm-cover-target.png", optimize=True)


STEPS = {
    "regolith": lambda: loose("iron-bearing-regolith", (376, 252)),
    "petals": lambda: loose("reflector-petals", (548, 480)),
    "rack": rack,
    "cell": cell,
    "garden": garden,
}
if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--item", choices=STEPS)
    args = cli.parse_args()
    for item, step in STEPS.items():
        if args.item is None or args.item == item:
            step()
