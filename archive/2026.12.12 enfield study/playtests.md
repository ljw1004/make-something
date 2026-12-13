# Text trials

## Exterior fittings · 12 December 2026

Run `npm run play -- --detailed contrib/mechanic-enfield/enfield.md --chapter 19`. Start the second trial at chapter 20. In each trial, finish the saddle after the engine covers, mount the power unit, join the rear chain and fit the guard.

| Start | Covers | Installation | Final assembly |
|---|---|---|---|
| Toolbox, then tank | Rocker, primary | Air cleaner, ignition, battery, carburettor, exhaust | Footrests, toolbox, tank, saddle |
| Chapter 20 | Primary, rocker | Exhaust, carburettor, ignition, air cleaner, battery | Saddle, tank, toolbox, footrests |

Both routes reached the running view with the Bullet still listed under Items. The [graphics checks](graphics/verify.py) also trace every ordering of each group through the authored recipes. The earlier trials below describe their respective drafts.

## Revised build · 12 December 2026

The human player described the combinations as fluid and fun. An unfamiliar tray is an invitation to try things. The practical question is whether the game accepts a sensible order when the player tries it.

All play was through the command-line text interface. In [detailed play](../../docs/ux.md#detailed-play) the first object matters. A player might choose the mainshaft because it belongs in the gearbox. The game can show that the sliding gear fits first and make that fit. This is the same useful feedback as highlighting a destination when the player picks up a part. Choosing the mainshaft for a reason is a success. The destination can be a discovery.

| Trial | Players | Worthwhile actions | Meaningful decisions in detailed play | High / medium interest |
|---|---:|---:|---:|---:|
| [All 22 assembly chapters, fast](playtests/2026.12.12_14.05.57/report.md) | 66 | 257 of 318 | — | 65 / 1 |
| [All 22 assembly chapters, detailed](playtests/2026.12.12_14.05.58/report.md) | 66 | 281 of 330 | 143 of 330 | 65 / 1 |
| [Drive, brakes, wheel and installation, fast](playtests/2026.12.12_14.22.05/report.md) | 15 | 60 of 72 | — | 14 / 1 |
| [Same five chapters, detailed](playtests/2026.12.12_14.22.06/report.md) | 15 | 57 of 72 | 26 of 72 | 15 / 0 |
| [Alternative checklists, fast](playtests/2026.12.12_14.29.38/report.md) | 24 | 90 of 123 | — | 24 / 0 |
| [Alternative checklists, detailed](playtests/2026.12.12_14.29.39/report.md) | 24 | 98 of 124 | 44 of 124 | 24 / 0 |

### What changed after the trials

- In the full detailed trial, players chose an object with nothing to fit on 12 occasions, down from 37 in the earlier draft. The 16 occasions when a player chose a usable part and got compatibility feedback are separate. None counts as a rejection.
- All three detailed players in chapter 13 first tried a spoke against a loose hub. In the follow-up, the short opening placed the hub inside the rim and all three got to lacing without that detour. The head now offers a choice of valves before the springs.
- The checklist experiment gave the gearbox players the gear and fork in sequence. The graders credited zero meaningful decisions across 18 actions, compared with five in the earlier 18. Keep the single goal of getting both shafts into the box. Leave room to discover the rest. The extra prompts in chapters 1, 2, 4 and 14 were also set aside.
- Players tried the stand early and the handlebar before the lamp. The final artwork and recipes support both. The stand can go on at three stages and the controls in all six orders. The [review](review.md) covers those additional combinations. They came after the text trials.

Three fresh AI players tried each chapter per mode. All 210 new sessions passed replay checks without protocol issues. The full trial used story hash prefix `5bf6f961e493`. The five-chapter follow-up used `937881b58e52` for chapters 11–13, 21 and 22 from a temporary manuscript. The checklist experiment used `3627dd6daf0e` for chapters 1–4, 9, 14, 16 and 17. All used runtime `233892f3a7bf` and guidance `06f6eeee52fd`. These are comparisons between drafts. The linked reports retain the original judgments, with one arithmetic correction to the full detailed chapter 14 table. No score measures the final illustrated game or a human player’s enjoyment.

## Earlier baseline · 12 December 2026

**The earlier draft sometimes named a pair before the game accepted it.** In seven chapters all three detailed players independently tried the same rejected fit. Chapters 12 and 13 each had two such fits. These nine combinations account for 27 of the 37 explicit rejections. A player can understand the parts perfectly and still miss the order the story requires.

| Chapter | What all three tried | What to check next |
|---|---|---|
| [1](playtests/2026.12.12_13.01.52/chapter1_report.md) | Pin through the connecting rod | The pin fits the small eye, but the rod has to be inside the piston first. Show the three holes lining up. |
| [12](playtests/2026.12.12_13.01.52/chapter12_report.md) | Shoes on the brake plate, link rod on the plate | Make the cam seats visible before asking for the arms and rod. |
| [13](playtests/2026.12.12_13.01.52/chapter13_report.md) | Spoke on the loose hub, brake straight into the hub | Keep the rim-first staging. Show where the hub sits and why the brake waits until after lacing. |
| [18](playtests/2026.12.12_13.01.52/chapter18_report.md) | Handlebars on the fork | The steering bearing and guard come first. Give the frame an earlier milestone. |
| [19](playtests/2026.12.12_13.01.52/chapter19_report.md) | Badge on the tank | The only goal names the badge. Either allow the badge or show the cap and tap as the earlier job. |
| [21](playtests/2026.12.12_13.01.52/chapter21_report.md) | Exhaust after fitting the chain | The battery goes on first. Inspecting the chassis can install it automatically and leave the order unexplained. |
| [22](playtests/2026.12.12_13.01.52/chapter22_report.md) | Tank on the chassis | The opening explains the tank recess. Nobody could explain why the toolbox had to precede the tank. |

### What the players took away

All three detailed players used the different eyes on the rod to place the bush and the different teeth on the clutch plates to find the mating parts. Keep both distinctions. The clutch reading still left them wondering which surfaces rub. All three traced the rear chain in chapter 21. The original picture missed the connection. See the [revised drive](review.md#what-is-actually-connected).

Fast players found least value in the rear wheel (7 worthwhile actions in 18), gearbox (10 in 18) and oil circulation (9 in 15). They had laced a wheel already. The fresh question was how the sprocket pushes against the rubber. They could locate both gearbox controls but could not see what the heel lever moved. None could follow the oil back to its starting point. In detailed play the tank was weakest (7 in 13). The tap and gravity made sense once players got past the badge.

### Baseline results

| Study draft | Fresh players | Worthwhile actions | Meaningful decisions (Fun) | Desire to continue (Hook) |
|---|---:|---:|---:|---|
| [Fast](playtests/2026.12.12_13.01.51/report.md) | 66 | 233 of 318 | Unmeasured | 62 high, 4 medium |
| [Detailed](playtests/2026.12.12_13.01.52/report.md) | 66 | 303 of 356 | 186 of 356 | 65 high, 1 medium |

Use the [evaluation guide](../../docs/fun-and-evaluation.md) and the [MGB comparison](../../archive/2026.12.12%20MGB%20study/novice-playtests.md). Worthwhile includes a decision or a payoff the player valued. Fun counts the narrower set of meaningful decisions in detailed play. Fast menus give away the pairs. Hook records reported interest in continuing. The table adds actions across players. The linked reports give per-chapter means. With three independent AI sessions per chapter and mode, these are leads to investigate. They cannot measure a human player's enjoyment or the experience of playing all 23 chapters in sequence.

### Testing a single change to chapter 4

In a disposable copy, replace both copies of the text on `cams` in the [tested manuscript](../../contrib/mechanic-enfield/enfield.md). Leave the opening, description, goals and recipes alone.

> For every two turns of the small gear, the two larger wheels turn once. Their teeth mesh, so they turn in opposite directions.

The trial used this text instead.

> Each cam wheel has a bump. As it turns, the bump lifts the flat foot of a pushrod. The rod tips a rocker to open a valve.

| Mode | Original Worthwhile | Trial Worthwhile | Meaningful decisions | Hook |
|---|---:|---:|---|---|
| Fast | [10 of 15](playtests/2026.12.12_13.01.51/chapter4_report.md) | [7 of 15](playtests/2026.12.12_13.12.35/chapter4_report.md) | Unmeasured | All high in both |
| Detailed | [14 of 18](playtests/2026.12.12_13.01.52/chapter4_report.md) | [16 of 16](playtests/2026.12.12_13.12.36/chapter4_report.md) | 7 of 18, then 7 of 16 | All high in both |

All six new players received the cue exactly once and described how the bump opens a valve. The fast group lost a useful explanation of the gear mesh. Questions about the dots remained in both modes. Leave the gear explanation in place. The next test should show the bump meeting the foot when the rods go on. Keep the opening short. The trial manuscript was discarded. Its recorded path identifies the copy used.

### Reproduction and limits

Start each of chapters 1–22 separately through the CLI. Assign three fresh players per mode, curious about the motorcycle, with ordinary secondary school science and no specialist vocabulary. Ask them to explain gaps in their understanding. Restrict their input to the text player. Use fresh graders for individual records and a fresh reviewer for each group of three. Repeat chapter 4 with the change above. Chapter 23 presents a moving reward with no decision. Test its handoff in both finishing orders separately, as below.

All 138 sessions passed replay verification with no protocol issues. The baseline story hash begins `667d81911807`, the trial `fa15a21a656f`. The runtime `233892f3a7bf` and player guidance `06f6eeee52fd` were common to both. The player arrays, individual assessments, chapter judgments, models and timings are in the linked run directories. Times include service waits. The [artwork and mechanical review](review.md) tests what the text alone cannot establish.

## Earlier author-led probes

I ran author-led probes through the command-line text player. I knew the recipes. These observations establish which choices and picture descriptions the player receives. They give no independent novice scores for Fun, Hook or Worthwhile.

For each of the 22 assembly chapters, inspect the opening and take the first two offered combinations in fast mode. In detailed mode try a named physical fit, including the other starting order where available. Use the one-based chapter option and the same manuscript for both modes. Revisit the affected bench when a combination or a cue changes.

```sh
npm run play -- --fast contrib/mechanic-enfield/enfield.md --chapter 9
npm run play -- --detailed contrib/mechanic-enfield/enfield.md --chapter 9
```

### Changes prompted by play

| Bench | Observation | Revision and repeat check |
|---|---|---|
| 1 · Crank | The first detailed session began with the bush and rod. Inspecting the bush completed that fit automatically. The pivot pin could not go in the bare piston. Only the seal was on the checklist. | Name the pin for the rod eye and show the offset crank as a separate goal. The revised detailed opening accepts the crankpin on the flywheel before the rings. |
| 9 · Gearbox | Fast mode initially offered only the sliding gear on the mainshaft. The lower row in the empty case gave an equally good invitation. | Added the lower-shaft-first state. The menu now offers the layshaft on the case as well. Detailed play produced the lower cluster with the upper bearings still empty. |
| 10–11 · Primary | A goal in the earlier draft pulled the next chapter’s drive parts forward. The analyzer found ten opening items. | End the first bench at the engine and gearbox on their plates. At this stage the maximum was seven. Chapter 21 now opens with eight. The second bench offers either sprocket once the inner case is on. |
| 16 · Suspension | The text player rejected “Spring” as an object name. | Repeated the command with the actual title “Rear coil spring”. It made the suspension unit. This was a test input error. |
| 18 · Chassis | The first menu forced the steering bearing even though nothing obstructed the rear guard. | Both appear in the revised opening menu. Detailed play put the guard on first. The fork waits for the steering head and guard. Either wheel can go on first. |

For the revised fits, use fast mode with chapters 13, 14, 21 and 22. Take the first option through lacing, mounting the covered unit or fitting the seat. Both wheel menus offered lacing only once the hub was inside the rim. The rear tyre then appeared as a fit. The power unit took its covers before it could enter the frame.

Repeat chapter 22 with the saddle fitted before the tank. In both orders the text player listed the Royal Enfield Bullet 350 under Items in chapter 23, with no remaining goals. The artwork catalogue checks that both chapters name the same goal and neither fixes the bike in place. The still and animation share a 1364 × 867 canvas. Story lint reported zero errors and zero warnings.

The two modes exercise different decisions. A fast menu explicitly offers the pairs. Detailed play can automatically take a unique compatible action. Neither can prove that a novice would identify the shorter heel lever from the art. The [artwork audit](art-review/2026.12.11_23.35.07/report.md) covers legibility separately.
