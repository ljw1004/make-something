# 2 December 2026 — Bread preparation artwork

The Cook’s Pen illustrations follow the whole loaf through slicing and cubing. The plain slices share their canvas, pose and overlap with Bread and butter. The fresh cubes show pale cut faces and some original crust. The croutons show toasted faces.

All three masters were made with the built-in imagegen tool in transparent-background mode. The table links the inputs in prompt order, the selected master and its runtime export. Export with `sips -Z 448` for the loaf, `sips -z 283 426` for the slices and `sips -Z 284` for the cubes.

| Illustration | References | Master | Runtime export |
|---|---|---|---|
| Whole loaf | [Loaf with slice](loaf-with-slice-reference.png) | [Whole loaf](whole-loaf-master.png) | [Bread](../../../../stories/cookbook/assets/cooks-pen/items/bread.png) |
| Plain slices | [Bread and butter](../../../../stories/cookbook/assets/rework/items/bread-and-butter.png), [earlier butter-pat icon](../../../../stories/cookbook/assets/cooks-pen/items/bread-and-butter.png) | [Plain slices](sliced-bread-master.png) | [Sliced bread](../../../../stories/cookbook/assets/rework/items/sliced-bread.png) |
| Fresh cubes | [Sliced bread](../../../../stories/cookbook/assets/rework/items/sliced-bread.png), [croutons](../../../../stories/cookbook/assets/cooks-pen/items/croutons.png) | [Fresh cubes](bread-cubes-master.png) | [Bread cubes](../../../../stories/cookbook/assets/rework/items/bread-cubes.png) |

## Generation prompts

### Whole loaf

```text
Edit the supplied Cook’s Pen game icon into one whole, unsliced rustic oval loaf. Remove the detached slice in the foreground and reconstruct only the small section of continuous golden-brown crust and the loaf base that it hid. Preserve the original loaf’s diagonal pose, cues of scale, length, warm wash, highlights, and irregular fine brown pen contours and the scoring pattern across the top. Draw the lower right as a natural intact crust, with no exposed crumb, cut face, loose pieces, knife, butter, plate, or decoration. Isolated cutout with transparent surrounding pixels and no ground shadow. Fill the frame with the complete loaf and leave a small even margin to permit trimming.
```

### Plain slices

```text
Edit the first supplied image (the current buttered bread game icon) to create the exact same two bread slices before buttering. Replace only the thick yellow butter on both slice faces with natural pale warm-beige open bread crumb, with irregular holes and a fine irregular brown pen-and-wash texture consistent with the exposed edges. The second supplied image is an earlier illustration of essentially the same bread and a supporting reference for the open crumb texture only. Use the FIRST image as the geometric master. Retain its front and back slices’ exact silhouette, orientation, proportions, overlap, crusts, relative positions, and camera. The front slice runs upper left to lower right and partially covers the rear slice, which is offset above and to its right. This is a precisely paired before-and-after for a game icon. The edges, outlines and crust should look identical when overlaid, with changes on the pale interior areas only. No butter on either slice. Keep the entire existing arrangement on a genuinely transparent background, no extra marks, objects, or shadow.
```

### Fresh cubes

```text
Make a transparent Cook’s Pen game icon of a small group of six fresh bread cubes, cut with a chef’s knife from the two slices in the first reference. Preserve the pale warm ivory crumb, irregular air pockets, and golden-brown rustic crust of those slices. Show straight cut edges and approximately square, softly irregular blocks, with crust on an outside face of only some pieces. Every other cut face is pale, porous fresh crumb. Use the second reference only for the compact arrangement of small cubed pieces and the crisp pen-and-wash handling. Avoid its overall toasted orange colour. No intact slice, butter, utensils, bowl, surface or decoration. Whole cutout with a small trimming margin and genuinely transparent surrounding pixels. The cubes should read clearly as bread at a small game-icon scale.
```
