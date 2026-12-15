# Build a Bullet

Archived on 12 December 2026. [Play the story](http://127.0.0.1:5173/index.html?story=contrib/mechanic-enfield/enfield.md) with the local development server running. [Compare the finished bike with two full-size 350 photographs](art-review/2026.12.12_18.09.00/index.html) · [Review and limits](review.md) · [Historical sources and selected pages from 1914](references/README.md) · [Artwork by chapter](preview.html) · [Metal finishes](art-review/2026.12.12_15.31.00/report.md) · [Ten background studies](art-review/2026.12.12_12.16.00/index.html) · [Opening bench preview](art-review/2026.12.12_09.19.22/bench.html) · [Manuscript](../../contrib/mechanic-enfield/enfield.md) · [Three moments of play](../../contrib/mechanic-enfield/design-examples.png) · [Design brief](../../contrib/mechanic-enfield/design-brief.md) · [Opening plate](../../contrib/mechanic-enfield/assets/cover.png) · [Primary drive](../../contrib/mechanic-enfield/assets/items/chain-animated.webp) · [Front brake](../../contrib/mechanic-enfield/assets/items/frontbrake-animated.webp) · [Running cutaway](../../contrib/mechanic-enfield/assets/items/running-animated.webp)

A single shove on the piston has to last two turns of the crank. Build the flywheels that carry it through, follow the movement up to the rockers and take it out through two chains to the back wheel. In the final cutaway you can watch both wheels turn as the black and gold Bullet rides along.

![The completed Royal Enfield Bullet](../../contrib/mechanic-enfield/assets/items/bullet.webp)

Double-click a part with a book symbol to read its entry. The [illustrated encyclopedia](review.md#illustrated-readings) includes all nine animations. The [1914 drawings](references/page-1914-selections.pdf) show how an earlier Royal Enfield circulated its oil and changed gear.

## From the parts counter to the bench

1. [Service inventory](parts0.md) indexes the Standard column of Royal Enfield’s combined retired-model catalogue by factory group, PDF page and available stock numbers. See [source scope and model choice](technical-accuracy.md) before using a number.
2. [Full hierarchy](parts1.md) puts the entries under six systems and records the job of each assembly. [Shortlist](parts2.md) removes routine hardware, packages and obvious variants.
3. [Selection and scale](culling-review.md) explains what survived. [The build tree](parts3.md) places every supplied piece on one route to the finished motorcycle. The [chapter review](chapter-names.md) covers the names, introductions and alternate orders.
4. [Text trials](playtests.md) cover the author’s probes, fresh players in both modes and the follow-up trials. [Workshop artwork](graphics/README.md) includes the reusable drawings, motion and checks. The [current review](review.md) covers the rebuilt model. See the earlier [wheel, cover and motion review](art-review/2026.12.12_10.56.00/report.md), [complete 3D review](art-review/2026.12.12_10.27.00/report.md), [opening trial](art-review/2026.12.12_09.19.22/report.md) and the [earlier section review](art-review/2026.12.11_23.35.07/report.md) for scope and remaining limitations.

## Update on 14 December 2026

The [learnt-consistency work](../../projects/learnt-consistency/enfield-learnt-consistency.md) adds ten intermediate views and 21 combinations. The updated [Blender sources](graphics/README.md) and [representative build tree](parts3.md) follow the current manuscript. The comparison below records the original study.

## Size of the build

| Measure | [MGB](../../archive/2026.12.12%20MGB%20study/README.md) | Bullet |
|---|---:|---:|
| Assembly chapters | 37 | 22 |
| Animated finale | 1 | 1 |
| Supplied pieces on the benches | 283 | 111 |
| Results including alternate intermediate states | 321 | 156 |
| Available combinations | 349 | 221 |
| Combinations on one route | 302 | 110 |
| Largest opening board | 9 | 9 |

The final cutaway repeats the goal from chapter 22 so the same movable motorcycle starts running where the player left it. The shorter build gives the two wheels different jobs. In front, lace a wheel that can transmit braking torque. At the back, discover why the sprocket can stay behind when the wheel comes off.

Run `npm run dev` from the repository root for the local link.
