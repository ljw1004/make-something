# Illustrating the 2 CV

[The manuscript](../../../stories/2cv/2cv.md) loads baked transparent stills and WebP loops. Its hand-crank animation is encoded from [La Manivelle](../manivelle/README.md). Follow the [brief](../../../stories/2cv/design-brief.md#drawing-the-car) for the visual choices and [technical notes](../technical-accuracy.md) for teaching simplifications.

## Build from the repository root

Use the repository’s Node version, Python via uv, and a Mac with an OpenGL 3.3 context and the Baskerville and Gill Sans system fonts. The prototype’s source directory supplies the common mesh builder and pen and wash renderer. Install the Xcode command line tools and Homebrew’s `webp` package for the C++ compiler, `cwebp` and libwebp libraries. The following commands update the curated game directly.

```sh
export PYTHONDONTWRITEBYTECODE=1
uv run --with moderngl --with pillow --with numpy --with resvg-py python "archive/2026.12.12 2cv study/graphics/bake.py"
uv run --with moderngl --with pillow --with numpy --with resvg-py python "archive/2026.12.12 2cv study/graphics/details.py"
uv run --with moderngl --with pillow --with numpy --with resvg-py --with scipy python "archive/2026.12.12 2cv study/graphics/journey.py"
```

For a smaller pass append bench numbers to the first command, for example `5 20`. A new version of a reused assembly may also need its return views rebaked. The second command renders the separate reading illustrations. Append any of `19 22 25 29` to limit it to selected benches. The third command makes the square badge, cover, paper and final drive, and encodes the starting handle from `manivelle/art/turn.webp`.

The [cover renderer](cover.mjs) uses Playwright Chromium to place the rendered car and its shadows on the [Farm Gate watercolour](farm-gate.png). The 12 December 2026 cover uses a background generated with built-in imagegen. Keep the same source for all aspect ratios. See the [cover framing](../../../docs/ux.md#catalogue-and-story-identity).

[The encoder](encode.py) works from fresh renders in `runs/deux/`. Keep the original dimensions. Encode the transparent stills at quality 85 and the two full-page images at 86. Leave the workshop yard and PNG icon in their own formats. [The motion encoder](animation.cpp) reads complete poses from the reference loops and preserves their timestamps. Always start from these renders or the original prototype when changing settings. Repeated compression of the shipped images degrades the ink. For the steering rack, front hubs, sprung chassis and field crossing, the encoder takes every other pose and holds it twice as long. Keep the full set of poses when calculating the crop.

The renderer’s `motion_frames` table distinguishes moving views from stills. Both have the same extension. Use `review.py` to check the delivered counts and durations against the reference loops. The 27 bench mechanism loops contain 1,329 delivered poses. The separate manual sweep in the wiper entry adds 42. The encoder merges consecutive holds on the gear lever into longer frames. The gear train, lever and final drive use lossless intermediate renders to keep the stationary casing stable across frames. For the speedometer, take frames 70 through 109 of the 180-frame reference, counting from zero. This gives one complete turn at 16 km/h. The wipers keep all 180 frames including the pause at rest. The starting handle and the drive add 48 each.

## How the drawings fit

[The catalogue reader](catalog.mjs) uses the game parser to obtain active names, artwork paths and every producer of an item. [Route resolution](orders.py) counts identical supplies, checks that alternate orders fit the same parts and rejects goals and discoveries that any route can bypass. Letters a–i name the opening pieces. The remaining symbols name intermediate or finished assemblies. Leave the receiver second in each recipe.

[Metalwork](metal.py) supplies the turned, folded and swept shapes and the paths used for ink and highlights. [The renderer](bake.py) keeps the camera and scale fixed along a receiving branch. The extent table sets each bench’s longest visible dimension at phone size. Inspection groups enlarge a small branch together until installation. The fan, shroud and steering parts keep their fitted dimensions. A loose detail may reduce on installation. The same mesh materials carry through the loose pieces, fitted assemblies and moving rewards. The crop takes in all poses of each moving part.

| Benches | Drawings |
|---|---|
| 1–10 | [Crank, engine and auxiliaries](motor.py) including the [sump and oil passages](lubrication.py) and the [prototype’s fan and shroud](../manivelle/src/model.py) |
| 11–18 | [Gearbox through axles](transmission.py) |
| 19–25 | [Suspension, wheels, controls and platform](chassis.py) |
| 26–29 | [Starter, lamps, dial and wipers](instruments.py) |
| 30–37 | [Removable seats](banquette.py), [signwriting, coachwork and final assembly](coach.py) |
| 38 | [Suspension on a ploughed field](journey.py) |

## Check the delivered files

```sh
uv run --with moderngl --with pillow --with numpy --with resvg-py --with python-fcl python "archive/2026.12.12 2cv study/graphics/clearance.py"
node "archive/2026.12.12 2cv study/graphics/layout.mjs"
uv run --with moderngl --with pillow --with numpy --with resvg-py python "archive/2026.12.12 2cv study/graphics/registration.py"
uv run --with moderngl --with pillow --with numpy --with resvg-py --with scipy python "archive/2026.12.12 2cv study/graphics/review.py"
node "archive/2026.12.12 2cv study/check-inventory.mjs"
npm run lint -- stories/2cv/2cv.md --details
```

[Registration](registration.py) uses measurements saved by the full bake under `runs/deux/`. It matches the assembly pose and file digests to that bake. The loose window is drawn partway open within its full sweep. Its closed geometry registers the fit to the door. It compares every triangle's positions, normals and paint in fitted coordinates, counting copies. A join normally keeps both sets of meshes. For a change of section, motion or multiple copies, the table records the numbers of missing input meshes, lost receiver meshes and additional meshes. Investigate each changed count before revising the table. Equal counts alone can hide substitutions. A bounding box test also flags gaps over 0.6 model units between the entire addition and its receiver. Close boxes cannot establish support or clearance.

Run the registration command with `--returns` to compare all 37 handoffs directly from the models without bake measurements. A normal return must preserve every surface. The table of changed sections records the reason and a fingerprint of both drawings. Inspect each pair visually before accepting a changed fingerprint. Check the rigid parts of a changed section separately. The pump, the gearbox and the two groups on the wiper cable have their own placement checks. The steering axle must retain its camera and all its geometry, and the centres of the two outer sockets must follow the two balls in every steering pose. For a partial bake, append the same bench numbers to registration. This also runs all handoff checks. Motion checks cover the four marks on the input shaft, the rendered loop seam, the opposite travel of knob and fork, the 31-to-8 final drive, the stationary input shaft in neutral, track rod lengths and the angular position of the brass pinion measured from the exported frames.

For the last bench a separate check registers all nine return models to their previous versions. It reconstructs every expected state from the loose items and any repeated or reflected instances. The loom unfolds on installation. Its five rigid groups have their own placement checks and seven wires run between them. It checks the glazing, dashboard height, sole opening fit and the road camera, scale and model at rest. The catalogue reader checks the carried item and its satisfied final goal.

[Clearance](clearance.py) tests the actual triangle meshes of the final drive. See the [section notes](../technical-accuracy.md#differential-section-in-model-units) for the contact test. [Layout](layout.mjs) projects the opening and first joins with the production placement functions. It follows all final bench orders. The dashboard shelf has an authored centre to leave room for the blades above it and the cable below. Check the columns for a crowded opening, a missing exposed 44-point square and an item extending into the goals band. Badge and goal heights and stacking are estimates. Supply chapter numbers to narrow a rerun.

For each recipe, render the bare receiver into the result's crop, compare it with the saved result on a bench-coloured ground at quarter size and inspect the smallest changes. [Review](review.py) reads the delivered files directly. Supply individual numbers to limit it to those benches. A full run includes paired return views, inventory, cover and field animation. Inspect the opening pieces, each row and the loops at native sheet size before removing the temporary measurements and sheets. [Findings and limitations](../art-review/2026.12.12_13.57.30/report.md) · [Cable and seat follow-up](../art-review/2026.12.12_15.38.57/report.md) · [Dashboard and low-speed drive](../art-review/2026.12.12_16.06.38/report.md)

[Gearbox, steering and cross-chapter continuity review](../art-review/2026.12.12_19.10.00/report.md)
