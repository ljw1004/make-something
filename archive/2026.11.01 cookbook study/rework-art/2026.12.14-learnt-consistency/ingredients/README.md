# Ingredients and bread pudding · 14 December 2026

Each PNG here is a selected transparent master. The [requests](requests.json) give the exact prompts and reference paths in order. The [brief](../../../../../stories/cookbook/design-brief.md#visual-identity) sets the visual scale. The earlier [sliced bread](../../2026.12.02-bread/README.md) reproduced byte for byte from its master before the first edit. The plain toast trial took its arrangement and grill marks from Herb toast so the player sees the same toast when the herb butter melts.

The [exporter](export.mjs) uses the [existing item framing tool](../../tools/item-framing.mjs) and the original four-to-one scale. It measures the illustration above alpha 16, keeps faint strokes above alpha 3 and adds one display pixel of clear margin. Run from the repository root with Playwright Chromium installed. Append any master names without extensions to export a subset.

```sh
node "archive/2026.11.01 cookbook study/rework-art/2026.12.14-learnt-consistency/ingredients/export.mjs"
```

| Selected master | Visible longest edge at 390 × 844 | Comparison |
|---|---:|---|
| [Plain toast](plain-toast.png) | 101 px | Grilled herb toast |
| [Lemon juice](lemon-juice.png) | 79 px | Smaller jug than apple juice, pale liquid beside a cut lemon |
| [Sliced onions](sliced-onions.png) | 69 px | The onion and the loose slices of cucumber |
| [Prepared roots](prepared-roots.png) | 107 px | The former whole roots, with fresh cut faces before roasting or boiling |
| [Berries](berries.png) | 63 px | Small loose fruit for the two berry toppings |
| [Flour with baking soda](flour-with-baking-soda.png) | 96 px | The striped mixing bowl used for the wet route |
| [Soaked slices](custard-soaked-slices.png), [baked pudding](sliced-bread-pudding.png), [caramel pudding](caramel-sliced-bread-pudding.png) | 117, 117, 118 px | Match the three corresponding dishes made with cubes |

All nine exports retained a transparent margin and came within a quarter display pixel of the intended visible size. The three slices overlap in the same order throughout the pudding sequence. The former whole-root illustration remains a source for this edit and the [cover study](../../../2026.12.13-cover/cooks-pen.md).
