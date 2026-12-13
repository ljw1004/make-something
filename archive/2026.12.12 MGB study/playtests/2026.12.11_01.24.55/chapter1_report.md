# Chapter 1: How does a piston turn a shaft?

Story: projects/car-study/car.md

Play style: --fast

## Player 1

Worthwhile: 5; meaningful: 4; total gameplay actions: 8. Hook: medium. Outcome: completed.

Player: gpt-6.1-terra, medium. Independent grader: gpt-6-astra, high. Player elapsed: 76765.527792 ms (includes queueing, retries, and engine work). Grader elapsed: 33731.968457999996 ms (includes queueing and retries). Assignment IDs: car-c1-p1-a7ad013f; car-c1-p1-a7ad013f-g1-e6e38e98. Look refreshes: 0.

### Original independent grade (verbatim JSON)

```json
{
  "verdict": "A satisfying introductory assembly with a clear motion payoff, but limited sustained decision-making. The fittings feel physically motivated rather than arbitrary; the final linkage explains something useful, while the oil-control ring remains an unexplained label.",
  "decisions": [
    {
      "step": 1,
      "meaningful": true,
      "reason": "Chooses the piston-ring construction over the independent bearing construction, using the visible hoops and grooves."
    },
    {
      "step": 2,
      "meaningful": true,
      "reason": "Chooses to finish the piston rather than begin the bearings. The remaining wider groove supports that practical choice, despite uncertainty about the ring's function."
    },
    {
      "step": 3,
      "meaningful": true,
      "reason": "Pursues the piston-to-crank linkage instead of the still-available bearing project, relating the rod's small eye to the piston hole."
    },
    {
      "step": 4,
      "meaningful": true,
      "reason": "Chooses to secure the linkage before building the bearings and predicts that a pin through the aligned holes will retain the rod while permitting pivoting."
    },
    {
      "step": 5,
      "meaningful": false,
      "reason": "Explicitly follows the only offered combination. Matching curved bearings to saddles is understandable but introduces no new constructive choice."
    },
    {
      "step": 6,
      "meaningful": false,
      "reason": "Routinely places the crankshaft in its prepared bearings through the sole offered combination, with the expected support function."
    },
    {
      "step": 7,
      "meaningful": false,
      "reason": "The only offered combination joins the completed assemblies. Predicting the offset connection and wondering about the cap does not establish a separate substantive decision here."
    },
    {
      "step": 8,
      "meaningful": false,
      "reason": "The exposed half of the crank pin makes the sole cap-fitting action obvious. Its explanatory payoff is valuable despite the routine choice."
    }
  ],
  "fun": {
    "meaningful": 4,
    "total": 8,
    "ratio": 0.5,
    "explanation": "This is a menu-assisted decision-density diagnostic, not a measure of enjoyment. Steps 2 and 4 receive borderline credit for purposeful continuation while an independent bearing project remains available, not merely for successive fittings. The forced final sequence still delivers satisfying understanding."
  },
  "hook": {
    "score": "medium",
    "reason": "The closing report expresses curiosity about how the shaft ultimately turns a wheel, supported by satisfaction with the final motion explanation. Its measured willingness and hope for better ring explanations indicate a specific but not strongly eager pull.",
    "steps": [2, 8]
  },
  "strongest": {
    "text": "The completed linkage connects previously separate observations: the upper pin allows swinging, while the offset lower pin travels around the crank. The player explicitly reports that this reconciles straight piston motion with rotation and feels satisfying.",
    "steps": [4, 7, 8]
  },
  "weakest": {
    "text": "The oil-control ring fits convincingly by shape, but neither its label nor its result explains how it controls oil. The player repeatedly identifies this gap; placement is understandable, function is not.",
    "steps": [1, 2]
  },
  "limits": "One agent's chapter, with compatibility supplied by menus and no board refreshes. Picture lines support judgments of visible plausibility, not independent automotive authentication. Completion does not establish enjoyment or whole-story quality."
}
```

### Chapter reviewer’s added assessment

