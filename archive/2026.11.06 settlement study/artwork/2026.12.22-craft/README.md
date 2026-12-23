# Settlement craft illustrations

The [design brief](../../../../stories/settlement/design-brief.md) describes their use. The [tile request](request.json) records the exact imagegen input. The [selected transparent master](glazed-tiles-master.png) uses the clay tile as the shape reference and the tiled table and mosaic fragments as colour references. Those three inputs remain in the [icon directory](../../../../stories/settlement/assets/icons/).

Run the [exporter](export.mjs) from the repository root with the installed Node dependencies.

```sh
node 'archive/2026.11.06 settlement study/artwork/2026.12.22-craft/export.mjs'
```

The exporter sizes the tiles to 288 × 224. It registers the existing loaf and two bowls on separate 576 × 480 layers above the existing four-tile table. The meal uses the same drawings for loose ingredients and fitted dishes. A separate 288 × 224 assembly puts the loose lens on drawing paper while the plant is still needed. These exports use Settlement’s minimum alpha of 1 for the full pickup rectangle.

The reference-phone review covered all eight table states and both paper preparations. CLI checks covered the two pottery orders, both mosaic materials, all six serving orders, the fresh and pressed leaf routes, and the meeting of the two drawing preparations. The size comparisons used staged positions.
