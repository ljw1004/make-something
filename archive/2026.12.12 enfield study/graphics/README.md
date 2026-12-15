# Rendering the Bullet

[Browse the artwork](../preview.html) through the local Vite server. The [brief](../../../contrib/mechanic-enfield/design-brief.md) describes the material treatment. See the [technical review](../technical-accuracy.md) for what the cutaways omit. The game loads finished WebP items. It needs no 3D runtime.

The [lighting comparison](../art-review/2026.12.12_15.31.00/report.md) shows the change from strip lights to a wide doorway. All chapters share the lights and base metals in [forge.py](forge.py). [tools3d.py](tools3d.py) adds copper, enamel, lining and non-metal finishes. A change to a shared material calls for a new render of every affected view, including its returns and animations. Rebuild the cover and icon last.

## Rebuild

Export the Blender frames at their original dimensions. The renderer writes WebP at quality 80 for both stills and animations. Only animations end in `-animated.webp`. Use the short model name without this suffix when selecting a render job, for example `23:running`. The verifier checks the suffix against the decoded frame count. Keep the cover and catalogue icon as PNGs.

Use Blender 4.2, Node with TypeScript support, and Python with Pillow and NumPy. From the repository root run the following in sequence. The default Blender path on macOS is the application bundle. Elsewhere the command is `blender`. Set `BLENDER` to override either one. Set `BULLET_CPU=1` to bypass Metal.

```sh
cd "archive/2026.12.12 enfield study/graphics"
uv run --with pillow python render.py
uv run --with pillow python cover.py
uv run --with pillow --with numpy python verify.py
cd ../../..
npm run lint -- contrib/mechanic-enfield/enfield.md --details
```

For a selection use `render.py 2 3` or `render.py 19:tank 22:bullet`. Use `render.py 1:crank` for the rod and crankpin demonstration. The loop renders 20 fitting frames and one 32-frame turn, then replays the fit in reverse. The near cheek uses the same section as the engine bench. Use `render.py 21:mountings` to reframe the guarded chassis for the popup. This detail is separate from the pickup images. A full bake replaces the referenced art. Rebuild related views and the cover when a part changes. [Cover production](cover.py) uses [Afternoon light](../../../contrib/mechanic-enfield/assets/jali.webp) for the cover and the tank icon and leaves space for the Start bar on the cover. The gallery reads the manuscript directly and includes the returning views at the start of each chapter.

## Assemblies and motion

[The catalogue](catalogue.mjs) uses the shared parser and browser reading functions. It checks titles against the index through later chapters, the single illustration on each entry (including the hub close-up in the Cush drive entry), inclusion of every animation and the absence of external links in the manuscript. [Membership](plate.py) combines the supplies in each recipe and checks alternate routes. [Rendering](render.py) passes each item and its constituents into Blender, crops to the visible parts across all poses of that item and adds a soft shadow. Returning objects have their own numbered files. Keep the pickup rectangle tight, allowing for the [minimum size in the brief](../../../contrib/mechanic-enfield/design-brief.md#drawing-and-scale). The complete chassis fills its frame from the rolling chassis through the running cutaway. Its wheels stay aligned during the change from still to moving. For other fits, compare the parts after translating one visible landmark into alignment. Check that the other landmarks and the new part line up at that same scale and angle. Inspect the contact before changing the reference measurements.

| Source | Responsibility |
|---|---|
| [Opening bench](forge.py) | Lighting, material graphs, turned profiles, machined holes, and the original piston, rod and flywheel. |
| [Framing](framing.py) | Camera centres and sensor sizes that capture every fitting order in Blender. The exporter trims unused space from each item. |
| [Studio](studio.py) and [solid tools](tools3d.py) | Perspective camera, projected bounds, inspection scale, repeated parts, visibility, bent tube, gears, springs and formed surfaces. |
| [Engine](engine3d.py) and [motion](motion.py) | The same crank travels in the cylinder. A fixed rod length constrains the piston. The cam noses lift alternate followers at half crank speed. |
| [Transmission](drive3d.py) | Throttle, air cleaner, ignition, clutch, gearbox and the tangent runs and arcs of the chain. The carburettor and ignition return in their casings. The air slide and front suspension retrace their rendered poses on the return stroke. The chain bench uses 112 frames at 40 ms per frame. The released clutch allows the drum to travel 50 teeth while its centre stays still. |
| [Engine exterior](exterior.py) | Timing chest, pump and filter housings, gearbox end cover, tappet door, pushrod tubes, rocker covers and exhaust. The camera stays on the exhaust side. For the three rear drive views the studio renders the drum, sprockets, chain and guard again at the same coordinates. A small area of the foreground becomes translucent to reveal them. |
| [Cycle parts](bike3d.py) | Hubs, wire wheels, asymmetric treads, fork, frame, headlamp, tank, wiring, chain guard, footrests, installation and moving cutaway. The front brake uses 32 frames to show both arms turning the cams, then returning. Both hubs turn around fixed axles and brake plates. The centre stand folds back on its pivot for the running view. The final WebP replaces the still on the same motorcycle. For each frame of a fade, the renderer draws both views at the same wheel and crank angles, with the exhaust present in both. It blends them with premultiplied alpha. |
| [Saddle and tools](saddle.py) | A thin cover over a curved pad, grip strap, canvas pockets and a swinging toolbox door. |
| [Inventory checks](inventory.py) | Checks candidate IDs and size estimates, rebuilds the tree from its leaves and compares item names and captions. |

## Review

Run `uv run --with pillow python review.py 4 18` for disposable fitting strips at 390-pixel reference width. These show the receiver, addition and result of each recipe. They preserve the relative scale of items without simulating board placement. [Verification](verify.py) compares the art directory with the manuscript, checks recipe membership, relative positions of features on the rendered receivers, all six orders each for the controls and rolling chassis, both cover orders, 60 installation orders in chapter 21, all 24 final orders, the three chassis handoffs and numeric motion constraints, measures pickup size and transparent borders, and decodes every frame. It checks the first second, the loop seam and both wheels throughout the fades and the clearance beneath the raised stand. Inspect the actual contact as well. Raw Blender poses and sheets in `runs/enfield-forge/` and `runs/enfield-3d/` are disposable after export.
