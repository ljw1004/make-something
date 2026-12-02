# 2 December 2026 — Sponge cake continuity

The plain sponge sheet stays flat while it receives jam. Adding whipped cream finishes the roll for afternoon tea. Plain sheet sponge also supplies trifle cubes and the base of the Baked Alaska. Celebration cakes bakes a whole round sponge and splits it horizontally before filling it.

The built-in imagegen tool produced each master in transparent-background mode. The exports use the following source crops and destination rectangles in pixels, ordered left, top, width, height. The two sheet states share one crop and canvas. The fitted roll sits inside the earlier roll’s footprint on the bottom tier.

| Runtime illustration | Source crop | Destination rectangle | Canvas |
|---|---|---|---|
| [Sponge sheet](../../../../stories/cookbook/assets/rework/items/sponge-sheet.png) | 4, 97, 1528, 812 | 4, 4, 432, 230 | 440 × 238 |
| [Jam-spread sponge](../../../../stories/cookbook/assets/rework/items/jam-spread-sponge.png) | 4, 97, 1528, 812 | 4, 4, 432, 230 | 440 × 238 |
| [Sponge cubes](../../../../stories/cookbook/assets/rework/items/sponge-cubes.png) | 163, 43, 1200, 925 | 4, 4, 264, 204 | 272 × 212 |
| [Round sponge](../../../../stories/cookbook/assets/rework/items/round-sponge.png) | 126, 55, 1261, 911 | 4, 4, 416, 301 | 424 × 309 |
| [Split sponge](../../../../stories/cookbook/assets/rework/items/split-sponge.png) | 76, 17, 1380, 985 | 4, 4, 448, 320 | 456 × 328 |
| [Oven with a round tin](../../../../stories/cookbook/assets/rework/stations/round-tin-oven.png) | 213, 122, 1109, 786 | 4, 4, 632, 448 | 640 × 456 |
| [Fitted tea roll](../../../../stories/cookbook/assets/rework/compounds/tea-stand-jam-and-cream-roll.png) | 59, 32, 1436, 959 | 465, 653, 302, 202 | 880 × 960 |

## Generation prompts

### Sponge sheet

Inputs in order are [reference 1](../../../../stories/cookbook/assets/cooks-pen/items/sponge-cake.png), [reference 2](../../../../stories/cookbook/assets/cooks-pen/items/jam-and-cream-roll.png). [Selected master](sponge-sheet-master.png)

```text
Create a game inventory icon in the same vintage Cook’s Pen food illustration style as the references. One thin, flat rectangular sheet of baked vanilla sponge cake, the kind baked in a shallow tray for a Swiss roll, turned out and sitting by itself. Show the whole straight-sided rectangle, with a few gently rounded corners, about 3:2 width to depth. View from above and the front so the broad flat golden top and its very thin pale-yellow porous crumb at the close side are both visible. Lightly golden unfloured top, soft finely textured crumb, irregular fine brown pen contours and warm watercolour washes from the references. The rectangle must look thin and flexible enough to roll. Only one plain, uncut sheet, with no jam, cream, plates, cut wedges, crumbs, tray, or surroundings. Isolated cutout with genuine transparent background and a tiny margin, no cast shadow. Fill the canvas.
```

### Jam-spread sponge

Inputs in order are [reference 1](sponge-sheet-master.png), [reference 2](../../../../stories/cookbook/assets/cooks-pen/items/jam-and-cream-roll.png). [Selected master](jam-spread-sponge-master.png)

```text
Edit the first reference game icon of a plain flat sponge sheet. Change ONLY the top surface by spreading a thin even layer of smooth red fruit jam on the top, the same dark ruby jam seen in the second reference. Keep a narrow neat border of golden sponge visible around all four edges. The sheet stays wholly flat and unrolled. Retain exactly the first reference’s geometry including near-frontal perspective, thin crumb edge, width, size, position, golden crust, corner shapes and tight margins. The cut edge facing the viewer is entirely the pale yellow sponge crumb. Use subtle light knife-spread marks in the thin jam, in this vintage irregular fine-pen and watercolor style. No cream, sugar, rolling, curling, detached piece, plate, utensils or backdrop. Keep genuine alpha transparency on all areas surrounding the sponge sheet.
```

### Sponge cubes

Inputs in order are [reference 1](../../../../stories/cookbook/assets/cooks-pen/items/trifle-base.png), [reference 2](../../../../stories/cookbook/assets/rework/items/bread-cubes.png), [reference 3](../../../../stories/cookbook/assets/cooks-pen/items/sponge-cake.png). [Selected master](sponge-cubes-master.png)