Chapter reviewer: 5 worthwhile / 4 independently meaningful / 8 gameplay actions. The independent grader's menu-assisted diagnostic remains 4/8 (0.5), and Hook remains medium: specific but measured curiosity about transmission to a wheel, qualified by wanting ring explanations. The strongest evidence is the pivot and final motion; the weakest is the oil-control ring's unexplained function. Fun: not measured (--fast). Story/hook classifications are reviewer additions, not revisions of the independent grade.

- Step 1: Piston sealing rings + Piston — independent meaningful: yes; story/hook value: no; worthwhile: yes. Independent meaningful: yes; worthwhile: yes. Choosing the piston rather than the independent bearing project earns decision credit. The reaction establishes clear placement, not a separately valued payoff.

- Step 2: Oil-control ring + Piston with sealing rings — independent meaningful: yes; story/hook value: no; worthwhile: yes. Independent meaningful: yes; worthwhile: yes. Deliberately finishes the piston while bearings remain available. The player repeatedly identifies the unexplained oil-control function as a weakness; fitting successfully supplies no separate hook credit.

- Step 3: Connecting rod + Piston with all its rings — independent meaningful: yes; story/hook value: no; worthwhile: yes. Independent meaningful: yes; worthwhile: yes. Pursues the motion-linkage project instead of bearings. The aligned holes clarify the next fitting, but the record does not separately value this placement as a payoff.

- Step 4: Piston pivot pin + Rod inside piston — independent meaningful: yes; story/hook value: yes; worthwhile: yes. Independent meaningful: yes; worthwhile: yes. Predicts a secure but swinging joint while bearings remain an alternative. The final surprise report specifically credits this pivot with helping reconcile straight piston travel and rotation, supporting a separately valued explanatory contribution.

- Step 5: Bearing caps and linings + Engine block — independent meaningful: no; story/hook value: no; worthwhile: no. Independent meaningful: no; worthwhile: no. Explicitly follows the sole combination. The paired linings make the cradle easy to picture, but neither the reaction nor final report establishes satisfaction or a valued revelation from this preparation.

- Step 6: Crankshaft + Block with lined bearings — independent meaningful: no; story/hook value: no; worthwhile: no. Independent meaningful: no; worthwhile: no. Routine sole-option placement confirms the expected support arrangement. Clear construction and goal completion alone do not establish story/hook value.

- Step 7: Pinned piston and rod + Crankshaft in its bearings — independent meaningful: no; story/hook value: no; worthwhile: no. Independent meaningful: no; worthwhile: no. The player recognizes where the cap goes but says the motion has not yet appeared. Although the final report cites this alongside closing the joint, its stated payoff is the ensuing motion; that payoff is credited to the cap-fitting action rather than automatically to this prerequisite.

- Step 8: Connecting rod cap + Open rod end on crank — independent meaningful: no; story/hook value: yes; worthwhile: yes. Independent meaningful: no; worthwhile: yes. The final reaction explicitly calls the combined motion satisfying, and the report identifies this result as explaining how straight piston travel connects to shaft rotation. It also supports curiosity about how the shaft turns a wheel.

Chapter reviewer’s limits: Completed and replay verified: eight actions, no looks, protocol issues or rejections. Final reporting is excluded. Clear placement is not treated as sufficient evidence of valued experience, and the final motion payoff is not spread across every prerequisite. No timing or model identifiers were supplied.

## Player 2

Worthwhile: 6; meaningful: 4; total gameplay actions: 8. Hook: medium. Outcome: completed.

Player: gpt-6.1-terra, medium. Independent grader: gpt-6-astra, high. Player elapsed: 77528.983917 ms (includes queueing, retries, and engine work). Grader elapsed: 37648.234209 ms (includes queueing and retries). Assignment IDs: car-c1-p2-fefbbaea; car-c1-p2-fefbbaea-g1-f1165415. Look refreshes: 0.

### Original independent grade (verbatim JSON)

