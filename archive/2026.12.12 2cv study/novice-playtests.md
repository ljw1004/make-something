# Newcomer clues and text playtests

I knew the intended recipes. I used the [text player](../../docs/story-authoring.md#check-and-preview-a-draft) to look for confusing names, descriptions that give away too much and discoveries that arrive before their evidence. These scripted and manual probes give no independent novice scores.

From the repository root, try a menu opening and a named opening. Change the chapter number to inspect another bench.

```sh
node src/playtest/cli.ts --fast stories/2cv/2cv.md --chapter 20
node src/playtest/cli.ts --detailed stories/2cv/2cv.md --chapter 1
npm run lint -- stories/2cv/2cv.md --details
npm run analyze -- stories/2cv/2cv.md
```

## What changed

- **Pistons.** The word “with” in the first crank name competed with the detailed command separator. The shaft now arrives as “Crank and captive rods”. Its next two names count the pistons. Replayed the opening four joins with unquoted names.
- **Suspension.** The pull and squeeze explanation came up while the two cups were still on separate rods. It now waits for the open pot with both springs in view. Replayed the rear-first order to check the reveal.
- **Rain.** The stoplight discovery belongs to fitting the hand knob. The cable and dial return later, when the player can see the speed change. The completed mechanism can move without a popup over the blades.

## Earlier author checks

On each of the 37 benches, start from the chapter checkpoint. Choose the first offered fast move. Start again in detailed mode and name the last available opening pair in manuscript order. All 74 sessions gave picture text and accepted the opening move.

In a fresh detailed session on each bench, pursue the two opening goals in reverse order, preferring the later recipe for a shared result and building the second operand first. All 166 requested joins produced a result. These probes cover branching and the vocabulary at handoffs. They use known legal pairs and cannot measure how easily a player discovers them.

Detailed lint returned zero errors and zero warnings. The [study overview](README.md) gives the route and inventory counts.

## Independent readings

Three agents worked through the early, middle and late benches in fast and detailed text play. They looked for plausible rejected pairs, what the names and picture clues let them infer, and a reason to care about the result. The detailed passes followed exposure to the fast menus. Their estimates of worthwhile decisions and enjoyment were uneven. Several mechanical connections were more interesting than the repetitive fits that preceded them. The early and middle readers rated the hook medium. Their approximate counts follow. The middle and last readers reported about 41 meaningful decisions in 106 detailed attempts and 40 in 96 respectively. The last reader gave no comparable Worthwhile score.

| Draft passage | Fast Worthwhile | Detailed Worthwhile | Detailed Fun |
|---|---|---|---|
| 1–13 | 76/101 | 75/110 | 42/110 |
| 14–26 | 69/96 | 69/106 | Unscored |

These estimates come from different numbers of benches and decisions. There is no controlled before and after score.

A separate fast reader followed the whole draft with opposite menu preferences. Both runs encountered 19 discoveries across 18 chapters. The reader wanted more help with the pressure relief valve, differential, starter and the relationship between the dial, wipers and final drive. The revised explanations connect these to what the car does. A further detailed reading sampled Chapters 6, 7, 20, 24, 33 and 36–38. It identified the rejected roof immediately after fitting the seats. The revised Chapter 37 accepts that move. In detailed mode quote names containing the separator, for example `combine "Dashboard with heater" with Car with spare wheel`. The author replayed that order through the immediate roof fit.

In the last chapter the text interface reports the existing car and no outstanding goals. The chapter still declares that car as its one goal. The [review](art-review/2026.12.12_12.54.32/report.md) distinguishes these command-line observations from the artwork checks. Human recognition, unaided learning and touch use remain unmeasured.

## Second independent round

Three fresh readers used the CLI alone, in detailed mode before seeing the fast menu. Each followed one part of the story. The [evaluation guide](../../docs/fun-and-evaluation.md) distinguishes the two modes. These are the readers' own counts of credited actions over attempts. The detailed denominators include useful failed guesses. Some readers grouped anticipated commands or advanced forced fast choices automatically.

| Passage | Detailed Worthwhile | Detailed Fun | Fast Worthwhile | Detailed hook |
|---|---|---|---|---|
| 1–13 | 88/112 | 70/112 | 61/101 | High |
| 14–26 | 83/100 | 61/100 | 74/96 | High at the steering, damper and platform benches |
| 27–38 | 75/96 | 47/96 | 58/83 | High through the build |

Readers could explain why the two side gears turn oppositely with the cage held still, how the spring cup turns a pull into compression and why the wipers need a hand knob. The early reader still wanted to know where relieved oil goes. The middle reader wanted to trace the clutch pedal back to the pressure plate and the front wheel's effect on the rear spring. The last reader understood the heater duct but was surprised that the whole electrical system became a small switch panel. The roof, doors and nose sometimes rejected plausible fits after seating. The fast readers had already seen much of the machinery. The order of modes and the chapters changed since the [earlier reading](#independent-readings), so score differences cannot establish a gain in learning.

Another reviewer compared the 70 shared results in Chapters 1–32 with each of their 147 incoming routes. In 7 the narrow nozzle disappeared from the clue when installed after the butterfly. In 25 installing the pedals last described only the parking cables. Revised 52 shared clues, the shim description and five optional explanations. The final drive text follows the front arm's effect on the other spring.

A fresh detailed retest of 33–37 after separating the two electrical jobs accepted every attempted fit in 36 and 37. This reader fitted the spare, wiring, dashboard, seats, roof, doors and nose in that order. The reader initially tried joining the switch panel to the loom and the bumper to the bare carrier. Clarified where to set the switch panel aside. Added the direct bumper fit and a headlamps-first route. Replayed the bumper, wing and lamp sequence in the CLI. The rear wings still wait until the windscreen work is done. The opening names that workshop sequence. See the [art review](art-review/2026.12.12_13.57.30/report.md) for the physical and layout checks.
