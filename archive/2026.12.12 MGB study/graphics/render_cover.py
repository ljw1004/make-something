"""Photograph the finished roadster and a few earlier bench pieces for the catalogue."""

from PIL import Image, ImageDraw

from later import ch37
from later.raster import Studio, basis, extent
from later.scene import OUT, objects


def portrait(studio, parts, eye, width):
    view = basis(eye)
    lo, hi = extent(parts, view)
    scale = width / (hi[0] - lo[0]) / 4
    size = (width + 16, round((hi[1] - lo[1]) * 4 * scale) + 16)
    picture = studio.draw(parts, view, lo, hi, scale, size)
    return picture.crop(picture.getbbox())


def place(canvas, art, x, y, width):
    art = art.resize((width, round(width * art.height / art.width)), Image.Resampling.LANCZOS)
    canvas.alpha_composite(art, (x - art.width // 2, y - art.height // 2))


def workshop_paper():
    """Treatment C, two source pixels per reference phone pixel."""
    page = Image.new("RGB", (780, 1688), "#e9edee")
    lines = ImageDraw.Draw(page)
    step = 54
    for x in range(step // 2, page.width, step):
        lines.line((x, 0, x, page.height), fill="#e2e7e9", width=2)
    for y in range(step // 2, page.height, step):
        lines.line((0, y, page.width, y), fill="#e2e7e9", width=2)
    return page


def build():
    studio = Studio()
    car = objects(37, ch37.FINAL, 0.5, marks=())
    paper = workshop_paper()
    paper.save(OUT.parent / "paper.png", optimize=True)
    cover = paper.convert("RGBA")
    place(cover, portrait(studio, car, (6, 8, 5.8), 1560), 390, 492, 694)
    engine = objects(5, "Engine", marks=())
    place(cover, portrait(studio, engine, (5, -8, 5), 960), 495, 1197, 430)
    wheel = objects(19, "_Road wheel complete", marks=())
    place(cover, portrait(studio, wheel, (3, -6, 8), 650), 165, 1052, 200)
    for part, x, y, width in [("piston", 128, 1298, 108), ("piston-pivot-pin", 225, 1397, 96)]:
        art = Image.open(OUT / (part + ".webp")).convert("RGBA")
        place(cover, art.crop(art.getbbox()), x, y, width)
    cover.convert("RGB").save(OUT.parent / "cover.png", optimize=True)
    icon = Image.new("RGBA", (512, 512))
    place(icon, portrait(studio, car, (10, 4.7, 4), 1200), 256, 256, 496)
    icon.save(OUT.parent / "icon.png", optimize=True)


if __name__ == "__main__":
    build()