```json
{
  "verdict": "A satisfying, physically legible assembly with a modest continuation hook. The pivoting rod and final motion make the central mechanism understandable, but the latter half becomes routine menu-following and the oil-control ring’s function remains unexplained.",
  "decisions": [
    {
      "step": 1,
      "meaningful": true,
      "reason": "Chooses the piston assembly over the independently useful bearing construction, grounding that preference in hoops matching visible grooves."
    },
    {
      "step": 2,
      "meaningful": true,
      "reason": "Chooses to finish the piston rings rather than begin the bearings, using the newly visible wider groove. Borderline but supported by a live independent project choice, not merely addition order."
    },
    {
      "step": 3,
      "meaningful": true,
      "reason": "Pursues the piston-to-crank connection instead of the bearing construction, identifying the rod as the useful link and anticipating a later pin."
    },
    {
      "step": 4,
      "meaningful": true,
      "reason": "Chooses to complete the piston joint while bearings remain available, predicting that a pin through the aligned holes will secure the rod while permitting pivoting."
    },
    {
      "step": 5,
      "meaningful": false,
      "reason": "Explicitly follows the only offered combination. Matching bearings to the block is understandable preparation, but no independent construction choice remains."
    },
    {
      "step": 6,
      "meaningful": false,
      "reason": "Explicitly executes the sole combination toward the stated bearing goal; the expected supported, rotating shaft is routine continuation."
    },
    {
      "step": 7,
      "meaningful": false,
      "reason": "Follows the only offered connection between completed assemblies. Anticipating the offset connection and remaining cap shows understanding, but not a separate substantive decision here."
    },
    {
      "step": 8,
      "meaningful": false,
      "reason": "Closes the visibly bare side with the only offered cap. This supplies the strongest explanatory payoff without adding a meaningful gameplay choice."
    }
  ],
  "fun": {
    "meaningful": 4,
    "total": 8,
    "ratio": 0.5,
    "explanation": "Fast-mode menu-assisted decision density, not a calibrated enjoyment measure. Steps 2 and 4 retain credit because the player deliberately continues one useful construction while the independent bearing project remains available. Known compatibility itself earns no credit. The forced ending still delivers satisfying understanding."
  },
  "hook": {
    "score": "medium",
    "reason": "The final report expresses willingness to try another chapter and curiosity about other car parts, qualified by wanting explanations of named functions. The final motion supports that interest, but the report lacks explicit eagerness or a specific unresolved question.",
    "steps": [2, 8]
  },
  "strongest": {
    "text": "Aligned holes, a swinging pinned rod, and the final offset-crank motion build a relationship the novice can explain: the rod pivots while connecting straight piston travel to rotation. These combinations feel grounded in visible shapes and movement rather than arbitrary labels.",
    "steps": [3, 4, 7, 8]
  },
  "weakest": {
    "text": "The oil-control ring fits its groove convincingly, but its named function remains opaque. The player explicitly identifies this gap during play and in the final report. Separately, the last four actions offer only one construction each, limiting decision-making despite their clear assembly payoff.",
    "steps": [2, 5, 6, 7, 8]
  },
  "limits": "One completed agent chapter, with eight verified actions and no refreshes or protocol issues. Compatibility menus scaffold every fitting, so this does not establish independent discovery. Picture lines and reactions support novice-facing plausibility, not external mechanical authentication, durable learning, or whole-story enjoyment."
}
```

### Chapter reviewer’s added assessment

Chapter reviewer: 6 worthwhile / 4 independently meaningful / 8 gameplay actions. The independent grader's menu-assisted diagnostic remains 4/8 (0.5), and Hook remains medium: willingness to try another chapter and general curiosity, qualified by wanting functional explanations. The grader identifies the aligned holes, pivot and final motion as strongest, and the unexplained oil-control ring plus routine latter half as weakest. The additional worthwhile action reflects this player's specifically valued offset-connection insight, not a changed meaningfulness judgment. Fun: not measured (--fast).

- Step 1: Piston sealing rings + Piston — independent meaningful: yes; story/hook value: no; worthwhile: yes. Independent meaningful: yes; worthwhile: yes. Chooses piston assembly over the independent bearing project using visible grooves. The reaction identifies the next fitting rather than a valued payoff.

