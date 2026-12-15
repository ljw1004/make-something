# Settlement icons · 14 December 2026

The [requests](requests.json) pair each selected 1254 × 1254 PNG master with its ordered references from the [live icon set](../../../../stories/settlement/assets/icons/). The three woodcuts show the intermediate step before the last piece arrives.

| Master | What remains to do | Export |
|---|---|---|
| [Milled flour](milled-flour.png) | Transfer flour from the collecting tub into a sack. | 224 × 224 |
| [Fuelled kiln](fuelled-kiln.png) | Fit the bellows to the kiln loaded with charcoal. | 288 × 224 |
| [Timed wind observation](timed-wind-observation.png) | Put the timed windsock reading on paper. | 224 × 224 |

From the repository root, run the [exporter](export.py) to rebuild the three runtime PNGs. Append `--item fuelled-kiln` to select one by filename stem.

```sh
uv run "archive/2026.11.06 settlement study/artwork/2026.12.14-learnt-consistency/export.py"
```

The exporter finds the bounding box at alpha 16 or above, fits the crop proportionally within the canvas with at least six pixels of padding on each side, and centres it. It replaces only fully transparent pixels with black at alpha 1 so the full rectangle counts in the [story’s drop calculation](../../../../stories/settlement/design-brief.md). All three exported PNGs have the planned dimensions and an alpha range of 1–255.
