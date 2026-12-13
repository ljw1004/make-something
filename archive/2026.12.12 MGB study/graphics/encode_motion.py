"""Encode the rendered frames at the canvas size used by the player."""
from pathlib import Path
import sys


def encode(directory, output, count, duration, size):
    from PIL import Image

    frames = []
    alpha_levels = [round(round(a * 8 / 255) * 255 / 8) for a in range(256)]
    for n in range(count):
        with Image.open(directory / f"frame-{n:02}.png") as source:
            # Keep two detail samples per phone pixel, then restore the authored
            # canvas for the player's quarter-size layout. Keep soft edge coverage.
            rgba = source.convert("RGBA")
            small = rgba.resize((size[0] // 2, size[1] // 2),
                                Image.Resampling.LANCZOS)
            frame = small.resize(size, Image.Resampling.BILINEAR)
            frame.putalpha(frame.getchannel("A").point(alpha_levels))
            frames.append(frame)
    times = [round(i * duration / count) for i in range(count + 1)]
    frames[0].save(output, save_all=True, append_images=frames[1:], loop=0,
                   duration=[b - a for a, b in zip(times, times[1:])], quality=54, method=4)


if __name__ == "__main__":
    directory, output, count, duration, width, height = sys.argv[1:]
    encode(Path(directory), Path(output), int(count), int(duration), (int(width), int(height)))
