"""Bake the manuscripts' named assembly states. Invoke through Blender as in README.md."""
import argparse
import hashlib
import importlib
import math
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

import bpy
from mathutils import Euler, Matrix

GRAPHICS = Path(__file__).resolve().parent
sys.path.insert(0, str(GRAPHICS))
sys.dont_write_bytecode = True

from bench_scale import ANIMATIONS, EYES, PX_PER_MM, RETURNS, icon_name, inspection_zoom, slug
from render_manual import camera_for, ink, join_seams, shade
import short_block_motion
import mechanism_motion

STORY = GRAPHICS.parents[2] / "contrib" / "mechanic-mgb"
OUT = STORY / "assets" / "items"
CACHE = GRAPHICS.parents[2] / "runs" / "car-first-five" / "compiled"


def source_glb(stem):
    source = (GRAPHICS / stem).with_suffix(".sculta")
    code = source.read_bytes()
    if stem == "models/piston-cutaway":
        code = (GRAPHICS / "piston-joint.sculta").read_bytes() + b"\n" + code
    key = hashlib.sha256(code).hexdigest()[:20]
    CACHE.mkdir(parents=True, exist_ok=True)
    target = CACHE / f"{source.stem}-{key}.glb"
    if not target.exists():
        with tempfile.TemporaryDirectory(dir=CACHE) as directory:
            tmp = Path(directory) / "part.glb"
            build_source = Path(directory) / "scene.sculta"
            build_source.write_bytes(code)
            subprocess.run(["npx", "--yes", "--package=sculta-3d@0.4.6", "sculta", "eval",
                            "--strict", "--scene", "--out", str(tmp), str(build_source)], check=True)
            os.replace(tmp, target)
    return target


def machined_surfaces(obj):
    """Pick out the cylinder walls, bearing seats and register faces on the section."""
    from layouts.ch1 import CYLINDERS

    iron = bpy.data.materials.new("Honed iron")
    iron.use_nodes = True
    surface = iron.node_tree.nodes.get("Principled BSDF")
    surface.inputs["Base Color"].default_value = (0.115, 0.136, 0.148, 1)
    surface.inputs["Metallic"].default_value = 0.46
    surface.inputs["Roughness"].default_value = 0.58
    mesh = obj.data
    index = len(mesh.materials)
    mesh.materials.append(iron)
    for face in mesh.polygons:
        x, y, z = (obj.matrix_world @ face.center) * 1000
        radius = math.hypot(min(abs(x - cx) for cx in CYLINDERS), y)
        # Dimensions follow models/bottom-end-block.sculta, in millimetres.
        bore = -165 < z < -3 and abs(radius - 40.65) < .65
        saddle = abs(math.hypot(y, z + 251) - 29.15) < .24
        register = (abs(x - (217 + 22 / 2)) < .01 and math.hypot(y - 57, z + 159) < 31.1) or (
            abs(x - (219 + 21 / 2)) < .01 and math.hypot(y - 20, z + 48) < 40.1
        )
        if bore or saddle or register:
            face.material_index = index


