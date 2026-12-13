# La Manivelle

[Play the chapter](http://127.0.0.1:5173/index.html?story=archive/2026.12.12%202cv%20study/manivelle/manivelle.md) with the repository development server running. [Exploded plate](plate.jpg) · [Turning assembly](art/turn.webp) · [Manuscript](manivelle.md) · [Art direction](../../../stories/2cv/design-brief.md#drawing-the-car) · [Art review](../art-review/2026.12.12_09.21.18/report.md)

The [full story](../README.md) uses this illustration style throughout. This standalone prototype takes one detail of bench 5 further. The player fits the fan to its hub and the guide to the wire screen. A bolt has to hold the fan on the crankshaft. Its other job becomes apparent when the player tries the handle.

The supplied Citroën plate shows the handle A 251-1, guard A 251-87, fan A 241-1 and collector A 242-1 on a common axis. See the [Type A source notes](../technical-accuracy.md) for the fitted car. The separate guard stays and hub are playable subdivisions. The collector comes on a cropped engine with the crank nose visible. The demonstration stops at turning the engine by hand. Blade pitch, jaw profile, fasteners, clearances and the blue-green, ochre and red finishes are illustrative.

## Construction and drawing

[model.py](src/model.py) lofts the collector from a rolled intake into two flared cheeks, twists the blades and bends the crank. [draw.py](src/draw.py) projects the same meshes at each fit. [wash.frag](src/wash.frag) lays in colour, paper tooth, shadows and pen edges. The additional drawing lives in [the collector overlay](src/shroud.svg), individual blade strokes on the mesh and [the folded cloth](src/linen.svg). The overlay stays registered to the mouth as the crop changes. [edition.py](src/edition.py) draws the worktop, builds the cover and exploded plate and renders a complete turn with one crop.

## Rebuild from the repository root

Use macOS with a local OpenGL context and the Baskerville and Gill Sans system fonts. The player only loads the baked files. The first command generates the stills. The second makes the complete edition and two disposable comparisons in `runs/manivelle/`.

```sh
export PYTHONDONTWRITEBYTECODE=1
uv run --with moderngl --with numpy --with pillow --with resvg-py python "archive/2026.12.12 2cv study/manivelle/src/draw.py"
uv run --with moderngl --with numpy --with pillow --with resvg-py --with scipy python "archive/2026.12.12 2cv study/manivelle/src/edition.py" turn review
npm run lint -- "archive/2026.12.12 2cv study/manivelle/manivelle.md" --details
```
