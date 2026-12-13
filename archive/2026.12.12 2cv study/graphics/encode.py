"""Encode the 2CV drawings from uncompressed stills and full-rate reference loops."""

from functools import cache
from pathlib import Path
from subprocess import check_output, run


@cache
def encoder(work):
    source = Path(__file__).with_name("animation.cpp")
    binary = work / "animation"
    prefix = Path(check_output(["brew", "--prefix", "webp"], text=True).strip())
    run(["clang++", "-std=c++17", "-O2", f"-I{prefix}/include", f"-L{prefix}/lib",
         source, "-lwebpdemux", "-lwebpmux", "-lwebp", "-o", binary], check=True)
    return binary


def publish(source, dest, work):
    """Replace a drawing only after the encoder succeeds."""
    target = work / ("encoded-" + dest.name)
    if source.suffix == ".png":
        quality = "86" if dest.stem in ("cover", "road") else "85"
        run(["cwebp", "-quiet", "-m", "4", "-q", quality, source, "-o", target], check=True)
    else:
        # Keep the full-rate reference for framing and take alternate poses
        # only in the four evenly timed loops reviewed at half frame rate.
        stride = 2 if dest.name in {"16-7.webp", "17-8.webp", "21-7.webp", "38-road.webp"} else 1
        # One whole turn at 16 km/h. Only the wipers need the stop and restart.
        interval = ["70", "110"] if dest.name == "28-8.webp" else []
        run([encoder(work), source, target, str(stride), *interval], check=True)
    target.replace(dest)