class Workshop:
    def __init__(self, items, *, cutaway=False):
        self.cutaway = cutaway
        self.items = items
        self.sections = {}
        self.chapter = None
        self.templates = {}
        self.library = set()
        self.faces = []
        self.materials = set()
        bpy.ops.wm.read_factory_settings(use_empty=True)
        self.scene = bpy.context.scene
        self.scene.render.engine = "CYCLES"
        self.scene.cycles.device = "CPU"
        self.scene.cycles.samples = 8
        self.scene.render.film_transparent = True
        self.scene.view_settings.view_transform = "Standard"
        self.scene.render.resolution_percentage = 100
        self.scene.render.image_settings.file_format = "PNG"
        self.scene.render.image_settings.color_mode = "RGBA"
        ink(self.scene, 640, cutaway=cutaway)

    def load(self, stem):
        if stem in self.library:
            return
        before = set(bpy.data.objects)
        bpy.ops.import_scene.gltf(filepath=str(source_glb(stem)))
        objects = set(bpy.data.objects) - before
        for obj in sorted(objects, key=lambda o: o.name):
            name = obj.name
            if obj.type == "MESH":
                if (stem, name) in self.templates:
                    raise ValueError(f"Duplicate mesh in {stem}: {name}")
                obj.data.use_fake_user = True
                join_seams(obj.data)
                if self.cutaway and name == "section_body":
                    machined_surfaces(obj)
                for mat in obj.data.materials:
                    if mat and mat not in self.materials:
                        mat.use_nodes = True
                        shade(mat, min(0.4, max(0.04, max(obj.dimensions))), cutaway=self.cutaway)
                        self.materials.add(mat)
                self.templates[stem, name] = obj.data, obj.matrix_world.copy()
        for obj in objects:
            bpy.data.objects.remove(obj, do_unlink=True)
        self.library.add(stem)

    def place(self, title, transform, parents=()):
        if title in parents:
            raise ValueError(f"Cyclic artwork reference: {parents} -> {title}")
        for p in self.items[title]:
            if any(p.rot) or any(p.at):
                translation = Matrix.Translation([v / 1000 for v in p.at])
                rotation = Euler([math.radians(v) for v in p.rot], "XYZ").to_matrix().to_4x4()
                pose = transform @ translation @ rotation
            else:
                pose = transform
            if p.source is None:
                self.place(p.name, pose, (*parents, title))
                continue
            self.load(p.source)
            piece = self.sections.get((p.source, p.name), p.name)
            data, world = self.templates[p.source, piece]
            # Prefix instances so a later GLB import keeps its authored mesh names.
            obj = bpy.data.objects.new("placed_" + p.name, data)
            self.scene.collection.objects.link(obj)
            obj["source"] = p.source
            obj["piece"] = p.name
            obj["owner"] = title
            # The oil bench looks in from the filter side. The cooling
            # bench exposes the other side, as on the timing bench. Keep
            # the open block section facing the reader in both projections.
            if ((self.chapter == 4 and p.source.startswith(("models/head", "models/timing")))
                    or (self.chapter == 5 and p.source.startswith("models/oil-"))):
                pose = Matrix.Diagonal((1, -1, 1, 1)) @ pose
            obj.matrix_world = pose @ world
            self.faces.append(obj)

    def detail_mask(self, detail, path):
        material = bpy.data.materials.new("Detail visibility")
        material.use_nodes = True
        tree = material.node_tree
        colour = tree.nodes.new("ShaderNodeObjectInfo")
        emission = tree.nodes.new("ShaderNodeEmission")
        tree.links.new(colour.outputs["Color"], emission.inputs["Color"])
        tree.links.new(emission.outputs[0], tree.nodes.get("Material Output").inputs["Surface"])
        sources = (detail.source,) if isinstance(detail.source, str) else detail.source
        for obj in self.faces:
            selected = float(obj["source"] in sources and
                             (not detail.pieces or obj["piece"] in detail.pieces) and
                             (detail.owner is None or obj["owner"] == detail.owner))
            obj.color = (selected, selected, selected, 1)
        layer = self.scene.view_layers[0]
        layer.material_override = material
        self.scene.render.use_freestyle = False
        samples = self.scene.cycles.samples
        self.scene.cycles.samples = 1
        self.scene.render.filepath = str(path)
        bpy.ops.render.render(write_still=True)
        layer.material_override = None
        self.scene.render.use_freestyle = True
        self.scene.cycles.samples = samples
        bpy.data.materials.remove(material)

    def render(self, title, eye, chapter, path, detail=None, comparison=None):
        # Finish the default and alternate fitting marks before compressing each still once.
        with tempfile.TemporaryDirectory(dir=CACHE) as directory:
            base = Path(directory) / path.with_suffix(".png").name
            self.render_png(title, eye, chapter, base, detail, comparison)
            for png in base.parent.glob("*.png"):
                dest = path.parent / png.with_suffix(".webp").name
                subprocess.run(["cwebp", "-quiet", "-q", "90", "-alpha_q", "100",
                                "-m", "4", str(png), "-o", str(dest)], check=True)

    def render_png(self, title, eye, chapter, path, detail, comparison):
        scale = PX_PER_MM[chapter] * inspection_zoom(chapter, title)
        camera_for(self.scene, self.faces, eye, False, pixels_per_metre=4000 * scale)
        if self.scene.render.resolution_x > 1448:
            raise ValueError(f"{title} exceeds the game’s intrinsic width cap at chapter {chapter} scale")
        self.scene.render.filepath = str(path)
        bpy.ops.render.render(write_still=True)
        # Write alternatives from the clean render before writing a marked default.
        treatments = detail if isinstance(detail, tuple) else (detail,) if detail else ()
        for detail in sorted(treatments, key=lambda treatment: treatment.output is None):
            detail_path = path.parent / detail.output if detail.output else path
            with tempfile.TemporaryDirectory(dir=CACHE) as directory:
                mask = Path(directory) / "mask.png"
                self.detail_mask(detail, mask)
                command = ["uv", "run", "--with", "pillow", "python", str(GRAPHICS / "detail_ink.py"),
                           str(path), str(mask), str(detail_path)]
                if comparison:
                    command.extend(["--compare-glow", str(comparison / detail_path.name)])
                subprocess.run(command, check=True)
        camera = self.scene.camera
        data = camera.data
        bpy.data.objects.remove(camera, do_unlink=True)
        bpy.data.cameras.remove(data)
        print(f"WROTE {title} | chapter {chapter} | {path.name}", flush=True)

    def clear(self):
        for obj in self.faces:
            bpy.data.objects.remove(obj, do_unlink=True)
        self.faces.clear()


