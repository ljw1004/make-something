# Workshop-manual graphics for the MGB

Sculta describes the mechanisms as named solids in millimetres. Both renderers work offline. Chapters 1–5 use the [Blender renderer](render_manual.py). Chapters 6–38 use a [GPU renderer](later/raster.py) that draws the same GLB geometry with stepped light, metal highlights and depth-tested outlines. The game loads transparent PNGs and looping WebPs. The [design brief](../../../contrib/mechanic-mgb/design-brief.md) explains why a fitting changes colour or an assembly changes size.

## Workshop lighting

[The cover renderer](render_cover.py) generates the shared 780 × 1688 workshop paper and the catalogue art. Treatment C uses cool grey paper (`#e9edee`) with a fine `#e2e7e9` grid every 27 reference pixels. Both renderers add a broad, cool reflection to dark surfaces before the ink pass. Upward-facing planes receive more light. The fill falls away on bright metal and is reduced on saturated cool paint. This keeps the ribbing, tread and edges of dark parts distinct at play size.

[Chapter 1 contrast study](chapter-1-contrast.png) shows the standard fill on the left and the chapter 1 rendering on the right. This bench uses a separate cutaway treatment through the short-block animation. The [casting detail](chapter-1-casting.png) shows the further separation of the red tones and exposed metal, with the brighter machined faces on the right, before the installation of the upper bearing shells. The cylinder walls, bearing seats and register faces are selected by their dimensions in model space. Keep `machined_surfaces` aligned with [the block profile](models/bottom-end-block.sculta). A ramp across the full range of surface normals separates the sides of a recess. Side light picks out the steps at the bearing seats and crank cheeks, and stronger ink holds their boundaries at phone size.

In the later renderer, `RELIEF_FINISHES` selects the original meshes and material names for the [metal and rubber lighting study](suspension-lighting.png). A broad light above the camera and a narrower reflection from the right separate nearby planes. The upward-facing light stays fixed to the car. The smoother metal picks up a stronger reflection across its face. Apply this treatment before drawing the ink and leave blue fitting marks on their usual shading. Rebuild the source benches, their later appearances, the finale and catalogue art when these finishes change.

When changing the shared lighting, update `reflected_light` in [Blender](render_manual.py) and the matching fragment shader in [the later renderer](later/raster.py). Rebuild both sets of chapters before the cover, which uses the chapter 1 piston and pin. Compare the tyre, battery, starter and finished car on the grid, including a fresh blue fit.

## Render chapters 6–38

From the repository root, use Node with TypeScript support, uv and a local OpenGL 3.3 context. The first run of a model uses the pinned Sculta CLI through npx. The command below renders all later chapters. A shorter list of chapter numbers works too.

```sh
uv run --with moderngl --with pillow --with numpy python "archive/2026.12.12 MGB study/graphics/render_later.py" {6..38}
uv run --with moderngl --with pillow --with numpy python "archive/2026.12.12 MGB study/graphics/render_cover.py"
npm run lint -- contrib/mechanic-mgb/mgb.md --details
```

The [catalogue reader](later/catalog.mjs) uses the game parser for identities, recipe orders, slots and chapter returns. Default icon filenames identify the underlying models even when the manuscript changes the display names. Each module from [chapter 6](later/ch06.py) to [chapter 37](later/ch37.py) supplies Sculta source, placements, cameras, highlight selections and moving joints. The [scene builder](later/scene.py) resolves these references, including the original running engine. Compiled meshes are disposable under `runs/car-art/compiled/`. Apply each GLB node's position, rotation and scale before changing coordinate systems. Sculta can export multiple differently positioned parts using one mesh.

The chassis uses +X forwards, +Y to the left and +Z up. A driver looking forwards therefore sits at negative Y. On the installed engine the plug leads and dynamo run down the right, the induction and exhaust down the left. The timing and cooling benches expose the cam side in a mirrored view. On the oil bench [the Blender renderer](render_chapters.py) turns the head and timing gear to show the plug and filter side. Back on the cooling bench it puts the oil equipment behind the cam. Keep the open face of the block towards the camera throughout. [The scene builder](later/scene.py) uses the original model coordinates, reflects the head, timing drive and cooling system at installation and compensates for the reversal of rotation. Keep the oil filter on the right and the short block registered to the final cutaway. Use the two-pulley teaching view until the dynamo arrives, then replace its belt with the three-pulley run.