- Step 2: Oil-control ring + Piston with sealing rings — independent meaningful: yes; story/hook value: no; worthwhile: yes. Independent meaningful: yes; worthwhile: yes. Chooses to finish the piston before bearings. The player calls this least worthwhile because its function remains unclear beyond its name and position.

- Step 3: Connecting rod + Piston with all its rings — independent meaningful: yes; story/hook value: yes; worthwhile: yes. Independent meaningful: yes; worthwhile: yes. Chooses the linkage over bearings. Unlike a mere acknowledgement of fit, the final surprise report explicitly values the aligned holes, together with the subsequent swinging pin joint, for making the connection understandable beyond its name.

- Step 4: Piston pivot pin + Rod inside piston — independent meaningful: yes; story/hook value: yes; worthwhile: yes. Independent meaningful: yes; worthwhile: yes. Predicts retention with freedom to pivot while bearings remain available. The reaction says swinging clarifies the joint's purpose, and the final surprise and most-worthwhile reports specifically credit this contribution.

- Step 5: Bearing caps and linings + Engine block — independent meaningful: no; story/hook value: no; worthwhile: no. Independent meaningful: no; worthwhile: no. Executes the only available construction. Easier visualization of matching half-linings is reported, but a separately valued payoff or continuation pull is not established.

- Step 6: Crankshaft + Block with lined bearings — independent meaningful: no; story/hook value: no; worthwhile: no. Independent meaningful: no; worthwhile: no. The sole combination confirms the anticipated support arrangement. The response establishes clarity rather than independently evidenced satisfaction or revelation.

- Step 7: Pinned piston and rod + Crankshaft in its bearings — independent meaningful: no; story/hook value: yes; worthwhile: yes. Independent meaningful: no; worthwhile: yes. The immediate reaction specifically says the offset connection helps picture how the piston might turn the shaft, and the final most-worthwhile report cites this action. Reviewer inference: this is a valued incremental explanation, distinct from merely locating the cap or borrowing the final motion payoff.

- Step 8: Connecting rod cap + Open rod end on crank — independent meaningful: no; story/hook value: yes; worthwhile: yes. Independent meaningful: no; worthwhile: yes. The player explicitly finds the joint and offset working together satisfying, can describe the straight-to-rotating connection, and attributes willingness to try another chapter to this motion result.

Chapter reviewer’s limits: Completed and replay verified: eight actions, no looks, protocol issues or rejections. The incremental value assigned to placing the rod on the offset crank pin is a reviewer interpretation supported by both immediate reaction and final attribution, not an additional meaningful decision. No timing or model identifiers were supplied.

## Player 3

Worthwhile: 5; meaningful: 4; total gameplay actions: 8. Hook: medium. Outcome: completed.

Player: gpt-6.1-terra, medium. Independent grader: gpt-6-astra, high. Player elapsed: 78414.308458 ms (includes queueing, retries, and engine work). Grader elapsed: 37775.497708 ms (includes queueing and retries). Assignment IDs: car-c1-p3-0d5e4114; car-c1-p3-0d5e4114-g1-553592e7. Look refreshes: 0.

### Original independent grade (verbatim JSON)

