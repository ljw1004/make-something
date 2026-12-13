"""Resolve nested workshop assemblies and their physical motion into Sculta instances."""

import hashlib
import subprocess
import tempfile
from functools import lru_cache
from importlib import import_module
from pathlib import Path

import numpy as np

from .workshop import m, placement, slide, stretch, turn

GRAPHICS = Path(__file__).resolve().parents[1]
CACHE = GRAPHICS.parents[2] / "runs" / "car-art" / "compiled"
OUT = GRAPHICS.parents[2] / "contrib" / "mechanic-mgb" / "assets" / "items"


@lru_cache(None)
def chapter(number):
    return import_module(f"later.ch{number:02}")


@lru_cache(None)
def compile_mesh(source):
    if isinstance(source, int):
        code = (GRAPHICS / "later/materials.sculta").read_text() + "\n" + chapter(source).SOURCE
        stem = f"ch{source:02}"
    else:
        code = (GRAPHICS / (source + ".sculta")).read_text()
        if source == "models/piston-cutaway":
            code = (GRAPHICS / "piston-joint.sculta").read_text() + "\n" + code
        stem = Path(source).name
    digest = hashlib.sha256(code.encode()).hexdigest()[:20]
    target = CACHE / f"{stem}-{digest}.glb"
    # The first five chapters already have a content-addressed compile cache.
    legacy = GRAPHICS.parents[2] / "runs/car-first-five/compiled" / target.name
    if legacy.is_file():
        return legacy
    if target.is_file():
        return target
    CACHE.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=CACHE) as folder:
        src = Path(folder) / "scene.sculta"
        src.write_text(code)
        glb = Path(folder) / "scene.glb"
        run = subprocess.run(
            [
                "npx",
                "--yes",
                "--package=sculta-3d@0.4.6",
                "sculta",
                "eval",
                "--strict",
                "--scene",
                "--out",
                str(glb),
                str(src),
            ],
            check=False,
            capture_output=True,
        )
        if run.returncode or not glb.is_file():
            raise ValueError(f"{stem}: {(run.stdout + run.stderr).decode()[-5000:]}")
        glb.replace(target)
    return target


@lru_cache(None)
def legacy():
    parts = {}
    for i in range(1, 6):
        parts.update(import_module(f"layouts.ch{i}").ITEMS)
    return parts


def early_engine(title, matrix, t, firing, installed_side=None):
    import math

    from layouts import ch1, ch2, ch3, ch5

    if installed_side is None:
        installed_side = matrix @ stretch((1, -1, 1)) @ np.linalg.inv(matrix)
    angle = -4 * math.pi * t if t is not None else 0
    parts = legacy()[title]
    if title == "Moving pistons and crank" and t is not None:
        from layout import ref

        parts = [
            *ch1.stationary_block(),
            ref("Crankshaft"),
            *(p for x in ch1.CYLINDERS for p in ch1.piston_and_rod(x, angle)),
        ]
    if title == "Tensioned timing chain" and t is not None:
        from layout import ref

        parts = [
            ref("Bare timing sprockets"),
            *ch3.chain(advance=ch3.CAM_TEETH * t),
            ref("Chain tensioner"),
        ]
    if title == "Engine and radiator" and t is not None:
        parts = [p for p in parts if p.source != "models/cooling-tracers"]
        parts = [*parts, ch5.hose("upper_coolant"), ch5.hose("lower_coolant")]
        for lane, y in enumerate(ch5.SECTION_ROWS):
            for i in range(8):
                progress = (t + i / 8 + lane / 24) % 1
                colour = ("hot", "warm", "tepid", "cool", "cold")[min(4, int(progress * 5))]
                parts.append(ch5.trace(colour, at=(478, y, 105 - 374 * progress)))
        if firing:
            crown = ch1.piston_and_rod(144, angle)[0].at[2] + 64
            phase = (306.87 + 720 * t) % 720
            tint = (
                (0.99, 0.56, 0.23)
                if phase < 180
                else (0.72, 0.57, 0.49)
                if phase < 360
                else (0.42, 0.8, 0.94)
            )
            yield (
                "models/cylinder-charge",
                "charge",
                matrix @ slide((144, 0, crown)) @ stretch((1, 1, (7 - crown) / 100)),
                tint,
            )
    # The head, chain and cooling benches expose the opposite face. Put
    # the ports on the left, plugs on the right and keep the short block
    # registered to the finale. Compensate reflected drive rotations above
    # the crank so the belt and both sprockets turn with it.
    for p in parts:
        if t is not None and p.source == "models/cooling-tracers" and title == "Fanless engine":
            continue
        name = p.name
        pose = matrix @ local_pose(p.at, p.rot)
        if t is not None:
            if p.name in ("Crankshaft", "Small crank sprocket", "crank_pulley"):
                spin = angle if p.name == "Crankshaft" else -angle
                pose = matrix @ turn("X", math.degrees(spin), (0, *ch3.CRANK)) @ local_pose(p.at, p.rot)
            elif p.name == "Camshaft with sprocket":
                pose = (
                    matrix @ turn("X", math.degrees(-angle / 2), (0, *ch3.CAM)) @ local_pose(p.at, p.rot)
                )
            elif p.name in {q.name for q in ch5.FAN} | {"impeller"}:
                pose = matrix @ turn("X", 960 * t, (0, 20, -48)) @ local_pose(p.at, p.rot)
            elif p.source == ch2.GEAR and name not in ("stand", "rocker_shaft"):
                station = min(ch2.VALVES, key=lambda x: abs(x - p.at[0]))
                order = (144, -48, -144, 48)
                cylinder = min(order, key=lambda x: abs(x - station))
                phase = 306.87 + 720 * t - 180 * order.index(cylinder)
                travel = (phase - (344 if station in ch2.INLET else 129)) % 720
                lift = (1 - math.cos(math.tau * travel / 252)) / 2 if travel < 252 else 0
                delta = lift - int(station == ch2.FRONT_EXHAUST)
                if name in ("rocker", "adjuster"):
                    shift = turn("X", -13 * delta, (0, -34, ch2.CLOSED_ROCKER_Z))
                elif "spring" in name:
                    height = (32 if name.startswith("inner") else 31.3) - int(
                        station == ch2.FRONT_EXHAUST
                    ) * ch2.OPEN_DROP
                    shift = stretch((1, 1, 1 - ch2.OPEN_DROP * delta / height), (0, 0, 69.7))
                elif name in ("pushrod", "tappet"):
                    shift = slide((0, 0, ch2.CAM_LIFT * delta))
                else:
                    shift = slide((0, 0, -ch2.OPEN_DROP * delta))
                pose = matrix @ shift @ local_pose(p.at, p.rot)
            if name in ("upper_hose_section", "lower_hose_section"):
                name = name.split("_")[0] + "_flow_window"
            elif firing and (name == "gasket" or (name == "fire_ring" and p.at[0] > 100)):
                name = "section_" + name
        if p.source:
            if p.source.startswith(("models/head", "models/timing", "models/cooling", ch5.PUMP_SOURCE)):
                pose = installed_side @ pose
            yield p.source, name, pose, False
        else:
            yield from early_engine(p.name, pose, t, firing, installed_side)


