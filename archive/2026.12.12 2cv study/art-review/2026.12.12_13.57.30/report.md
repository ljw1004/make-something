# Seeing where the pieces went

[Compare the fitted drawings](fits.jpg) · [Field animation](../../../../stories/2cv/assets/items/38-road.webp) · [Previous findings](../2026.12.12_12.54.32/report.md) · [Brief](../../../../stories/2cv/design-brief.md) · [Playtests](../../novice-playtests.md#second-independent-round)

The aim was to resolve the earlier review's exceptions while keeping the available orders manageable. The comparison uses the delivered images 03-f, 03-4, 13-2, 13-3, 37-k, 37-q, 37-8 and frame 23 of 38-road on their own grounds. Each cell is twice the reference phone resolution.

## Changes and observations

| Bench | What changed | What the independent reader could see |
|---|---|---|
| 3 | Turn the bench towards the barrel face and magnify the loose head and shim together. | A complete copper ring lies against the head. It becomes a fine edge on the engine. |
| 9 | Bring both plug gaps into view against the dark section. Slow the simultaneous discharge. | Both dark in frame 7, gold in 8–18, dark in 19. |
| 10 | Turn the clutch to look into the opening. Expose the lining, brighten the pressure plate and increase its travel. | The fingers move and a gap opens between the plates. |
| 13 | Open the bushes towards the viewer. Enlarge the cage group. Recut the teeth and rebuild the pinion support. | The pin passes through both small gears. Its upper end is visible in the open bush. |
| 16, 19 | Separate the rack and pinion finishes. Give each damper its own close view and support the can on a bracket. | The steering joints, can and pivot fittings read on the assembled axle. |
| 22 | Enlarge the wheel group, give the valve core a stepped tip and show the valve emerging from the fitted rim. | The brass insert reads in either order. The three wheel nuts remain tiny points at chassis scale. |
| 25 | Install the complete Chapter 10 engine facing forwards, with its clutch against the graphite ring. Reposition the shafts, cable, pedals and brake runs. | The release assembly and pedals can be followed onto the chassis. The air cleaner and ignition are present over the engine. |
| 33–37 | Draw the glass over a second view through the opening, keep the mirror and visor on the upper rail, lengthen the blades and separate the two electrical returns. | The battery and red branches identify the wiring fit. The horn is partly hidden behind the air cleaner. The wipers are the clearest sign of the dashboard from outside. |
| 38 | Keep the same car, projection and scale after adjusting the preceding bench. Explain the load on the second spring. | The final frame sequence uses the same doors, canvas, lettering and plate whichever part went on last. |

A reviewer independent of the model edits inspected the delivered files at quarter size, including motion samples, wiring, spare wheel and all three endings. The author checked the later carrier alternatives and the adjusted loose returns separately. This was informed inspection under the [icon workflow](../../../../docs/icon-guide.md), with no human recognition score.

## Bounded choices

- In 33 the mirror and visor can go on as soon as the glass is in, before or after the vent. The rear wings still finish the shell.
- In 34 the bumper and wings can meet the carrier in either order. Once they are on, either the bonnet or headlamp bar can go on first. Two additional views serve both choices.
- In 35 the panel and the main circuit are separate rewards. The panel fits on the shelf in 36. The loom goes into the car in 37, including the starter, battery and rear lamp.
- In 37 lower the body onto the chassis, route the wiring before connecting the dashboard and stow the spare at any of those open-cabin stages. The seats bring the choices back together. The final nose, doors and roof have six possible orders sharing eight car states. The chapter has 23 views in total including nine opening items, the same count as before. Across the manuscript, the item count rose from 638 to 642.

## Checks and limits

- [Clearance](../../graphics/clearance.py) checked 3,040 positions across five pairs of bevel gears. The former tooth meshes intersected. Face gaps now range from 0.078 to 0.161 model units inside the differential and 0.090 to 0.218 between crown and pinion. Advancing either flank by 6% of a pitch produces contact at every sampled phase of the first pitch. Both ends of the pin reach their bushes. The twelve balls fit between the races. The bearing ends one unit before the back of the pinion. These results concern the [drawn section](../../technical-accuracy.md#differential-section-in-model-units). They cannot establish a production fit under load.
- [Registration](../../graphics/registration.py) now compares the previous engine directly to its return and both electrical outputs to their respective returns. It checks all nine opening models of 37, the deployed devices and wire count, repeats, retained parts, the final camera and the neutral road model. Shortened wire runs and hidden fasteners remain schematic. A wire count alone cannot verify electrical operation.
- [Layout](../../graphics/layout.mjs) uses the game's placement functions at 390 × 844, 768 × 1024, 820 × 1180 and 1032 × 1376. All 148 projected checkpoint openings fit. Sampled first joins and all orders of 37 retained a clear 44-point pickup square and stayed above the estimated goals. The largest post-fit coverage in 37 was 41% of the spare's rectangle. The pivot pin and silencer got extra transparent room. The finished car spans 293 points on the reference phone. The larger field canvas adds ground around the same car. These projections assume the second ingredient receives the first, an estimated stacking order, no safe insets and typical label heights. Finger comfort, reverse drags and real device placement remain untested.
- The [CLI readings](../../novice-playtests.md#second-independent-round) prompted changes to shared clues and ordering. Lint reports zero errors and warnings for 38 chapters and 465 recipes. A route takes 279 moves.
- The [file review](../../graphics/review.py) covered 680 bench views including 38 returns, plus the cover, badge, field and moving car. It read 1,000 bench frames and 96 road frames. The half-transparent windscreen triggers the opaque-island flag because its white reflections are more opaque than the continuous pane beneath. The Chapter 5 fan hub retains its small fitted diameter to match the fan. The smallest measured changes are the pivot pin at 85 reference pixels and the wheel nuts at 111. The 111 declared mesh-count exceptions remain subject to visual review.
