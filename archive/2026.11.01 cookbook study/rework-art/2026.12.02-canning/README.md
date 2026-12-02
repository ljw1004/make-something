# 2 December 2026 — Bottling and canning artwork

## Bean stew tin

The sealed tin’s paper label shows the same elongated golden beans and scattered herbs as the stew. The [runtime icon](../../../../stories/cookbook/assets/cooks-pen/items/processed-bean-stew-tin.png) is a 269 × 304 PNG exported from the [selected master](bean-stew-tin-master.png) with `sips -z 304 269`.

The built-in imagegen tool edited the [earlier tin](earlier-tin-reference.png) with the [bean stew icon](../../../../stories/cookbook/assets/cooks-pen/items/bean-stew.png) as the second reference. It used transparent-background mode.

### Tin generation prompt

```text
Edit the first reference icon, the sealed Cook’s Pen stew tin, for the Bottling and canning chapter of a cooking game. Keep its exact size and proportions, upright three-quarter view, bright silver sealed lid with concentric rings, base rim, cream paper wrapper, terracotta bands, and soft irregular pen-and-watercolour finish. Change the picture printed in the middle of the wrapper to show the beans in the second reference, the actual bean stew. Paint a few large, clearly elongated, slightly kidney-curved, pale golden-beige beans with small dark bean-eye marks and visible individual outlines. A few small green herb flecks can suggest the stew. Make the beans readable at 70 px icon size by keeping the group simple and each bean distinct. The picture is printed onto the label and follows the cylinder. Use the flatter warm buff colours of the cooked beans in the second reference. Avoid round orange-red fruit shapes, tomato features, text, utensils, and detached decorations. Preserve the exact pose of the can and keep the entire can as an isolated cutout with genuinely transparent surroundings.
```

## Boiling-water bath

The left station is a stockpot with visible water and steam. The empty jar gains droplets and steam after the first bath. The filled jar returns to the same station for processing.

Restore the clean [page painting](../../page-composition/images/fruit-kept-for-another-day.png) in the rectangle `0, 174, 392, 268` of the [earlier registered page](../../pencil-stations/production/backgrounds/fruit-kept-for-another-day.png). Use the original frame offset of 55 and keep the 780 × 1688 canvas. Place the bath at 74% opacity. Export the [runtime background](../../../../stories/cookbook/assets/cooks-pen/backgrounds/fruit-kept-for-another-day.webp) with `cwebp -q 94 -m 6`.

| Illustration | Source crop | Destination rectangle | Canvas |
|---|---|---|---|
| [Bath](boiling-water-bath-master.png) | 395, 70, 829, 822 | 101, 184, 218, 216 | 780 × 1688 |
| [Sterilized jar](sterilized-jar-master.png) | 152, 5, 1332, 937 | 4, 4, 344, 242 | 352 × 250 |

All rectangles use left, top, width and height in pixels. The [sterilized jar export](../../../../stories/cookbook/assets/rework/items/sterilized-jar.png) retains transparency. The jar lands below the bath so the filled jar can be lowered back in.

### Bath generation prompt

The built-in imagegen tool used the [pencil saucepan](../../pencil-stations/production/sources/saucepan.png) as its reference, with transparent-background mode enabled.

```text
Create an isolated fixed cooking station in the same spare Cook’s Pen graphite line illustration as the reference. A deep, wide open water-bath stockpot on a low simple single-burner ring. Keep reference view, front with a shallow view into the oval opening; give the pot two small short loop handles instead of one long handle, three very thin gently curved steam strokes and a few small subtle bubbles or ripples on the visible water surface. One tall recognizable saucepan/stockpot, wide enough to be a clear game drop target. Fine quiet grey pencil lines and very sparse light graphite shading only, no colour, opaque white fill, paper, texture outside the station, jar, lid, controls except the burner knob, decoration, frame, letters, background or cast shadow. Genuine transparency outside the strokes and over open negative space. Whole drawing in frame with a small clear margin.
```

### Sterilized jar generation prompt

The built-in imagegen tool edited the [preserving jar](../../../../stories/cookbook/assets/cooks-pen/items/preserving-jar.png) in transparent-background mode.

```text
Edit this Cook’s Pen food game inventory drawing into the exact same empty preserving jar immediately after lifting it from a hot-water bath. Preserve its pose, dimensions, clear empty glass body, rim, open mouth, wire clasp and the same detached tilted lid on the right. Add a few small pale-blue transparent water droplets catching light on the OUTSIDE of the empty jar walls and two faint short warm-gray wisps of steam rising just above the mouth. Keep the visual change subtle and legible at 85px icon size. The opening and interior clearly stay empty. Keep the original precise irregular ink-and-watercolour treatment and warm orange rubber seal. No fruit, water in the jar, tools, cloth, new equipment or solid background. Whole tight transparent cutout with original grounding kept minimal.
```
