"""Bake each family in its assembly coordinates. Also supports a single named item."""

import json
import os
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

from motion import exposure
from plate import CHAPTERS, HERE, PATHS, path as view_path, pieces, returns

BLENDER = os.getenv(
    "BLENDER",
    "/Applications/Blender.app/Contents/MacOS/Blender"
    if sys.platform == "darwin"
    else "blender",
)
scratch = HERE.parents[2] / "runs" / "enfield-3d"
scratch.mkdir(exist_ok=True, parents=True)
frames = {
    "crank": 72,
    "short": 32,
    "timed": 64,
    "carb": 32,
    "spark": 24,
    "chain": 112,
    "frontbrake": 32,
    "forks": 32,
    "running": 144,
}


def duration(k):
    return {"running": 55, "chain": 40}.get(k, 70)


def shadow(im):
    # Soft tabletop contact travels with each sprite.
    shade = Image.new("RGBA", im.size, (40, 15, 4, 0))
    mask = im.getchannel("A").filter(ImageFilter.GaussianBlur(6))
    shade.putalpha(mask.point(lambda a: round(0.56 * a)))
    return Image.alpha_composite(ImageChops.offset(shade, 5, 8), im)


def export(k, n, dest, seq):
    union = seq[0].getchannel("A")
    for im in seq[1:]:
        union = ImageChops.lighter(union, im.getchannel("A"))
    x, y, x1, y1 = union.getbbox()
    assert x * y and x1 < union.width and y1 < union.height, (
        k,
        n,
        union.size,
        union.getbbox(),
    )
    pad = 30
    dx = max(pad, (177 - x1 + x) // 2)
    dy = max(pad, (177 - y1 + y) // 2)
    whole_bike = n >= 18 and {"rearhub", "hub", "framebare", "casque"} <= pieces[k]
    # Crop the current piece, including all poses of an animation. Never
    # reserve pickup space for a part that has yet to be fitted. The complete
    # chassis already fills the camera and carries through to the running view.
    if not whole_bike:
        seq = [im.crop((x - dx, y - dy, x1 + dx, y1 + dy)) for im in seq]
    seq = [shadow(im) for im in seq]
    # Do not expose a partially encoded animation to the local player.
    pending = scratch / dest.name
    if len(seq) > 1:
        seq[0].save(
            pending,
            save_all=True,
            append_images=seq[1:],
            duration=duration(k),
            loop=0,
            quality=80,
            method=4,
        )
    else:
        seq[0].save(pending, quality=80, method=4)
    pending.replace(dest)


def opening(only):
    script = Path(__file__).with_name("forge.py").resolve()
    scratch = script.parents[3] / "runs" / "enfield-forge"

    subprocess.run(
        [
            BLENDER,
            "-b",
            "--factory-startup",
            "--python-exit-code",
            "1",
            "-P",
            script,
            "--",
            *only,
        ],
        check=True,
    )
    for k in only or CHAPTERS[0][1]:
        seq = []
        for i in range(frames.get(k, 1)):
            if k == "crank" and i >= 52:
                i = 72 - i
            with Image.open(scratch / f"{k}-{i:02}.png") as im:
                seq.append(im.convert("RGBA"))
        export(k, 1, PATHS[k], seq)


def bake(n, only=()):
    if n == 1:
        return opening(only)
    jobs = []
    for k in CHAPTERS[n - 1][1] + [x for x, j in returns.items() if j == n]:
        if only and k not in only:
            continue
        count = frames.get(k, 1) if k in CHAPTERS[n - 1][1] else 1
        jobs.append([k, sorted(pieces[k]), count])
    if n == 21 and (not only or "mountings" in only):
        jobs.append(["mountings", sorted(pieces["chainshield"]), 1])
    assert jobs

    subprocess.run(
        [
            BLENDER,
            "-b",
            "--factory-startup",
            "--python-exit-code",
            "1",
            "-P",
            HERE / "studio.py",
            "--",
            str(n),
            json.dumps(jobs),
        ],
        check=True,
    )
    finish(n, jobs)


def drive_window(frame, layer):
    # A small cutaway in the foreground lets the player follow the drive
    # on the other side. Its outline stays fixed while the chain goes on.
    mask = Image.new("L", frame.size, 255)
    draw = ImageDraw.Draw(mask)
    # Taper from the rear drum to the gearbox sprocket in the full bike view.
    draw.polygon([(382, 586), (646, 583), (646, 699), (382, 764)], fill=64)
    draw.ellipse((293, 586, 471, 764), fill=64)
    draw.ellipse((588, 583, 704, 699), fill=64)
    alpha = frame.getchannel("A")
    frame.putalpha(
        ImageChops.multiply(alpha, mask.filter(ImageFilter.GaussianBlur(18)))
    )
    return Image.alpha_composite(frame, layer)


def finish(n, jobs):
    for k, _, count in jobs:
        if k == "mountings":
            # This close view is a popup illustration, not a movable item.
            with Image.open(scratch / f"{n}-{k}-0.png") as im:
                im.save(PATHS["chainshield"].with_name("mountings.webp"), quality=80, method=4)
            continue
        seq = []
        for i in range(count):
            pose = min(i, count - i) if k in ("carb", "forks", "frontbrake") else i
            path = scratch / f"{n}-{k}-{pose}"
            mix = exposure(i / count) if k == "running" else 0
            if mix < 1:
                with Image.open(f"{path}.png") as im:
                    frame = im.convert("RGBA")
            if mix > 0:
                with Image.open(f"{path}-open.png") as im:
                    exposed = im.convert("RGBA")
                if mix == 1:
                    frame = exposed
                else:
                    frame = Image.blend(
                        frame.convert("RGBa"), exposed.convert("RGBa"), mix
                    ).convert("RGBA")
            if k in ("engined", "driven", "chainshield"):
                with Image.open(f"{path}-drive.png") as layer:
                    frame = drive_window(frame, layer.convert("RGBA"))
            seq.append(frame)
        dest = view_path(k, n)
        export(k, n, dest, seq)
        print("Baked", n, k, seq[0].size, flush=True)


if __name__ == "__main__":
    for job in sys.argv[1:] or map(str, range(1, len(CHAPTERS) + 1)):
        n, *names = job.split(":")
        bake(int(n), names)