def chapter_items():
    manuscript = (STORY / "mgb.md").read_text()
    parts = re.split(r"(?m)^## ", manuscript)[1:6]
    chapters = []
    for part in parts:
        entries = part.split("**Items**")[1].split("**Combinations**")[0]
        pictures = {}
        for entry in re.split(r"(?m)^- ", entries)[1:]:
            title = re.sub(r"^`[^`]+` ", "", entry.splitlines()[0]).split(" (exclusive with ")[0]
            icon = re.search(r"(?m)^  - icon: !\[[^\]]*\]\(assets/items/([^)]+)\)", entry)
            if icon is None:
                raise ValueError(f"{title} needs a default item icon")
            pictures[icon[1]] = title
        chapters.append(pictures)
    return chapters


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--chapters", nargs="+", type=int, choices=range(1, 6), default=list(range(1, 6)))
    parser.add_argument("--item", action="append", help="Render selected titles within those chapters")
    parser.add_argument("--compare-glow", type=Path, help="Write a yellow-glow alternative for each marked image")
    parser.add_argument("--cooling-only-motion", type=Path,
                        help="Bake the fan-and-coolant comparison to this WebP")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    if args.compare_glow:
        args.compare_glow.mkdir(parents=True, exist_ok=True)
    pictures = chapter_items()
    order = {}
    display_names = {}
    items, views, variants, details, sections = {}, {}, {}, {}, {}
    for n in range(1, max(args.chapters) + 1):
        layout = importlib.import_module(f"layouts.ch{n}")
        # The manuscript can rename a workpiece at any chapter. Its base icon
        # remains the stable link to the model and to its physical scale.
        models = {icon_name(title, n): title for title in layout.ITEMS}
        if models.keys() != pictures[n - 1].keys():
            raise ValueError(f"Chapter {n} unmatched icons: {models.keys() ^ pictures[n - 1].keys()}")
        order[n] = [models[filename] for filename in pictures[n - 1]]
        for filename, label in pictures[n - 1].items():
            display_names.setdefault(label, set()).add(models[filename])
        items.update(layout.ITEMS)
        views[n] = layout.VIEWS
        sections[n] = getattr(layout, "SECTIONS", {})
        variants[n] = getattr(layout, "VARIANTS", {})
        details[n] = getattr(layout, "DETAILS", {})
        for variant, placements in variants[n].values():
            items[variant] = placements
    selected = set(args.item or ())
    for label in args.item or ():
        selected.update(display_names.get(label, ()))
    if selected - items.keys() - display_names.keys():
        parser.error("unrecognised --item title")
    OUT.mkdir(parents=True, exist_ok=True)
    shop = None
    for ch in args.chapters:
        if shop is None or shop.cutaway != (ch == 1):
            shop = Workshop(items, cutaway=ch == 1)
        shop.chapter = ch
        layout = importlib.import_module(f"layouts.ch{ch}")
        for title in (*RETURNS.get(ch, ()), *order[ch]):
            if selected and title not in selected:
                continue
            shop.sections = getattr(layout, "BENCH_SECTIONS", {}).get(title, sections[ch])
            pose = getattr(layout, "BENCH_POSES", {}).get(title)
            if pose:
                shop.items["_bench"] = pose
            shop.place("_bench" if pose else title, Matrix.Identity(4))
            bpy.context.view_layer.update()
            eye = views[ch].get(title, EYES[ch])
            path = OUT / icon_name(title, ch)
            if ch == 1 and (ch, title) in ANIMATIONS:
                short_block_motion.render(shop, path, CACHE)
            elif (ch, title) in ANIMATIONS:
                if title == "Engine and radiator" and args.cooling_only_motion:
                    mechanism_motion.render(shop, ch, title, eye, args.cooling_only_motion, None, CACHE, cooling_only=True)
                    shop.clear()
                    continue
                mechanism_motion.render(shop, ch, title, eye, path, details[ch].get(title), CACHE)
            else:
                shop.render(title, eye, ch, path, details[ch].get(title), args.compare_glow)
            shop.clear()
            if title in variants[ch]:
                variant, _ = variants[ch][title]
                shop.place(variant, Matrix.Identity(4))
                bpy.context.view_layer.update()
                shop.render(variant, eye, ch, OUT / icon_name(variant, ch))
                shop.clear()


if __name__ == "__main__":
    main()
