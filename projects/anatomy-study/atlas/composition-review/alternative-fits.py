"""Bake the extra production views from the atlas's registered tissue layers.

Run from the repository root with uv run --with numpy --with pillow python
projects/anatomy-study/atlas/composition-review/alternative-fits.py.
"""

import runpy
import shutil
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
ART = REPO / "contrib/anatomy/assets/composition-review"


def bake(family, compose, slug, neighbour):
    # Each original producer writes a map and an entire family of study views
    # beside itself. Keep the approved study catalogue and sources unchanged.
    with TemporaryDirectory(dir=REPO / "runs") as scratch:
        work = Path(scratch)
        source = HERE / family
        (work / "sources").symlink_to(source / "sources")
        for script in source.glob("*.py"):
            shutil.copy(script, work)
        sys.path.insert(0, scratch)
        try:
            layers = runpy.run_path(str(work / "produce.py"))
            # An existing production neighbour must reproduce at exactly
            # the same scale and position before we publish a new family view.
            sample = Path("assets") / (neighbour + ".png")
            with Image.open(work / sample) as trial, Image.open(ART / family / sample) as accepted:
                assert trial.size == accepted.size and trial.mode == accepted.mode == "RGBA", family
                assert trial.tobytes() == accepted.tobytes(), neighbour
            compose(layers)
        finally:
            sys.path.pop(0)
        relative = Path("assets") / (slug + ".png")
        shutil.copyfile(work / relative, ART / family / relative)


def cord(layers):
    # Expose the same upper cord end as the loose protected cord. Leave the
    # lateral nerve in the opened column, as on the finished model.
    part = layers["part"]
    column = part(layers["whole"], layers["columnmask"])
    root = part(layers["initial_tissue"], layers["upper_cord"])
    layers["output"]("id:cord-with-spinal-nerve", Image.alpha_composite(column, root),
                     "cord-with-spinal-nerve")


def drums(layers):
    # The original masks leave a sliver of surrounding tissue between
    # these cutouts. Seat the malleus against the membrane at its handle.
    assembly = layers["drum"].copy()
    assembly.alpha_composite(layers["bones"], (-9, 0))
    layers["output"]("Eardrums with middle-ear bones", assembly, "drums-and-bones")


def airway(layers):
    assembly = Image.alpha_composite(layers["bare"], layers["trapped"])
    layers["output"]("Sweeping airway lining", assembly, "sweeping-airway", .45)


def ribs(layers):
    # The existing muscular chest is the first overlay. Keep the bare
    # ribs on the same full canvas as that layer, diaphragm and organs.
    bones = layers["read"]("thorax-anterior-bones").resize(layers["t"].size)
    layers["emit"]("Rib cage", bones, .84, False, False)


if __name__ == "__main__":
    (REPO / "runs").mkdir(exist_ok=True)
    bake("nervous", cord, "cord-with-spinal-nerve", "protected-cord")
    bake("senses", drums, "drums-and-bones", "eardrum")
    bake("immune", airway, "sweeping-airway", "coated-airway")
    bake("circulation", ribs, "rib-cage", "breathing-apparatus")
