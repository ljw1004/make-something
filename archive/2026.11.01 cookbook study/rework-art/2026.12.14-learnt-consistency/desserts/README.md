# Dessert choices · 14 December 2026

The [Cookbook brief](../../../../../stories/cookbook/design-brief.md) sets the Cook’s Pen style and the scale of ingredients, vessels and fitted servings. The seven PNGs beside this file are transparent masters from the built-in image generator. [Requests](requests.json) records each exact prompt and its reference images in order, with paths relative to the repository root.

| Preparation | Selected masters |
|---|---|
| Trifle with compote added first | [Sponge with apples](fruit-first-sponge.png), [custard over apples](fruit-first-trifle-layers.png), [whipped cream over custard](fruit-first-trifle.png) |
| Chocolate glaze over ganache-filled cake | [Loose cake](glazed-chocolate-cake.png) and [plated cake for Dinner](plated-glazed-chocolate-cake.png) |
| Fresh raspberries and blueberries | [Two meringue nests](berry-meringue-nests.png) and [fruit sundae](fruit-sundae.png) |

## Reproduction

From the repository root with the project’s Playwright Chromium installed, run the [exporter](export.mjs).

```sh
node "archive/2026.11.01 cookbook study/rework-art/2026.12.14-learnt-consistency/desserts/export.mjs"
```

An optional list of master names without extensions selects individual loose items. Use `dinner` to render the fitted plate. The six loose illustrations use the [rework framing tool](../../tools/item-framing.mjs) with the corresponding original sizes from the [Cook’s Pen manifest](../../../cookbook/production/item-manifest.json). At the reference viewport, the intended longest visible edge is 96 px for the pair of nests and 112 px for each other loose item. The exporter uses the [original slot](../../serving-registration.json) and the [serving method](../../tools/build-serving.mjs) to fit the plate into the same 78 × 65 rectangle at (204, 67) on the 300 × 290 table, bottom aligned. All exports use four image pixels per display pixel.

## Checks

Checked the glazed cake beside the white finish first, then both trifle sequences, the berry alternatives and the plated cake at reference size. Each trifle shows the selected order through its glass after the cream is added. The berry toppings stay distinct from the apple and chocolate versions. The longest visible edges at alpha above 16 were within 0.25 display pixel of the intended sizes. The two plated cakes have identical left, right and bottom bounds. Their tops differ by one intrinsic pixel. Checked the glazed cake alone, with other dishes and with the vanilla cake too. All seven exports reproduced byte for byte. These were informed illustration checks using the runtime images.