```json
{
  "verdict": "A satisfying, physically coherent assembly passage with a clear motion payoff, but limited later decision-making. The player could explain the piston-to-crank relationship afterward; the oil-control ring remained an unexplained label. Continuation interest was specific but measured.",
  "decisions": [
    {
      "step": 1,
      "meaningful": true,
      "reason": "Chose the piston-ring construction over the independent bearing construction, using the visible match between hoops and grooves."
    },
    {
      "step": 2,
      "meaningful": true,
      "reason": "Explicitly chose to finish the piston rather than start the bearings. The remaining wide groove supported the fitting, although the ring's function remained unexplained."
    },
    {
      "step": 3,
      "meaningful": true,
      "reason": "Chose to pursue the new motion-linkage goal rather than the bearing project, identifying the rod as the likely connection to the crankshaft."
    },
    {
      "step": 4,
      "meaningful": true,
      "reason": "Chose to secure the aligned rod before working on bearings and predicted that the pin would retain the parts while permitting pivoting; the swinging-rod result confirmed this."
    },
    {
      "step": 5,
      "meaningful": false,
      "reason": "Explicitly followed the only offered combination. Preparing the lined bearing seats was understandable but no longer involved a live construction choice."
    },
    {
      "step": 6,
      "meaningful": false,
      "reason": "Routine placement of the crankshaft into its prepared bearings, explicitly identified as the only offered combination."
    },
    {
      "step": 7,
      "meaningful": false,
      "reason": "Anticipated the offset connection and remaining cap, but joining the two completed assemblies was the sole, goal-directed next step rather than a substantive new test or choice."
    },
    {
      "step": 8,
      "meaningful": false,
      "reason": "The exposed half of the joint made the sole cap fitting obvious. Its motion reveal supplied substantial payoff without adding an independent decision."
    }
  ],
  "fun": {
    "meaningful": 4,
    "total": 8,
    "ratio": 0.5,
    "explanation": "This is a fast-mode, menu-assisted decision-density diagnostic, not an enjoyment score. Steps 2 and 4 count because the player deliberately continued the piston/linkage project while the independent bearing project remained available, not merely because the fittings were plausible. The final motion payoff remains valuable despite its routine triggering action."
  },
  "hook": {
    "score": "medium",
    "reason": "The final report expresses curiosity about how this motion reaches a wheel, supported by satisfaction with the completed mechanism. However, it expresses measured curiosity rather than strong eagerness and explicitly qualifies continuation with the later run of sole-option combinations.",
    "steps": [4, 5, 6, 7, 8]
  },
  "strongest": {
    "text": "The pivot fitting and final motion reveal turn separate shapes into an explainable mechanism: the piston travels straight while the rod swings and its lower connection follows the crank around. The player predicted the pivot's freedom and later described this relationship in their own terms.",
    "steps": [4, 7, 8]
  },
  "weakest": {
    "text": "The oil-control ring has a clear physical destination but no explained oil-control function, which the player explicitly flags. Later, the menu becomes a single-action sequence: coherent assembly, but little remaining decision weight.",
    "steps": [2, 5, 6, 7, 8]
  },
  "limits": "One recorded agent chapter cannot establish human enjoyment or whole-game quality. Compatible menus reveal valid fittings, so successful selection is not compatibility discovery. Picture lines support player-visible mechanical plausibility, not independent automotive authentication. No board refreshes occurred; there is no refresh evidence of reconsideration."
}
```

### Chapter reviewer’s added assessment

Chapter reviewer: 5 worthwhile / 4 independently meaningful / 8 gameplay actions. The independent grader's menu-assisted diagnostic remains 4/8 (0.5), and Hook remains medium: specific but measured curiosity about turning a wheel, qualified by the later sole-option sequence. The pivot and final mechanism are strongest; the oil-control label and reduced later agency are weakest. Fun: not measured (--fast). Story/hook additions preserve every independent meaningfulness classification.

- Step 1: Piston sealing rings + Piston — independent meaningful: yes; story/hook value: no; worthwhile: yes. Independent meaningful: yes; worthwhile: yes. Chooses the visible rings-and-grooves project over bearings. The result makes the next placement easy to picture, without separate evidence of valued payoff.

- Step 2: Oil-control ring + Piston with sealing rings — independent meaningful: yes; story/hook value: no; worthwhile: yes. Independent meaningful: yes; worthwhile: yes. Chooses to finish the piston while bearings remain available. The final report explicitly says the player still cannot explain oil control, identifying this as the weakest fitting.

- Step 3: Connecting rod + Piston with all its rings — independent meaningful: yes; story/hook value: no; worthwhile: yes. Independent meaningful: yes; worthwhile: yes. Pursues the new motion goal instead of bearings. The aligned holes suggest the next connection, but this placement receives no distinct valued-payoff attribution in the final report.

