"""Lay the two chapter-five loops side by side at their reference phone size."""
import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def compare(focused_path, full_path, output):
    with Image.open(focused_path) as focused, Image.open(full_path) as full:
        if focused.size != full.size or focused.n_frames != full.n_frames:
            raise ValueError("The two cooling loops must share a camera and frame count")
        width, height = (round(side / 4) for side in focused.size)
        gap = 18
        panels, durations = [], []
        font = ImageFont.load_default(size=15)
        for i in range(focused.n_frames):
            panel = Image.new("RGB", (2 * width + 3 * gap, height + 54), "white")
            draw = ImageDraw.Draw(panel)
            for col, (src, title) in enumerate(((focused, "Fan and coolant"), (full, "Whole engine running"))):
                src.seek(i)
                icon = src.convert("RGBA").resize((width, height), Image.Resampling.LANCZOS)
                x = gap + col * (width + gap)
                panel.paste(icon, (x, 36), icon)
                draw.text((x + width / 2, 18), title, anchor="mm", fill="#243238", font=font)
            if focused.info["duration"] != full.info["duration"]:
                raise ValueError(f"Timing differs at frame {i}")
            durations.append(focused.info["duration"])
            panels.append(panel)
        panels[0].save(output, save_all=True, append_images=panels[1:],
                       duration=durations, loop=0, quality=83, method=4)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("focused", "full", "output"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    compare(args.focused, args.full, args.output)