@lru_cache(65536)
def local_pose(at, rot):
    return placement(m("", at=at, rot=rot))


def split_ref(current, name):
    if ":" in name and name.split(":", 1)[0].isdigit():
        chapter_num, title = name.split(":", 1)
        return int(chapter_num), title
    return current, name


def objects(number, title, t=None, marks=None, initial=None):
    base = np.eye(4) if initial is None else initial
    default_marks = getattr(chapter(number), "HIGHLIGHTS", {}).get(title, ()) if number >= 6 else ()
    marks = set(default_marks if marks is None else marks) if t is None else set()

    motion = getattr(chapter(number), "motion", None) if number >= 6 else None

    pose_part = getattr(chapter(number), "pose_part", None) if number >= 6 else None

    def visit(n, item, parent, selected, stack):
        if (n, item) in stack:
            raise ValueError(f"Circular artwork reference {stack} -> {(n, item)}")
        if n == 9 and number >= 15 and item == chapter(9).POWERED:
            item = "_Installed starter"
        if n == 5:
            dynamo_fitted = number == 37 and title in (chapter(37).NO_TOOLS, chapter(37).FINAL)
            engine_t = t if number in (9, 10, 15, 34, 37) else None
            if number == 9 and t is not None:
                engine_t = chapter(9).crank_cycle(t)
            if number in (15, 34, 37) and t is not None:
                engine_t = 2 * t
            yield from (
                (src, name, mat, selected or colour)
                for src, name, mat, colour in early_engine(
                    "Engine and radiator", parent, engine_t, number in (34, 37)
                )
                if not (dynamo_fitted and name == "drive_belt")
            )
            return
        mod = chapter(n)
        for p in mod.ITEMS[item]:
            pose = local_pose(tuple(p.at), tuple(p.rot))
            fit_pose = getattr(mod, "fit_pose", None)
            if fit_pose:
                pose = fit_pose(p.name, pose)
            if pose_part:
                pose = pose_part(title, p.name, t, pose)
            if t is not None and motion:
                motion_mat = motion(title, p.name, t)
                if motion_mat is not None:
                    pose = motion_mat @ pose
            applied = parent @ pose
            mark = selected or (n == number and p.name in marks) or f"{n:02}:{p.name}" in marks
            if p.assembly:
                remote, child = split_ref(n, p.name)
                yield from visit(remote, child, applied, mark, stack + ((n, item),))
            else:
                yield n, p.name, applied, float(mark)

    return list(visit(number, title, base, False, ()))