- Step 4: Piston pivot pin + Rod inside piston — independent meaningful: yes; story/hook value: yes; worthwhile: yes. Independent meaningful: yes; worthwhile: yes. Predicts a retained yet pivoting connection while bearings remain an alternative. The immediate reaction identifies the pivot's purpose, and the final surprise report specifically values the swinging rod for clarifying straight versus circular motion.

- Step 5: Bearing caps and linings + Engine block — independent meaningful: no; story/hook value: no; worthwhile: no. Independent meaningful: no; worthwhile: no. Follows the sole option. The arrangement becomes easier to picture, but the final report cites the later single-option sequence as a qualification on continuing rather than as a valued construction payoff.

- Step 6: Crankshaft + Block with lined bearings — independent meaningful: no; story/hook value: no; worthwhile: no. Independent meaningful: no; worthwhile: no. Routine sole-option placement makes the cradle clear. There is no separate evidenced satisfaction or revelation, and the player includes it in the limited-choice sequence.

- Step 7: Pinned piston and rod + Crankshaft in its bearings — independent meaningful: no; story/hook value: no; worthwhile: no. Independent meaningful: no; worthwhile: no. The reaction recognizes the cap's likely role but explicitly notes that motion has not appeared. The final most-worthwhile citation groups this with the pivot and cap; its stated motion payoff belongs to closing the joint, not automatically to this prerequisite.

- Step 8: Connecting rod cap + Open rod end on crank — independent meaningful: no; story/hook value: yes; worthwhile: yes. Independent meaningful: no; worthwhile: yes. The final reaction explicitly finds the assembled mechanism satisfying, and the report explains the upper pivot and lower circular path in the player's own terms. This payoff supports curiosity about how motion reaches a wheel.

Chapter reviewer’s limits: Completed and replay verified: eight actions, no looks, protocol issues or rejections. The final report supports the pivot and completed motion separately, but does not establish separate value for every intermediate fitting it cites. No timing or model identifiers were supplied.

## Cross-player comparisons

At the opening choice, all three players chose Piston sealing rings + Piston at their respective local step 1 rather than Bearing caps and linings + Engine block, citing hoops matching grooves and a preference to start with the piston. This agreement does not negate agency: two useful independent projects were available. It supports the graders' initial meaningful classifications without demonstrating compatibility discovery.

All three continued with Oil-control ring + Piston with sealing rings at local step 2, Connecting rod + Piston with all its rings at local step 3, and Piston pivot pin + Rod inside piston at local step 4 while the bearing project remained available. Each stated a practical preference to finish a fitting or follow the motion goal. This supports the independent graders' retained, partly borderline continuation credit; there is no observed divergence in priorities or route.

For Bearing caps and linings + Engine block at each player's local step 5 and Crankshaft + Block with lined bearings at local step 6, all followed sole-option menus and described understandable supports. No player singled these results out as satisfying or revelatory. This supports the common nonmeaningful classifications, while falling short of separate story/hook credit; it does not establish frustration with the fittings themselves.

The aligned-hole result from Connecting rod + Piston with all its rings occurred at local step 3 in every record. Player 2 explicitly named that alignment in the final surprise report; Players 1 and 3 chiefly attributed their surprise to the subsequent swinging pivot and final motion. Accordingly, Player 2 receives separate story/hook credit for alignment, while all three receive it for Piston pivot pin + Rod inside piston at local step 4. These distinctions do not change worthwhile counts because all these actions already have independent meaningful credit.

For Pinned piston and rod + Crankshaft in its bearings at each player's local step 7, Player 2 said the offset connection already helped picture how the piston might turn the shaft. Players 1 and 3 instead emphasized the cap's exposed destination and not yet seeing motion. This supports a modest additional story/hook credit for Player 2 only, while retaining all three graders' nonmeaningful classifications. All three explicitly valued the motion produced by Connecting rod cap + Open rod end on crank at local step 8.

