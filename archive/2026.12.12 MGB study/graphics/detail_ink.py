"""Colour the visible faces of a fitted part; optionally compare a yellow halo."""
import argparse
from PIL import Image, ImageChops, ImageFilter, ImageOps

parser = argparse.ArgumentParser()
parser.add_argument("base")
parser.add_argument("mask")
parser.add_argument("output")
parser.add_argument("--compare-glow")
args = parser.parse_args()

with Image.open(args.base) as source, Image.open(args.mask) as matte:
    rgba = source.convert("RGBA")
    visible = ImageChops.multiply(matte.getchannel("R"), matte.getchannel("A"))
    if not visible.getbbox():
        raise ValueError(f"No visible detail in {args.mask}")

    # Use the original luminance for shadows, ink lines and metallic highlights.
    value = rgba.convert("L")
    enamel = ImageOps.colorize(value, black="#152736", mid="#359ed1", white="#e9f8ff", midpoint=110)
    coloured = Image.composite(enamel, rgba.convert("RGB"), visible)
    coloured.putalpha(rgba.getchannel("A"))
    coloured.save(args.output)

    if args.compare_glow:
        expanded = visible.filter(ImageFilter.MaxFilter(13))
        soft = expanded.filter(ImageFilter.GaussianBlur(5))
        halo = ImageChops.subtract(ImageChops.lighter(expanded, soft), visible)
        gold = Image.new("RGBA", rgba.size, "#ffcc32")
        gold.putalpha(halo)
        Image.alpha_composite(rgba, gold).save(args.compare_glow)