For one item, append `--item "Rear differential"` to the command for chapter 14. The renderer still measures peers at the same scale. When a solid changes, rebake the downstream assemblies that use it. For the [chapter 14 axle](later/ch14.py), check the [gear fits](../technical-accuracy.md#chapter-14-physical-review) and rebuild the affected views in chapters 14, 15, 22, 23, 34, 35, 37 and 38. Check the cover and icon as well.

For a body colour change, edit `coachwork` in [the material library](later/materials.sculta) and the inner panel finish in [the shell](models/roadster-shell.sculta). The upholstery and piping live in [chapter 28](later/ch28.py). Rebuild chapters 24–28, 33, 35, 37 and 38 and the cover for a change to both finishes.

The later loops sample twelve poses a second. The [folding roof](../../../contrib/mechanic-mgb/assets/items/ch26-roadster-body.webp) moves three rigid bows, the [instruments](later/ch36.py) register four transparent overlays on one fascia, and the [finale](later/finale.py) keeps the moving crank in the same place as the surrounding transmission during the cutaway. The last two fitting orders share a [still roadster](../../../contrib/mechanic-mgb/assets/items/ch37-1966-mgb-roadster.webp). Chapter 38 bakes the [cutaway](../../../contrib/mechanic-mgb/assets/items/ch38-running-mgb.webp) separately as a fixed illustration. Its frame uses the combined bounds of a complete crank revolution. The other mechanisms fade out before the close-up begins. [Artwork review](../art-review/2026.12.11_16.03.54/report.md)

## Playable artwork and scale

[See the four piston placements](chapter-1-fits.png) or [compare the first five chapters’ 61 combinations at reference phone size](scale-study.pdf). Each row shows the receiving part, the piece added and the result. The draggable WebPs have transparent backgrounds. The orthographic camera gives each axis at least 176 source pixels, a 44-pixel pickup target at reference size. The physical scale of the part stays fixed. The shared workshop surface is a [cool grey 780 × 1688 grid](../../../contrib/mechanic-mgb/assets/paper.png).

At the base assembly scale, a 100 mm length parallel to the picture plane spans **67, 70, 60, 45 and 45 screen pixels** respectively in chapters 1 through 5 at the 390-pixel reference width. Loose mechanisms can have their own stable inspection scale. The oil-pump branch uses 2.15× through nesting, housing and pickup. Its only reduction comes when the finished pump fits to the engine. The larger assemblies can occupy most of the bench. Returning assemblies use the manuscript’s `from chapter … icon` declaration at a chapter boundary. [Camera settings](bench_scale.py)

For each recipe, compare the receiving mesh and its result from the same camera. Reuse the casting, cutaway, materials and existing fitted pieces in the same pose. The canvas grows to accommodate added geometry. Start with the final join and keep both branches in that view throughout same-scale work. A small completed assembly can turn as it shrinks onto a much larger receiver. Pair a tiny fitting with the smallest assembly that explains it. Seat the rod cap on its split line in every pose. Its two shells form a single bearing eye before and after installation. Give each loose token a single recognisable shape. The [radiator tanks](radiator-tank-fits.png) close the two open ends of a preassembled finned core. One loose tank supplies both ends. The first drag seats the capped tank at the top and colours it blue. The second seats the outlet tank below, colours it blue and restores the top tank’s dark finish. Each shared result uses the same meshes and selects the fitted-part colour from the route the player took. One loose bent hose supplies both fitted runs. Use a permanent inspection opening when the body would hide the joint. The piston skirt exposes its pivot pin, the crank webs expose the rod caps, and the head exposes its valve seats from the beginning of the build.

The relief-valve cutaway at the back of the block turns the bore upright to expose the spring and plunger. Its angle is illustrative. The workshop manual places the valve at the rear of the left side of the block. [MGB Workshop Manual, oil pressure relief valve](https://cchl.co.uk/images/pdfs/CCHL-MGB-Workshop-Manual-PDF.pdf#page=39)

Blender masks the exposed faces of the incoming component in the assembled result. The later renderer shades those faces in the ordinary depth pass. For an inspection opening, use a sectioned solid in the scene before rendering. Chapter 37 uses the same cut in the scuttle and bulkhead throughout the open cockpit views. See the [depth and visibility rule](../../../contrib/mechanic-mgb/design-brief.md#preserve-size-through-a-build). Check how much of its shape remains recognisable at phone size. A long shaft can disappear behind bearings, and a dark tank can disappear against the frame around a core. Check the complete edge at playing size. Blue uses the underlying shadows and highlights. A yellow glow uses the same mask. Run the chapter renderer with `--compare-glow runs/car-glow` to write the yellow alternatives separately. For a hard-to-see fit, the playable art holds blue steady and restores the material on the next result. The [design brief](../../../contrib/mechanic-mgb/design-brief.md#preserve-size-through-a-build) covers selection. In later chapters, `DISPLAY` maps the loose piece to its compact bench view. `ALTERNATIVES` can select an empty list when only one assembly order needs blue. `UNMARKED` suppresses both variants. Animated rewards skip the automatic fit pass. On the shared cooling-engine result, a conditional icon selects the mark when the thermostat was the last addition. [Compare both treatments at playing size](fit-colour-trial.png) · [Earlier oil-pump fit study](oil-pump-fit.png) · [Chapter 3 at phone scale](chapter-3-highlights.png) · [Earlier thermostat comparison](thermostat-fit.png)

To audit scale, take the actual receiver, donor and result from each recipe, including alternatives. Compare the receiver’s world-space placements, camera direction and magnification with the result. Check the incoming part’s view as well. A change within a chapter requires an actual reduction from inspection magnification onto a physically much larger receiver. Compare the rendered silhouettes at quarter resolution as well. Geometry alone misses a jump from one narrow strip to a whole row.

From the repository root, run the following to bake the first five chapters and regenerate their size study. Install `cwebp` for the final quality 90 stills. The renderer compiles strict Sculta scenes and caches the intermediate GLBs under `runs/`. To inspect a single item, add e.g. `--item "Piston"` to the Blender command.

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b -t 4 --factory-startup --python-exit-code 1 \
  -P "archive/2026.12.12 MGB study/graphics/render_chapters.py" -- --chapters 1 2 3 4 5
uv run --with pillow --with reportlab python "archive/2026.12.12 MGB study/graphics/scale_guide.py"
```

## The turning short block

The [chapter 1 reward](../../../contrib/mechanic-mgb/assets/items/moving-pistons-and-crank.webp) makes one revolution in two seconds. Its 32 equally spaced poses give the player time to follow one crank pin around its circle. The fixed camera starts in the last assembly pose. The bearing caps stay on the casting while the crank turns, the rods pivot about their pins and the pistons slide along their bores. A little extra canvas lets the counterweight swing past the bottom of its starting outline. Chapter 3 uses the still timing-bench view.

To rebake only the reward, use `--chapters 1 --item "Short block"` with the Blender command above. The renderer solves the rod angles from the crank position and fixed eye spacing at every frame. The WebP stores the timing and repeats continuously.

## Where to watch the other mechanisms

| Chapter | Animated item | What to look for at phone size |
|---|---|---|
| 2 · Valves and rockers | [Cylinder head](../../../contrib/mechanic-mgb/assets/items/pushrod-operated-valves.webp) | All eight rockers work over two crank turns. Gold follows lift so the rising follower, tipping rocker and descending valve can be picked out together. The sequence follows the MGB firing order with a smooth illustrative lift between the specified opening and closing angles. [Valve timing](https://cchl.co.uk/images/pdfs/CCHL-MGB-Workshop-Manual-PDF.pdf#page=11) · [Firing order](https://cchl.co.uk/images/pdfs/CCHL-MGB-Workshop-Manual-PDF.pdf#page=28) |
| 3 · Two turns, four strokes | [Timing drive](../../../contrib/mechanic-mgb/assets/items/tensioned-timing-chain.webp) | The small wheel turns twice while the big wheel turns once. The pale stripes turn with the gears. |
| 3 · Two turns, four strokes | [Four-stroke engine](../../../contrib/mechanic-mgb/assets/items/four-stroke-engine.webp) | A window in the gasket exposes the cylinder nearest the chain. Its piston draws in the blue mixture and compresses it. Orange shows the power stroke, then the rising piston clears brown exhaust. |
| 4 · Oil circulation | [Oil pump and pickup](../../../contrib/mechanic-mgb/assets/items/oil-pump-with-pickup.webp) | Follow the screen and bent pipe into the pump. An off-centre rotor makes pockets grow and close inside the ring. This is the last bench assembly that exposes them. |
| 4 · Oil circulation | [Lubricated engine](../../../contrib/mechanic-mgb/assets/items/engine-with-circulating-oil.webp) | Bright bands travel up the pickup and along the open oil gallery as the crank turns. Branches feed its bearings. Amber and gold represent the same oil. The film is enlarged for visibility. [MGB lubrication diagram](https://cchl.co.uk/images/pdfs/CCHL-MGB-Workshop-Manual-PDF.pdf#page=37) |
| 5 · Engine cooling | [Engine and radiator](../../../contrib/mechanic-mgb/assets/items/engine-and-radiator.webp) | The pistons and crank drive the working engine, and the fan turns behind the core. Red stream bands follow the hot hose, dots cool as they descend the exposed tubes, and blue bands follow the return hose to the pump. The black edges and clamps belong to the actual hose meshes. |

Each reward can be rebuilt with the Blender command above using its chapter and item title. The [original cooling comparison](cooling-motion-comparison.webp) records the motion study before the fan and oil circuit corrections. Its left panel isolates the cooling system. The right panel adds motion in the engine. The [current reward](../../../contrib/mechanic-mgb/assets/items/engine-and-radiator.webp) retains the working crank, pistons, valves and cylinder charge alongside the three-blade fan. The temperature colours and flow speeds are illustrative. The cast water passages inside the engine remain hidden.

To rebuild the comparison after rendering the ordinary chapter 5 reward, pass `--chapters 5 --item "Engine and radiator" --cooling-only-motion runs/car-cooling-only.webp` after the Blender command’s `--`. Build the synchronised preview with the following command.

```sh
uv run --with pillow python "archive/2026.12.12 MGB study/graphics/compare_cooling.py" \
  runs/car-cooling-only.webp contrib/mechanic-mgb/assets/items/engine-and-radiator.webp \
  "archive/2026.12.12 MGB study/graphics/cooling-motion-comparison.webp"
```

## Original rendering studies

| Piston and pivot pin | Water pump housing and impeller |
|---|---|
| ![A dished aluminium piston and hollow steel pin on ivory paper](piston-manual.png) | ![A cast housing beside the shaft and curved vanes that fit inside it](water-pump-manual.png) |
| [Three fitted meshes](piston-joint.sculta) · [Transparent assembly PNG](pinned-piston-and-rod.png) | [Two meshes with an exploded pose](water-pump-study.sculta) |

The original user-supplied MGB illustration sets the direction for the trial. The piston preview shows the paper treatment with a cast shadow. The water-pump preview shows the transparent treatment for draggable items, with shading inside the housing and between the blades. Both studies use illustrative dimensions.

## Render a mesh or an assembly

From the repository root, the following commands reproduce all three PNGs on the development Mac. Blender 4.2.19 LTS, Node.js and npm are sufficient. Each invocation accepts a Sculta source or a previously compiled GLB.

```sh
cd "archive/2026.12.12 MGB study/graphics"
blender=/Applications/Blender.app/Contents/MacOS/Blender
manual() {
  "$blender" -b --factory-startup --python-exit-code 1 -P render_manual.py -- "$@"
}

manual piston-joint.sculta pinned-piston-and-rod.png --frame scene
manual piston-joint.sculta piston-manual.png --only piston --only pin \
  --offset pin 86 -15 -13 --paper --size 768
manual water-pump-study.sculta water-pump-manual.png \
  --offset impeller 0 0 -24 --size 768
```

`--only` selects a mesh by name and can be repeated. `--offset` gives an individual mesh a translation in world millimetres. The default orthographic view looks from `4 -6 4` towards the subject, with Z up. Use `--eye 4 -6 -4` for an underside inspection. A single item fills the frame automatically. Use `--frame scene` to hold the camera fixed on the original family across several build states, or `--frame piston` to keep a close view on the pin bore. A locked view can deliberately crop geometry beyond its subject.

For example, these two images use exactly the same framing. The second adds just the pin. At 64 pixels the pin is easy to miss in the full assembly view. A close view shows the new ring of steel inside the bore.

```sh
mkdir -p ../../../runs/piston-detail
manual piston-joint.sculta ../../../runs/piston-detail/aligned.png \
  --only piston --only rod --frame piston --size 256
manual piston-joint.sculta ../../../runs/piston-detail/pinned.png \
  --frame piston --size 256
```

## Mesh-author handoff for Sol Medium

1. Take one mechanism family and its item names and brace-delimited picture descriptions from [the manuscript](../../../contrib/mechanic-mgb/mgb.md). Identify which pieces return in later states, the working axis, and the opening or contact that makes the fit understandable. Check the [parts survey and factory references](../README.md#parts-survey) for the chosen car.
2. Author one `.sculta` source in millimetres. Give independently moving or removable pieces distinct, stable names. Put fitted partners on a common axis and keep their relative scale. An exploded source should record the translation back to the fitted pose. Use underscore-prefixed names for temporary solids so they stay out of the exported scene.
3. Build visible construction into the mesh. A shaft needs a true bore if the player can see through it. A groove, shoulder or small chamfer can separate mating faces at icon scale. Use enough segments for visible circles to remain round. The piston study uses 96 or 128 on its widest curves. Use base colour, metallic and roughness to distinguish cast iron, polished steel, enamel and rubber. A centred turned part may use a material name such as `turned_z_aluminium` or `turned_y_steel` to get a radial highlight on faces square to its **local** turning axis.
4. Export the **whole named scene** with Sculta's strict check. Inspect both the loose pieces and their fit. The water-pump study seats its impeller with `--offset impeller -82 -49 -38`. The piston joint releases its pin with `--offset pin 0 -82 0`. A watertight solid can still produce a stray ink line or a misleading silhouette. Look at the baked PNG and a board-size reduction before handing it over.
5. Return the source, the names and poses needed for each story item, and a representative PNG. Call out any feature that needs a close view, a section or movement. Reuse the family source for the derived items. A chapter reward can animate those named parts in Blender and bake the result offline.

## Original Sculta setup proof

Use Sculta to model a mechanism in millimetres and preview how its parts fit. Export the named parts together as GLB and import that file into Blender for the chapter reward. The study below uses a simplified piston with three ring grooves, a through-bore and a loose hollow pivot pin. The dimensions illustrate the fit.

![Sculta preview of the piston with the pivot pin lined up outside its bore](piston-study.png)

## Reproduce the preview

Run from the repository root with Node.js 18 or later and npm. The pinned command uses the WebAssembly build from npm's cache. Sculta is an artwork tool and lives outside the game's package dependencies. [Upstream quickstart](https://github.com/wrong-nebula/sculta#quickstart)

```sh
cd "archive/2026.12.12 MGB study/graphics"
npx --yes --package=sculta-3d@0.4.6 sculta eval --strict --scene \
  --view iso --size 512 --render piston-study.png --out piston-study.glb \
  piston-study.sculta
```

The [editable model](piston-study.sculta) gives each moving piece a name and material. Keep `--scene` when exporting an assembly. The default exports only the last part. Use `sculta spec` with the same npm invocation for the modelling language. [Sculta CLI and assembly examples](https://github.com/wrong-nebula/sculta#for-ai-agents)

## Open the assembly in Blender

Use **File → Import → glTF 2.0** and select [piston-study.glb](piston-study.glb). On this Apple Silicon Mac, Blender 4.2.19 LTS imported two separate mesh objects, `piston` and `pivot_pin`, with their aluminium and steel materials. The piston measures 76 mm across in Blender. Sculta's strict check reported both meshes watertight. To try the fitting motion, translate the pin 77 mm along the positive world Y axis from its imported position to centre it in the bore.

The shell command is sufficient for building and rendering models here. For a future interactive MCP session, the tested stdio command is `npx --yes --package=sculta-3d@0.4.6 sculta-mcp`. It exposes `eval`, `inspect`, `tx` and `export`. [Upstream agent setup](https://github.com/wrong-nebula/sculta/blob/main/docs/agent-setup.md)
