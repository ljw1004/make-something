# Mission to Mars artwork · 14 December 2026

The [active brief](../../../../stories/mars/design-brief.md) governs the visual sequence. The [requests](requests.json) record the four donor paintings and their ordered references. Use the runtime references at commit `756e79f7a254b3dfdcf201cb1435c24c80bc0ecc` for the versions before this pass.

From the repository root, run the [exporter](export.py) to rebuild the seven runtime PNGs. To select just one family, append `--item` with `regolith`, `petals`, `cell`, `garden` or `rack`.

```sh
uv run "archive/2026.11.01 mars study/production/2026.12.14-learnt-consistency/export.py"
```

- [Fresh regolith](iron-bearing-regolith.png) and [folded petals](reflector-petals.png) fit the original loose-item canvases. The open reflector already shows the empty ring in the correct place for the receiver.
- The [cell source](../live-feedback/fuel/cell-sprites.png) reproduces the original body. Only the lead, plug and two removable caps come from [the new donor](water-cell-fittings.png). The lead passes behind the vessel. The unchanged right outlet covers the last cap on the second fill. Its pixels are slightly translucent, so the exporter checks that the result differs by at most four channel levels from an uncapped spout under that same overlay.
- The [remote core](remote-ice-core.png) fits the original 368 × 71 profile, compressing the longer donor horizontally to keep both foil ends. The [compact rack method](../live-feedback/compact-sample-rack/export.py) puts the sample behind the original retaining strap and leaves the other slot independent.
- The uncovered net uses the same mesh and cords as the [covered beds](../../../../stories/mars/assets/live-feedback/garden/storm-covered-crops.png). The [existing traces](../live-feedback/garden/geometry.json) locate the cords. A local contrast mask restricted to the net tops separates the threads from the pale fabric. Darkening those threads restores their visibility against foliage. The canopy canvas, mounting points and finished picture stay fixed.

Narrow composites showed the three cell states, all four rack occupancies, furnace assembly and both cover states. An independent reader picked out the openings, seated receiver and striped package but could not identify the samples by shape alone. The first net extraction lost contrast against the leaves. A second reader saw the strengthened grid but found some ties close to the plumbing ambiguous. The final adjustment softened the black threads to brown. The chapter opening identifies the saved cargo net. These are picture checks, without live touch testing.
