"""Bake the remaining MGB construction benches as transparent workshop illustrations."""

import argparse
import json
import subprocess
from collections import Counter
from functools import lru_cache
from pathlib import Path

import numpy as np

from bench_scale import slug
from later.raster import Studio, basis, extent
from later.scene import GRAPHICS, OUT, chapter, objects, split_ref
from later.workshop import placement


@lru_cache(None)
def catalog():
    data = json.loads(subprocess.check_output(["node", str(GRAPHICS / "later/catalog.mjs")]))
    models = {
        Path(filename(n, n, key)).stem: key
        for n in range(6, 38)
        for key in chapter(n).ITEMS
    }
    # Only the completed engine carries over from the Blender benches.
    models["engine-and-radiator"] = "Engine"
    titles = {
        item: models[Path(url).stem]
        for item, url in data["icons"].items()
        if 6 <= data["declared"][item] <= 37 or url.endswith("/engine-and-radiator.webp")
    }
    data["titles"] = titles
    return data


def location(id):
    data = catalog()
    return data["declared"][id], data["titles"][id]


def appearance(n, origin, title):
    mod = chapter(n)
    name = title if origin == n else f"{origin:02}:{title}"
    scale = getattr(mod, "SCALE", {}).get(name, getattr(mod, "SCALE", {}).get(title, mod.PX))
    eye = getattr(mod, "VIEWS", {}).get(name, getattr(mod, "VIEWS", {}).get(title, mod.EYE))
    if origin != n:
        data = catalog()
        # Match the receiving bench when a completed assembly returns. An
        # incoming close-up can keep its larger presentation until installed.
        id = next(i for i in data["chapters"][n - 1]["returns"] if location(i) == (origin, title))
        fits = [data["titles"][c] for a, b, c in data["chapters"][n - 1]["recipes"] if id in (a, b)]
        if fits and name not in getattr(mod, "VIEWS", {}):
            eye = getattr(mod, "VIEWS", {}).get(fits[0], mod.EYE)
        if fits and name not in getattr(mod, "SCALE", {}):
            scale = getattr(mod, "SCALE", {}).get(fits[0], mod.PX)
    return scale, tuple(eye)


def filename(n, origin, title):
    prefix = f"ch{n:02}" if n == origin else f"ch{n:02}-from{origin:02}"
    return f"{prefix}-{slug(title)}.webp"


def routes(n, title):
    # Replaying a last-fit cue on every revolution looks like a pulse.
    if title in getattr(chapter(n), "REWARDS", {}) or title in getattr(chapter(n), "UNMARKED", ()):
        return []
    by_title = [
        (a, b) for a, b, c in catalog()["chapters"][n - 1]["recipes"] if location(c) == (n, title)
    ]
    return by_title if len(by_title) > 1 else []


def fitted_route(obs, n, title, a, b):
    """Colour the incoming physical pieces; shared, previously seated hardware keeps its finish."""
    before = Counter((src, piece) for src, piece, _, _ in objects(*location(b), marks=()))
    donor = {(src, piece) for src, piece, _, _ in objects(*location(a), marks=())}
    explicit = getattr(chapter(n), "ALTERNATIVES", {}).get(title, {}).get(location(b)[1])
    if explicit is not None:
        marked = objects(n, title, marks=explicit)
        return section_view(n, title, marked)
    result = []
    for src, piece, mat, finish in obs:
        key = (src, piece)
        new = before[key] <= 0 and key in donor
        before[key] -= 1
        result.append((src, piece, mat, 1.0 if new else finish))
    return result


def write_frames(dest, rendered, duration):
    if duration:
        edges = [round(i * duration * 1000 / len(rendered)) for i in range(len(rendered) + 1)]
        rendered[0].save(
            dest,
            save_all=True,
            append_images=rendered[1:],
            duration=np.diff(edges).tolist(),
            loop=0,
            quality=65,
            method=3,
        )
    else:
        rendered[0].save(dest, quality=90, alpha_quality=100, method=4)


def display(n, origin, title, key, t, alternate=False):
    # Use the relevant section of a long line, or the open view of a convertible.
    view = getattr(chapter(n), "DISPLAY", {}).get(key)
    if view:
        origin, title = split_ref(n, view)
    pieces = objects(
        origin,
        title,
        t,
        marks=() if alternate or origin != n else None,
        initial=getattr(chapter(n), "INITIAL", {}).get(key),
    )
    return section_view(n, title, pieces)


