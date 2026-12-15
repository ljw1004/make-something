# Cookbook page revisions · 14 December 2026

The [Cookbook brief](../../../../../stories/cookbook/design-brief.md) governs these pages. The two selected 853 × 1844 paintings are [Trifle](jam-spirals-and-trifle.png) and [Muffins and soda bread](soda-bread-and-fruit-muffins.png). The [imagegen requests](requests.json) record the exact prompts and ordered inputs. The first input for each edit is the [approved page painting](../../../page-composition/README.md). The other inputs show the food at inventory scale.

The trifle page shows a thin sponge sheet and cut cubes where the roll had been. The opaque bowl leaves both orders of fruit and custard plausible. The muffin tops show small pieces of apple with red peel. The original filename of each page and its upper ornament remain in place.

## Rebuild

Run from the repository root with Playwright Chromium and `cwebp` installed. To render just one page, append its filename stem to the Node command.

```sh
output=$(mktemp -d runs/cookbook-pages.XXXXXXXX)
node "archive/2026.11.01 cookbook study/rework-art/2026.12.14-learnt-consistency/pages/export.mjs" "$output"
for page in "$output"/*.webp; do
  cmp "$page" "stories/cookbook/assets/cooks-pen/backgrounds/$(basename "$page")"
done
```

The [exporter](export.mjs) places the new lower spread over the existing [finished page PNG](../../../pencil-stations/production/README.md) with the original [page frame](../../../page-composition/tools/page-frame.mjs). The registered offset of 55 in the 390 × 844 view puts the lower fade at y = 635–675. Chromium renders a 780 × 1688 PNG. WebP export uses quality 94 and method 6.

The [original builder](../../../pencil-stations/production/tools/build.mjs) first reproduced both earlier runtime files byte for byte. The two revised PNGs matched the previous pages pixel for pixel above row 1270, including the pencil oven and its whole receiving area. Lossy WebP encoding slightly changes colours throughout. Inspection at 390 × 844 confirmed the revised lower subjects and the unchanged oven position. Shorter panes may crop these illustrations.