```text
Create a small transparent Cook’s Pen game icon of a handful of six golden vanilla sponge cake cubes for trifle. They are the cake pieces at the bottom of the first reference, before being put into the bowl. Cut from one flat thin sponge sheet into roughly cube-shaped chunks. Use the second image ONLY for the idea of a compact grouping of small cubes; the third reference supplies the fine, tender yellow cake crumb and delicate golden top. Cake crumb should appear soft and porous with many tiny holes, pale sunny yellow, with a very thin golden baked skin only on some upper faces. Straight knife-cut edges with slightly friable corners. Fine irregular ink contours and lightly varied watercolour. No dish, custard, icing, fruit, utensils, bread crust, or other props. Entire cutout visible with a small margin, genuinely transparent around and between the pieces.
```

### Round sponge

Inputs in order are [reference 1](../../../../stories/cookbook/assets/cooks-pen/items/sponge-cake.png), [reference 2](../../../../stories/cookbook/assets/cooks-pen/items/vanilla-sandwich-cake.png). [Selected master](round-sponge-master.png)

```text
Edit the round vanilla sponge cake in the first image into one whole, uncut round sponge for a cooking game. Reconstruct the missing wedge as continuous unbroken cake and remove the detached wedge, grounding and loose crumbs. Make a single solid round cylinder with gently softened top rim, golden-brown baked top and sides, the proportions and slight three-quarter elevation of the supplied cake. The height should match the two unfilled sponge layers that will later be cut from it, around half the width; no horizontal seam yet. Preserve this project’s fine irregular pen contours, delicate sponge texture and rich golden watercolour wash. The second reference shows the future buttercream sandwich cake and serves only as a style/scale reference. No frosting, powdered sugar, cream, plate, base or other props. Keep the whole cylinder in the frame on genuine transparency with a small even margin.
```

### Split sponge

Inputs in order are [reference 1](round-sponge-master.png), [reference 2](../../../../stories/cookbook/assets/cooks-pen/items/vanilla-sandwich-cake.png). [Selected master](split-sponge-master.png)

```text
Edit the first reference whole round vanilla sponge for a game icon showing the result of a knife splitting it horizontally through the exact middle. Two equal full circular round cake layers of the exact same diameter, each one half the original side-wall height, with golden brown sides and thin horizontal cut surfaces. Set the bottom half firmly on its base, cut side up. The top half is still right-side up and rests on the bottom, slid slightly up and towards the back right about 15 percent of a diameter, so a wide front crescent of pale tender yellow cut crumb from the bottom half is plainly visible between the two golden crusts and each round piece can be counted. Nothing is suspended in the air. Show the same size of each round, warm cookery watercolor tones, fine dark contours, and viewing elevation as in the first image. The second reference shows the eventual buttercream sandwich and is a texture reference only. There are exactly two unfilled full circles. No cream, frosting, wedge, knife or plate. Genuinely transparent background with a small margin.
```

### Oven with a round tin

Inputs in order are [reference 1](../../../../stories/cookbook/assets/cooks-pen/backgrounds/air-in-the-sponge.webp). [Selected master](round-tin-oven-master.png)

```text
Create one isolated simple antique arched brick oven as a reusable hotspot for the game page in the reference. Match its very spare fine graphite outline style: front view, arched stone opening with a few brick seams, simple short chimney, thin baseline. Draw one clearly circular round cake tin as a shallow metal cylinder in three-quarter view resting centrally inside the bottom of the oven mouth, to cue the shape used for baking sponge. Use thin medium-grey graphite with very light crosshatching only where useful to see the tin's curved rim. Draw the oven and tin in scale as a single quiet monochrome working station. Absolutely no room, page or paper wash, no colour, heavy shadows, lettering, utensils, finished cake or decorative graphics. Genuinely transparent PNG around the lines and throughout negative space; opaque or semitransparent graphite strokes only. Tight isolated drawing with small clear margins, all art in frame, landscape composition.
```

### Fitted tea roll

Inputs in order are [reference 1](../../rework-art/sources/fitted-tea/jam-roll.png), [reference 2](../../../../stories/cookbook/assets/cooks-pen/items/jam-and-cream-roll.png). [Selected master](fitted-jam-and-cream-roll-master.png)

```text
Edit the first reference into the same food cutout for the bottom right of a miniature tiered tea stand. Preserve the first reference’s arrangement and geometry extremely closely: a short rounded Swiss roll body at back right, its circular exposed spiral facing the viewer at right, and exactly one low oval slice overlapping in front at left. Replace the simple red jam stripe in BOTH exposed cut faces with a recognizable spiral of thick white whipped cream bordered by a thin ruby-red jam stripe, matching the second reference food. The first reference is the placement/size master and the second controls the visible cream and jam filling only. Keep the tiny fine ink and vintage Cook’s Pen golden sponge wash. Make the cylinder and low separate slice read at very small icon size and retain the existing right-facing cut face and stable flat bottom. Remove the ambient coloured backdrop and shadows. Food only, isolated on genuine alpha transparency, with very small clear margins, no plate and no stand.
```