All records used the same fast menus and took the same route, with no inspections, unsuccessful attempts or board refreshes. Comparisons of alternative routes or information-seeking strategies are therefore unsupported. All independent graders classified the same four actions as meaningful and assigned medium Hook; there is no categorical grading disagreement to reconcile.

## Run metadata

Run began: 2026-12-11T09:24:54.876Z. Frozen runtime SHA-256: 0628da656263da9abc2217df4097ea375d153f2d26b207742614227ccbd1219c. The original player and grader assignments and their elapsed times appear above. Each participant received only its own public assignment. All responses came from tool-free model requests.

Additional guidance: You are a curious adult who has never studied cars. You know everyday shapes, motions and controls but no specialist automotive vocabulary. Judge using what the game gives you. Identify which relationships you can now explain or predict and where you had to rely on a label, guess or an unexplained term. Picture lines stand in for planned illustrations or motion. Do not assume extra artwork or knowledge.

Records: 3; completed: 3. Gameplay-action range: 8–8.

Fresh Astra High synthesizer: fresh-chapter-1-8a8c4d1f-dba7-48a4-9367-b2aa6f17f4ac

Manuscript SHA-256: e8b6f2f74ca07bdf2d11830c56b5468511ff9084d19fa45e0d5453dbbb602798

Chapter synthesizer: gpt-6-astra, high. Assignment: fresh-chapter-1-8a8c4d1f-dba7-48a4-9367-b2aa6f17f4ac. Chapter 1: How does a piston turn a shaft? Story: runs/car-novice/r1.md. Play style: --fast. Three supplied records included; all three completed and were replay verified. Each contains eight gameplay actions, giving a route-length range of 8–8. No evidence gaps prevent complete counts. All supplied independent grades are retained; reviewer worthwhile counts use independent meaningful OR supported story/hook value, counting overlaps once. False storyHookValue means the supplied evidence does not support separate credit, not that enjoyment was impossible. Reflections and final reports inform the originating action but add no actions. No model names, elapsed timings or additional version identifiers were supplied. The common guidance, supplied identically for all three records, is: "You are a curious adult who has never studied cars. You know everyday shapes, motions and controls but no specialist automotive vocabulary. Judge using what the game gives you. Identify which relationships you can now explain or predict and where you had to rely on a label, guess or an unexplained term. Picture lines stand in for planned illustrations or motion. Do not assume extra artwork or knowledge." Compatibility was menu-supplied, and picture lines are the only illustration evidence. These records support novice-facing explanatory value and qualitative comparisons, not external automotive authentication, durable learning, population estimates, human enjoyment or whole-story quality.

The fresh checkpoint assignments provide local chapter evidence, not continuous player attachment, browser UX, human enjoyment, or independent factual authentication. Fast diagnostics and detailed Fun are distinct conditions.

## Chapter synthesis

<!-- chapter-synthesis:start -->
Worthwhile: 5.3/8 worthwhile decisions (average across 3 players)

Fun: not measured (--fast)

Hook: medium

Strongest moments: Closing the connecting rod around the offset crank pin produced the strongest shared payoff: all three explicitly found the resulting motion satisfying and could explain how a swinging rod connects straight piston travel to rotation. This sole-option action supplied worthwhile explanatory value without becoming a meaningful gameplay decision. Pinning the rod inside the piston supplied a separately valued insight for all three: the joint holds the pieces together while allowing the rod to swing. Each predicted that relationship and later credited it with understanding the mechanism; the still-available bearing project also preserved a meaningful construction choice.

Weakest moments: Fitting the oil-control ring was the shared explanatory weakness. Its groove made placement legible, but all three still relied on its label rather than understanding how it controls oil. The action retained independent decision credit for continuing the piston project over bearings; that does not erase the functional explanation gap. Preparing the lined bearing seats and seating the crankshaft began a sole-option sequence with little separately evidenced payoff. Graders 2 and 3 explicitly highlighted reduced later decision-making, and Player 3 qualified continuation on that basis. This is limited agency rather than protocol friction; it should not obscure the satisfying motion reveal that followed.
<!-- chapter-synthesis:end -->