def section_view(n, title, pieces):
    # Section meshes are solid cutaways. All parts, including highlighted
    # fittings, share the same depth buffer and the same occluding surfaces.
    sections = getattr(chapter(n), "CUTAWAYS", {}).get(title, {})
    if sections:
        return [(src, sections.get((src, name), name), pose, mark) for src, name, pose, mark in pieces]
    return pieces


def render_chapter(studio, n, only):
    if n == 38:
        from later.finale import shot

        write_frames(OUT / "ch38-running-mgb.webp", [shot(studio, i / 108) for i in range(108)], 9)
        return
    data = catalog()["chapters"][n - 1]
    mod = chapter(n)
    tasks = []
    for id in data["items"] + data["returns"]:
        origin, title = location(id)
        key = title if n == origin else f"{origin:02}:{title}"
        # A carried compound keeps the base and its aligned overlay stack.
        if origin != n and id in catalog()["slots"]:
            continue
        scale, eye = appearance(n, origin, title)
        tasks.append((origin, title, key, scale, eye))
    # Even a single-item bake uses the whole bench to establish its scale.
    if only:
        only = set(only) | {location(item)[1] for item in data["items"] if catalog()["labels"][item] in only}
        selected = {scale for _, title, key, scale, _ in tasks if title in only or key in only}
        tasks = [task for task in tasks if task[3] in selected]
        if not tasks:
            raise ValueError(f"Unknown item for chapter {n}: {only}")
    scales = {}
    frames = {}
    for origin, title, key, scale, eye in tasks:
        view = basis(eye)
        duration = getattr(mod, "REWARDS", {}).get(title, 0) if origin == n else 0
        times = (
            [i / max(1, round(duration * 12)) for i in range(round(duration * 12))]
            if duration
            else [None]
        )
        bounds = []
        # Camera and scale are fixed across every pose, including endpoints of long levers.
        for t in times:
            obs = display(n, origin, title, key, t)
            bounds.append(extent(obs, view))
        lo = np.min([b[0] for b in bounds], axis=0)
        hi = np.max([b[1] for b in bounds], axis=0)
        group = scale
        scales[group] = min(scales.get(group, scale), 345 / max(1, hi[0] - lo[0]))
        frames[key] = (duration, times, view, lo, hi)
    for origin, title, key, scale, eye in tasks:
        if only and title not in only and key not in only:
            continue
        duration, times, view, lo, hi = frames[key]
        scale = scales[scale]
        size = tuple(max(176, int(np.ceil(d * 4 * scale)) + 16) for d in (hi - lo)[:2])
        dest = OUT / filename(n, origin, title)
        paths = routes(n, title) if origin == n else []
        for path_index, route in enumerate(paths or [None]):
            rendered = []
            for t in times:
                obs = display(n, origin, title, key, t, bool(route))
                if route:
                    obs = fitted_route(obs, n, title, *route)
                fine = origin == n and title in getattr(mod, "FINE_MARKS", ())
                frame = studio.draw(obs, view, lo, hi, scale, size, fine=fine)
                rendered.append(frame)
            variant = dest
            if path_index:
                variant = dest.with_name(
                    dest.stem + "-after-" + slug(location(route[1])[1]) + dest.suffix
                )
            write_frames(variant, rendered, duration)
        print(f"ch{n:02} {title} | {size} | {scale:.3g}px/mm | {len(rendered)} poses", flush=True)
        if origin == n:
            for i, parts in enumerate(getattr(mod, "OVERLAYS", {}).get(title, ()), 1):
                seconds = getattr(mod, "SLOT_LOOPS", {}).get(i, 0)
                poses = []
                for tick in range(max(1, 12 * seconds)):
                    overlay = []
                    for p in parts:
                        nn, tt = split_ref(n, p.name)
                        overlay.extend(
                            objects(
                                nn,
                                tt,
                                tick / (12 * seconds) if seconds else None,
                                marks=(),
                                initial=placement(p),
                            )
                        )
                    poses.append(studio.draw(overlay, view, lo, hi, scale, size))
                write_frames(OUT / f"ch{n:02}-slot-{i}.webp", poses, seconds)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("chapters", nargs="+", type=int)
    parser.add_argument("--item", action="append")
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    studio = Studio()
    for n in args.chapters:
        render_chapter(studio, n, args.item)
