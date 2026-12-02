# 2 December 2026 — Cooking From Scratch

The finished cookbook is a clean, closed portrait hardback. The [Chapter 38 cover](../../../../stories/cookbook/assets/rework/items/cooking-from-scratch.png) combines the preserving page illustration from the [Orchard study](orchard-cover.png) with the centred title from the Supper study. The artwork runs to the top and bottom edges and wraps around the spine.

## Cover design

Crop the [binding master](fresh-binding-master.png) to `68, 17, 1012, 1336` in left, top, width, height order and size its visible silhouette to 1168 × 1344 on a 1176 × 1352 canvas with 4px of padding. Fill the silhouette with sage `#a6ab8e` and retain the ivory page edges. The wrapped front face and spine together occupy approximately `4, 4, 1133.38, 1284.65` on that canvas, with a narrow fold shadow at the original hinge. Fill the centre with the preserving painting's quiet strip from source rows 235 through 1169. Scale the top and bottom strips uniformly to the full printed width and fade the joins into the centre. Place the title on the centreline of the front board and centre its visible letterforms vertically in the open field.

| Direction | Page painting | Top and bottom source strips | Title |
|---|---|---|---|
| Supper | [Celebration cakes page](../../../../stories/cookbook/assets/cooks-pen/backgrounds/a-supper-built-from-pages.webp) | 218px and 365px | Centred Baskerville, 156px and 146px, colour `#30352a`. Baselines at 40.5% and 52.5% of the face height. |
| Orchard | [Preserving page painting](../../page-composition/images/fruit-kept-for-another-day.png) | 218px and 445px | Avenir Next semibold, 145px and 120px, colour `#294238`. Left edge at 10% of the face width and baselines at 39.5% and 51.5% of the height. |
| Installed cover | Preserving page painting | 218px and 445px | Centred bold Baskerville, 148px and 138px, with 2.4px strokes. Vertical glyph midpoint at y = 464px and baselines at approximately 443px and 583px. Multiply olive ink `#424b38` over the paper at 94% opacity. |

At the lower-left binding, match the page block’s depth angle by moving the spine half a pixel to the right for each pixel down from cover row 1288. Fade the change across the page edge from x = 96px through x = 260px.

## Closing room

The [closing background](../../../../stories/cookbook/assets/rework/backgrounds/dinner-ending.webp) uses the [dining room](../../../../stories/cookbook/assets/rework/backgrounds/dining-room.webp) at 780 × 1688. Stack the [table base](../../../../stories/cookbook/assets/rework/compounds/dining-table.png) and the seven servings from the default completed dinner, including the vanilla sandwich cake, in the manuscript’s slot order. Composite them into `149.28, 413.896, 600, 580` in left, top, width, height order. This matches Dinner’s authored centre and reference scale. The filled table item remains on the Dinner page with the player’s chosen cake. Export the closing room with `cwebp -q 94 -m 6`.

## Binding generation

The built-in imagegen tool produced the template in transparent-background mode from the [earlier portrait study](portrait-binding-reference.png) and [Cookbook bowl icon](../../../../stories/cookbook/icon.png). The page artwork covers the template's front board and spine in the installed illustration.

```text
Replace the physical binding in the first image with a beautiful brand-new, just-finished book. It is the same closed PORTRAIT cookbook, with a front cover distinctly taller than wide (about 5:6 width to height), viewed almost straight-on and slightly from above. All four corners are crisp, immaculate and fully covered in rich even deep blue-green bookcloth. A neat narrow hinge and spine at left, newly aligned unmarked clean pale ivory pages visible down the right and along the bottom. INTACT SATURATED BOOKCLOTH ALL THE WAY TO EVERY OUTER EDGE. Fine subtle fresh woven linen texture only. Remove every scratch, scuff, fade, stain, worn corner, frayed edge, old-paper colour, abrasion and exposed board. Reprint the exact large fresh warm-ivory classic serif title on two lines, 'Cooking' and 'From Scratch'. Keep the bowl of dough, wooden spoon, and loaf below the title as a printed ink-and-watercolour picture in the game's lively hand-drawn style. Its warmth comes from the illustration and rich clean blue-green cloth. A delicate perfectly intact ivory double rule can frame the cover. The second reference is for the printed bowl illustration only. A new carefully bound object one might have just made, with the craft of the cover distinct from an antique: bright paper edges, firm squared cover boards, flawless printing, consistent color. The whole book is the only subject, with genuine alpha transparency outside its silhouette, a little clear margin, and no backdrop or detached object.
```
