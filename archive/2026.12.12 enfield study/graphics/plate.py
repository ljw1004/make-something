"""Item membership and the view of each assembly on its next bench."""

import json
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
STORY = HERE.parents[2] / "contrib" / "mechanic-enfield"
ART = STORY / "assets"
BOOK = json.loads(subprocess.check_output(["node", HERE / "catalogue.mjs"]))
NAMES, PATHS, RETURN_NAMES = {}, {}, {}
CHAPTERS = []


def path(k, n):
    return ART / "items" / f"{k}-{n}.webp" if returns.get(k) == n else PATHS[k]


def key(i):
    k = Path(BOOK["icons"][i]).stem.removesuffix("-animated")
    NAMES[k] = BOOK["names"][i]
    PATHS[k] = STORY / BOOK["icons"][i]
    return k


pieces, routes, returns = {}, {}, {}
for n, ch in enumerate(BOOK["chapters"], 1):
    items = [key(i) for i in ch["items"]]
    recipes = [tuple(map(key, r)) for r in ch["recipes"]]
    for item, name in ch["returns"].items():
        RETURN_NAMES[n, key(item)] = name
    for k in items:
        pieces[k] = {k}
    for a, b, k in recipes:
        for x in a, b:
            if x not in items:
                returns[x] = n
        union = pieces[a] | pieces[b]
        assert not pieces[a] & pieces[b] and (k not in routes or union == pieces[k]), k
        pieces[k] = union
        routes.setdefault(k, []).append((a, b))
    CHAPTERS.append((ch["name"], items, recipes))

# One additional render job for the inherited bike, with identical membership.
CHAPTERS[-1][1].append("running")
pieces["running"] = pieces["bullet"]
NAMES["running"] = NAMES["bullet"]
PATHS["running"] = STORY / BOOK["animation"]
