# What could we lose by cutting the small parts?

The retained MGB tree has 1,229 primitive entries. Only 67 carry an individual importance tag. Of the 231 assemblies whose children are all primitives, **189 have entirely unclassified children**. These include the engine oil pump’s body and rotors, the rear brake shoe adjuster and the mechanism that moves the oil pressure pointer. Their interest lies in what the parts do together. [Retained hierarchy](parts2.md)

## How far the size rule gets us

For each primitive, compare its longest annotated dimension with the largest direct child of its parent. That sibling can itself be an assembly. A 2 cm part beside a 10 cm sibling has a 5× disparity. Counts use the existing estimates and strict thresholds. Each row includes the rows below it.

| Disparity | Unclassified primitives | Individually important primitives |
|---|---:|---:|
| Above 3× | 390 | 22 |
| Above 5× | 266 | 15 |
| Above 10× | 114 | 4 |

Of the 390 unclassified entries above 3×, **352 have another sibling within 3× of their own size**. That gives us a place to look for a smaller, legible combination. We still have to check that the two parts actually interact. The remaining 38 are the first ones I would inspect for pre-fitting. Even removing all 390 would leave 839 primitives, against roughly 307 for a fourfold reduction. [Size estimates and their meaning](parts1.md)

## What deserves a close-up?

| Build | What the current tree reveals | Suggested treatment |
|---|---|---|
| Engine oil pump | The inner and outer rotors are both unclassified. Seeing the spaces between their lobes grow and shrink explains how rotation moves oil. | Keep the two rotors as a join and animate them in the housing. Supply the spindle fitted if needed. |
| SU carburettor | The tapered needle is tagged. Its matching jet is unclassified. Needle and jet are almost exactly the same size. | Keep both. Seeing the opening around the taper change as the needle rises explains the metering. |
| Gearbox and differential | The sliding sleeve and baulk ring are tagged, but the synchroniser hub is unclassified. The differential planet cross pin is tagged, but the planet and side gears are unclassified. | Protect the hub the sleeve slides on and the two kinds of bevel gear that mesh. These are good places to spend several pieces on one movement. |
| Steering and door glass | The steering pinion is 19 cm beside a 75 cm rack bar. The door winder pinion is only 4 cm. Both are unclassified. | Keep the steering mesh visible where the teeth meet. The door offers a different discovery if we supply its gearing assembled and build the lifting arm with its sliding roller. The roller lets a swinging arm raise a pane straight up. |
| Rear brakes | All three shoe-adjuster pieces are unclassified. A 4 cm wedge pushes 3 cm tappets apart in a 6 cm body. The 4 cm three-way axle union sits beside a 210 cm brake pipe. | Build the adjuster. Supply the union on the axle pipes, with the fork visible so players can trace one hydraulic feed to both wheels. |
| Wire wheel | A 2 cm nipple tensions a spoke on a 39 cm rim. The centre, spokes and rim are also unclassified. | Supply nipples on the spokes. Keep the join that reveals how crossed spokes connect the centre to the rim. |
| Instruments | The speedometer magnet and drag cup are tagged, but the 2.5 cm hairspring that opposes the cup’s motion is unclassified. In the temperature gauge, a 90 cm capillary makes the 3 cm Bourdon tube look tiny. | Keep the hairspring and the Bourdon movement visible at dial scale. The spring explains how the speedometer settles at a reading. The Bourdon tube moving the pointer explains how pressure becomes a temperature reading. |
| Body finish and identity | The vehicle identification plate is 7.5× smaller than its largest sibling. The unclassified MG grille medallion is nearly 13× smaller than its own. | Keep identification legible and the grille recognisable. The finished assembly can reveal a pre-fitted plate or badge when a separate placement adds little. |

## Where I would take out whole steps

- **Supply ordinary fittings on the part they serve.** The 1 cm pipe olive beside the 230 cm rigid fuel pipe, the sump drain plug, the loom terminals and the two control-cable trunnions can all arrive fitted. Pipe routing, electrical connections and cable motion are still available to build.
- **Represent repeated construction once.** The four main-bearing cap entries can share one split-bearing build. A door seal can arrive with its end finisher. Its opposite-hand counterpart can use the same treatment. These savings include comparably sized pieces that the disparity test misses.
- **Roll up an entire branch when another build teaches its lesson better.** Keep the steering rack and pinion as the player's gear-to-linear-motion build. Spend the door-window items on the roller and channel. A useful test for a proposed cut is to finish the sentence “After this change the player can still see why …” and name the joint or motion that shows it.

These are proposed cuts to playable items. A fitted detail can remain on the model and can still move in the finished assembly.
