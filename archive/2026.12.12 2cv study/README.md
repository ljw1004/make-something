# Build a 2CV

[Play locally](http://127.0.0.1:5173/index.html?story=stories/2cv/2cv.md) with `npm run dev` running at the repository root. [Read the manuscript](../../stories/2cv/2cv.md) · [See the cover](../../stories/2cv/assets/cover.webp) · [Watch the road test](../../stories/2cv/assets/items/38-road.webp)

What happens to the windscreen wipers at a red light? Start with a piston ring and build an April 1952 French Citroën 2 CV Type A. Along the way the speedometer cable finds a second job, a petrol gauge turns out to be a stick, and you can take the seats out for lunch.

The 375 cc saloon is a representative early car. [Citroën's illustrated catalogue No. 446](https://stardeuche.fr/wp-content/uploads/2011/10/2CV-Parts-1952.pdf) covers several years and the delivery van as well. The [technical notes](technical-accuracy.md) give the selection, plate references, other sources and the limits of each drawing. The [design brief](../../stories/2cv/design-brief.md) sets out what the player should discover. The [French references](references/README.md) trace the words, anecdotes and details of daily use.

## 14 December 2026 · Alternative fits

Six new intermediate views let the mechanic fit the cleaner, doors and lighting in more orders. The tank also accepts the pickup after the filler. The [graphics instructions](graphics/README.md) include the clutch installation loop and separate reading illustrations for the dampers, brace, fuel route and manual wiper drive. The inventory check covers the three independent fittings on each of the door, loom and dashboard benches.

## 12 December 2026 · Web and iOS

The manuscript, active design brief and all 675 game assets moved from the web contributions to [the curated collection](../../stories/2cv/). The game has its own copy of the starting-handle animation so the prototype remains playable separately. The [graphics tools](graphics/README.md) and checks below now use the curated edition. The original patent drawings and their reading guide moved here from the undated archive. They remain local in `references/patents/`, alongside the [research notes](references/README.md).

Build a 2CV follows Settlement and precedes Mission to Mars in both carousels. The iOS packaging script verified the offline catalogue and its artwork. The manuscript URL changed on promotion, so earlier browser progress stays with the old URL. Lint returned no errors or warnings for 38 chapters and 448 recipes. The reading, inventory and 37 chapter handoff checks passed from the archive.

### 12 December 2026 · Door lettering

The sign had a 4.3° tilt on the panel which partly cancelled the slope of the door in Chapter 31. The revised [door](../../stories/2cv/assets/items/31-7.webp) takes its angle from the sill. The registration check now tests the straight letter strokes on both doors and caught the original skew. The 33 joins in Chapters 31 and 37, all 37 handoffs and the 96-frame drive passed. The [design examples](../../stories/2cv/design-examples.png) show the door from both workshop angles.

### 12 December 2026 · Storage assessment

Count each referenced file once, in decimal MB. The original 643 still part drawings totalled 225.9 MB, the 28 animations 220.4 MB and the cover, icon and two backgrounds 3.4 MB. Enumerating distinct result sets separately on each bench gave 276 of 360 results per route. The other 84 stills cost 50.3–56.1 MB, or 5.6–6.3 MB at WebP quality 80. Independent fits can be interleaved without creating any new pictures.

Trials used `cwebp -m 4` on still parts at their original dimensions. Quality 75, 80, 85 and 90 gave 22.0, 26.3, 31.7 and 40.2 MB respectively. Keep the yard and square icon, and use quality 86 for the cover and field background. For motion, decode the full RGBA frames and use libwebp 1.6.0 WebPAnimEncoder with method 3, quality 45, alpha quality 65, kmax 0 and the original timestamps. All 1,880 frames retained their timing and canvas dimensions. Both cable pinions passed the phase check. With quality 85 stills the game came to 95.1 MB including Markdown. The example sheet and brief add 3.8 MB. These are file sizes before app packaging.

A 69.5 MB trial used quality 75 stills and filtered each animation frame at half width and height before restoring the canvas with WebPPictureRescale and encoding at quality 55. Ink hatching was noticeably softer in iPad-scale comparisons. Halving the frame count on the speedometer and wipers would advance the 12-tooth pinion 18° per step at cruising speed, beyond half a tooth. Keep these at full rate. The comparisons used browser rendering, with no physical iPad test.

The [full-rate baseline](graphics/README.md#build-from-the-repository-root) came to 95.14 MB. Its 643 still drawings occupy 31,690,336 bytes, the 28 loops 62,337,078 bytes, the other four images 951,892 bytes and the manuscript 164,854 bytes. Total 95,144,160 bytes. The 675 canvas sizes, the transparency of the stills and every frame duration matched the originals. The projected layouts matched at all four screen sizes. The build, lint, readings, inventory, clearance and registration checks passed across 448 joins and 37 returns. Regenerating the drawings and loops from source reproduced the delivered files byte for byte.

### Selective frame-rate trials

The comparison kept the cycle lengths, camera and pixel dimensions fixed. For Chapters 16, 17 and 21, render 64, 64 and 32 equally spaced poses over 5,280, 5,280 and 2,640 ms respectively. Round cumulative timestamps to milliseconds. This gives 12.1 fps and brings the story to 92.00 MB. Rendering 72 poses over 6,240 ms for Chapter 38 as well gives 11.5 fps there and 89.56 MB overall. The player chose half frame rate for all four. The game uses 110 ms per pose for Chapters 16, 17 and 21 and 130 ms for Chapter 38. The four loops keep their original durations and dimensions. The other 24 loops are unchanged. That brought the 28 animations to 52,757,968 bytes and the playable story to 85,565,050 bytes.

Chapter 31 now uses a still of the loose window partway open. The finished front door keeps its animation. Keep the on-board fan because the starting handle appears only in a discovery and the encyclopedia. The steering demonstrations remain on both benches. This brought the story to 85,338,675 bytes. Registration passed for all 12 door joins and all 37 returns. Chapter 28 loops frames 70 through 109 of the original render, counting from zero. That single turn at 16 km/h takes 1.6 seconds and occupies 762,238 bytes. Chapter 29 retains the start and stop cycle. This brought the 27 animations to 48,963,872 bytes and the playable story to 81,800,499 bytes.

### Gearbox and final drive

Chapter 12 shows the selector operating when the player fits the lever. Chapter 13 shows the car rolling in neutral. The finished illustrations take 544,966 and 3,389,946 bytes respectively. All three gearbox loops use lossless intermediate renders so the stationary surfaces survive that step unchanged.

The original Chapter 11 gear train took 7,436,162 bytes for 144 poses over three input turns and four output turns. A lossless intermediate alone brought it to 4,035,138 bytes. Four evenly spaced paint marks on the shaft and four holes apiece on the large gear and idler now make the input side repeat every quarter turn. One output turn takes 36 frames at 55 ms each and occupies 1,064,960 bytes. The tooth counts, gear ratio, rotational speeds and resolution stayed fixed.

The shared model changed 27 files in Chapters 11, 12, 13, 15 and 25. The Chapter 37 views and Chapter 38 crossing remained byte-identical. Registration checked 77 joins and all 37 returns, including the installation of the transaxle in Chapter 25. Artwork, clearance, layout, inventory, reading and lint checks passed. The 28 animations total 38,420,598 bytes and the playable story measured 71.1 MB.

## A French workshop

[PNG contact sheet](backgrounds/contact.png) · [Interactive gallery](backgrounds/index.html). The game uses [40, Light scuffed yard](../../stories/2cv/assets/yard.webp), for Chapters 1–37. The cover and the separate prototype retain the beech bench.

| Study | Chapter 5 | Car and seats |
| --- | --- | --- |
| Early surfaces | [First ten](backgrounds/comparison.jpg) · [Seyès and three workshop ideas](backgrounds/workshop.jpg) | |
| Earth, brick and grass | [Parts](backgrounds/yard-parts.jpg) | [Car](backgrounds/yard.jpg) |
| Six herringbone colours | [Parts](backgrounds/brick.png) | [Car](backgrounds/brick-car.png) |
| Packed earth and gravel | [Parts](backgrounds/earth.png) | [Car](backgrounds/earth-car.png) |
| Gravel from photographs | [Parts](backgrounds/gravel.png) | [Car](backgrounds/gravel-car.png) |
| Tuileries colour on the worn track | [Parts](backgrounds/limestone.png) | [Car](backgrounds/limestone-car.png) |
| Original track and softened gravel | [Parts](backgrounds/track.png) | [Car](backgrounds/track-car.png) · [Detail](backgrounds/track-detail.png) |
| Original track and newly drawn compacted earth | [Parts](backgrounds/compacted.png) | [Car](backgrounds/compacted-car.png) · [Detail](backgrounds/compacted-detail.png) |
| Wear across a workshop yard | [Parts](backgrounds/courtyard.png) | [Car](backgrounds/courtyard-car.png) · [Detail](backgrounds/courtyard-detail.png) |
| Scuffed yard in two tones | [Parts](backgrounds/light-yard.png) | [Car](backgrounds/light-yard-car.png) · [Detail](backgrounds/light-yard-detail.png) |

Illustrations 27–30 use modern photographs for surface detail. No. 27 studies a detail of Olga Khomitsevich’s [Jardin du Luxembourg](https://commons.wikimedia.org/wiki/File:Chairs_in_Jardin_du_Luxembourg_%285829320696%29.jpg) ([CC BY 2.0](https://creativecommons.org/licenses/by/2.0/)). No. 28 reinterprets a detail of [JLPC’s Tuileries photograph](https://commons.wikimedia.org/wiki/File:Paris_Chaises_jardin_des_Tuileries_2014.jpg) in warmer light ([CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/)). Nos. 29 and 30 take the distribution of loose stone along a worn wheel path from [Saint-Maurice-en-Gourgois](https://www.decathlon-outdoor.com/fr-fr/explore/france/sortie-vtt-a-saint-maurice-en-gourgois-6644aa1085cc4). Nos. 31 and 32 combine the colour of 28 with the wheel path of 30 and soften the gravel on the left.

The whole story uses the three-quarter models, pen work, and colour washes of [La Manivelle](manivelle/README.md). Its [exploded plate](manivelle/plate.jpg) shows the common axis through the guard, fan and air collector. You encounter the starting handle when you fit the fan hub. The separate prototype still lets you assemble the guard and turn the mechanism yourself.

Look for *la jauge à essence*, *le batteur* and *la banquette*. The illustrated encyclopedia has 46 entries. The front suspension shows the steering rack in action, and the painted door shows how the window folds. Try the petrol dipstick, the spring pot and the canvas roof. The instructions and goals are in English. The [egg farmer’s sign](oeufs.png) is an imagined commission painted on the factory grey. The [source notes](technical-accuracy.md#paint-and-registration) distinguish the period evidence from this choice.

## From catalogue to play

1. [Survey](parts0.md) groups 865 kinds of part by working location in 110 groups across 13 areas. A kind can cover several identical pieces. Some entries describe the insides of a unit sold complete.
2. [Hierarchy](parts1.md) places the pieces under their assemblies and estimates their size. The [first cut](parts2.md) keeps 647 candidates. The [selection review](culling-review.md) explains why a tiny pivot or a long spring tie can deserve its own move.
3. [Assembly trees](parts3.md) collect the surviving jobs into 37 benches. The [chapter map](chapter-names.md) follows each reward from the opening goals to its next use.
4. [The story](../../stories/2cv/2cv.md) has 272 supplied parts and 360 portable results. No bench opens with more than nine pieces. Of 448 recipes, a route takes 276. Chapter 38 keeps the same movable car and shows its suspension working on a ploughed field.

## Things to look for

| Try this | Watch for |
|---|---|
| [Build the opposed twin](../../stories/2cv/assets/items/01-8.webp) | Follow both pins at once. When one piston comes towards the crank, where does the other go? |
| [Fit the oil pickup](../../stories/2cv/assets/items/04-3.webp) | Follow the oil from the sump through the strainer. Where do the teeth squeeze it out? |
| [Close the spring pot](../../stories/2cv/assets/items/20-9.webp) | Follow the rod through its coil to the cup. How can a pull squeeze a spring? |
| [Test the spring pots](../../stories/2cv/assets/items/21-7.webp) | Which end of each pot moves towards its mounting when the front wheels rise? |
| [Connect the wipers](../../stories/2cv/assets/items/29-7.webp) | Follow the little brass gear at the end of the cable. What stops when the car stops? |

## Checking the curated edition

Run `node "archive/2026.12.12 2cv study/check-readings.mjs"` to check the [selected entries](check-readings.mjs), picture clues, French quotations and index names. It also rejects links anywhere in the manuscript while allowing local illustrations. The check follows animated art through later views and discovery popups, including the starting handle and the crossing of the field.

Run `node "archive/2026.12.12 2cv study/check-inventory.mjs"` from the repository root. The [inventory check](check-inventory.mjs) compares what stays on the bench after each text-player choice, including alternate orders and repeated parts. It also checks that the wheel left on the bench is named Spare wheel and that all three dashboard fittings remain independent.

[Text playtests](novice-playtests.md) cover both CLI modes and alternative orders. [Graphics sources and commands](graphics/README.md) regenerate the pictures and checks. The [art review](art-review/2026.12.12_13.57.30/report.md) covers the full story. Follow-ups cover the [shared cable and seat straps](art-review/2026.12.12_15.38.57/report.md), [dashboard assembly and low-speed drive](art-review/2026.12.12_16.06.38/report.md) and [return views, motion and inventory](art-review/2026.12.12_16.36.06/report.md).

[Gearbox, steering and cross-chapter continuity review](art-review/2026.12.12_19.10.00/report.md)

### Reading review

All 46 pages are available in every assembly order. Twenty-six include an animation. Each page showed a distinct English heading, the matching illustration and the beginning of its explanation in an isolated rendering of the web reader. At 390 × 844, thirteen pages required scrolling to finish. At 820 × 1180, five did. All 46 pages loaded their illustrations locally and contained no links. These checks used Chromium and the production book styles. They do not establish physical device behaviour.

Independent readers checked the writing against the parts and French sources. The final manuscript retained every picture clue, fit and handoff. Lint reported no errors or warnings. Inventory, registration, clearance, layout and motion checks passed with the [previously documented artwork limits](art-review/2026.12.12_19.10.00/report.md#verification-and-limits).
