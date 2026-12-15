# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow==13.0.0"]
# ///
"""Size the selected woodcuts using the workshop export and drop conventions."""
from pathlib import Path
import argparse

from PIL import Image

HERE = Path(__file__).resolve().parent
OUT = HERE.parents[3] / "stories/settlement/assets/icons"
SIZES = {"milled-flour": (224, 224), "fuelled-kiln": (288, 224), "timed-wind-observation": (224, 224)}


def export(name, size):
    art = Image.open(HERE / f"{name}.png").convert("RGBA")
    bounds = art.getchannel("A").point(lambda a: 255 if a >= 16 else 0).getbbox()
    art = art.crop(bounds)
    art.thumbnail((size[0] - 12, size[1] - 12), Image.Resampling.LANCZOS)
    canvas = Image.new("RGBA", size)
    canvas.paste(art, ((size[0] - art.width) // 2, (size[1] - art.height) // 2))
    empty = canvas.getchannel("A").point(lambda a: 255 if a == 0 else 0)
    canvas.paste((0, 0, 0, 1), mask=empty)
    assert canvas.getchannel("A").getextrema() == (1, 255)
    canvas.save(OUT / f"{name}.png", optimize=True)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--item", choices=SIZES)
    args = cli.parse_args()
    for name, size in SIZES.items():
        if args.item is None or name == args.item:
            export(name, size)
