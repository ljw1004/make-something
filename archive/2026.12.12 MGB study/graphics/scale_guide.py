"""Rebuild the first-five-chapter scale study from the story and its baked artwork."""
import io
import json
from pathlib import Path
import subprocess
import sys

from PIL import Image
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen.canvas import Canvas

sys.dont_write_bytecode = True
from bench_scale import PX_PER_MM, INSPECTION_ZOOM, slug

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
STORY = ROOT / "contrib" / "mechanic-mgb"
INK, MUTED, LINE, ACCENT = "#202d33", "#53656a", "#dce4e4", "#843d36"
W, M = 1220, 32

# Use the same starting inventory and icon-selection rules as the text player.
INVENTORY = """
import {readFileSync} from 'node:fs';
import {parseStory} from './src/story/parser.ts';
import {checkpoint} from './src/debug/checkpoint.ts';
import {itemPresentation} from './src/engine/presentation.ts';
const file = 'contrib/mechanic-mgb/mgb.md';
const story = parseStory(readFileSync(file, 'utf8'), {id:file});
console.log(JSON.stringify(story.chapters.slice(0,5).map((chapter, index) => {
  const state = checkpoint(story, index);
  const ids = new Set(chapter.items.map(item => item.id));
  const art = (id, history) => {
    const {name, icon} = itemPresentation(story, index, id, history);
    return {name, path:icon.url, base:story.items[id].icon.url};
  };
  return {title:chapter.name, recipes:story.recipes.filter(recipe => ids.has(recipe.result.id))
    .map(recipe => {
      const a = recipe.a.ref.id, b = recipe.b.ref.id;
      const tokens = {...state.tokens, [a]:{slots:[]}, [b]:{slots:[]}};
      return [art(b, {tokens}), art(a, {tokens}), art(recipe.result.id, {tokens})];
    })};
})));
"""


def label(pdf, x, y, text, size=12, font="Helvetica", colour=INK):
    pdf.setFillColor(HexColor(colour))
    pdf.setFont(font, size)
    pdf.drawString(x, y, text)


def rule(pdf, x0, x1, y, colour=LINE):
    pdf.setStrokeColor(HexColor(colour))
    pdf.setLineWidth(.7)
    pdf.line(x0, y, x1, y)


def sprite(pdf, path, cx, cy):
    with Image.open(path) as image:
        w, h = image.size
        if w > 1448:
            raise ValueError(f"{path.name} exceeds the movable icon width cap")
        # The guide uses two samples per reference pixel; the runtime canvas retains four.
        image.thumbnail(((w + 1) // 2, (h + 1) // 2), Image.Resampling.LANCZOS)
        buf = io.BytesIO()
        image.save(buf, format="PNG")
        pdf.drawImage(ImageReader(buf), cx-w/8, cy-h/8, w/4, h/4, mask="auto")


def top(pdf, h, kicker, title, sub):
    label(pdf, M, h-32, kicker.upper(), 9, "Helvetica-Bold", ACCENT)
    label(pdf, M, h-69, title, 28, "Times-Bold")
    label(pdf, M, h-94, sub, 12, colour=MUTED)
    rule(pdf, M, W-M, h-110)


def bench(pdf, height):
    # Repeat the actual two-pixel-per-point paper behind the scale comparisons.
    paper = str(STORY / "assets/paper.png")
    with Image.open(paper) as page:
        width, depth = page.width // 2, page.height // 2
    for x in range(0, W, width):
        for y in range(0, int(height) + 1, depth):
            pdf.drawImage(paper, x, y, width, depth)


def sheet(pdf, n, title, rows, first):
    cell = (W-2*M)/3
    zoom_by_file = {slug(title): zoom for title, zoom in INSPECTION_ZOOM.get(n, {}).items()}
    heights = []
    for row in rows:
        heights.append(max(image_height(item) for item in row) + 35)
    h = 165 + sum(heights)
    pdf.setPageSize((W, h))
    bench(pdf, h)
    top(pdf, h, f"Build an MGB  /  Chapter {n}  /  Combinations {first}–{first+len(rows)-1}", title,
        f"390-pixel reference phone. At assembly scale, 100 mm projects to {PX_PER_MM[n]*100:.0f} pixels. Close-up labels give magnification relative to that scale.")
    for i, heading in enumerate(("Receiving part", "Part you add", "Result")):
        label(pdf, M+i*cell, h-134, heading, 15, "Helvetica-Bold", ACCENT)
    y = h-148
    for row, height in zip(rows, heights):
        for i, item in enumerate(row):
            x = M+i*cell
            sprite(pdf, STORY/item["path"], x+cell/2, y-(height-32)/2)
            zoom = zoom_by_file.get(Path(item["base"]).stem, 1)
            caption = item["name"] if zoom == 1 else f'{item["name"]}  ({zoom}× close-up)'
            label(pdf, x, y-height+12, caption, 12, "Helvetica-Bold")
            rule(pdf, x, x+cell-12, y-height+4)
        y -= height
    pdf.showPage()


def image_height(item):
    with Image.open(STORY/item["path"]) as image:
        return image.height/4


def main():
    raw = subprocess.check_output(["node", "--input-type=module", "-e", INVENTORY], cwd=ROOT)
    pdf = Canvas(str(HERE / "scale-study.pdf"), pageCompression=True, invariant=True)
    pdf.setTitle("Build an MGB | Receiving part, addition and finished assembly")
    for n, chapter in enumerate(json.loads(raw), 1):
        rows = chapter["recipes"]
        for offset in range(0, len(rows), 4):
            sheet(pdf, n, chapter["title"], rows[offset:offset+4], offset+1)
    pdf.save()


if __name__ == "__main__":
    main()
