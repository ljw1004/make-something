# Chapter 1: A piston turns a crank

Story: projects/car-study/car.md

Play style: --fast

## Player 1

Worthwhile: 5; meaningful: 4; total gameplay actions: 8. Hook: medium. Outcome: completed.

Player: gpt-6.1-terra, medium. Independent grader: gpt-6-astra, high. Player elapsed: 52785.874207999994 ms (includes queueing, retries, and engine work). Grader elapsed: 32834.803 ms (includes queueing and retries). Assignment IDs: car-c1-p1-312e5488; car-c1-p1-312e5488-g1-8f4e5288. Look refreshes: 0.

### Original independent grade (verbatim JSON)

```json
{
  "verdict": "A modestly engaging assembly sequence with a satisfying mechanical payoff, but limited explanatory support along the way. Early choices let the player pursue distinct constructions; the later sequence becomes menu-led execution. The ending explains motion clearly enough to encourage conditional continuation.",
  "decisions": [
    {
      "step": 1,
      "meaningful": true,
      "reason": "Chose the recognizable piston-sealing project over independently preparing the block, explicitly preferring the clearer practical purpose."
    },
    {
      "step": 2,
      "meaningful": true,
      "reason": "Explicitly chose to finish piston sealing while block preparation remained a separate useful project. This is a modest constructive choice, not discovery of the oil ring's function."
    },
    {
      "step": 3,
      "meaningful": true,
      "reason": "Chose to pursue the newly revealed piston-to-crank connection rather than prepare the block, identifying the rod as the likely link."
    },
    {
      "step": 4,
      "meaningful": true,
      "reason": "Predicted that a pin could secure the aligned rod while permitting pivoting. That substantive mechanical inference supported continuing the connection rather than switching to block preparation."
    },
    {
      "step": 5,
      "meaningful": false,
      "reason": "Explicitly followed the only offered combination; the player remained unsure of the caps' and shells' individual roles."
    },
    {
      "step": 6,
      "meaningful": false,
      "reason": "Routine execution of the sole compatible combination toward the stated crankshaft-seating goal, without understanding how the lining supports or holds it."
    },
    {
      "step": 7,
      "meaningful": false,
      "reason": "Joined the completed constructions through the only offered combination. The expected connection was straightforward rather than a new substantive inference."
    },
    {
      "step": 8,
      "meaningful": false,
      "reason": "The remaining cap and sole offered combination made closure routine. The valuable explanation followed the action; it does not retrospectively make the choice meaningful."
    }
  ],
  "fun": {
    "meaningful": 4,
    "total": 8,
    "ratio": 0.5,
    "explanation": "This is a fast-mode, menu-assisted decision-density diagnostic, not a measurement of enjoyment. Steps 2–3 receive modest credit because a distinct block construction remained available and the player expressly chose their current project. Steps 5–8 lack comparable live choices, although step 8 supplies the strongest satisfying payoff."
  },
  "hook": {
    "score": "medium",
    "reason": "The final report expresses willingness to continue to see similarly clear explanations of motion, qualified by wanting more explanation during assembly. Step 8 supports that curiosity, but the report is conditional rather than strongly eager.",
    "steps": [5, 6, 8]
  },
  "strongest": {
    "text": "The final motion explanation connects the swinging rod joint and offset crankpin to the piston's stroke. It confirms the player's earlier pivot hypothesis and supports a concrete prediction about half a turn, delivering the clearest novice-accessible understanding and reported satisfaction.",
    "steps": [4, 8]
  },
  "weakest": {
    "text": "Block preparation relies on labels and compatibility rather than explaining the caps, shells, lining or bearings. The player repeatedly identifies this gap and names it least worthwhile. Its purpose is goal-related, not wholly arbitrary, but its physical relationships remain opaque.",
    "steps": [5, 6]
  },
  "limits": "Only this eight-action chapter is evidenced. Compatible menus establish available actions, not player discovery or factual automotive authenticity. No board refreshes occurred. The principal friction is sparse explanatory feedback for unfamiliar terms, not demonstrated protocol trouble. Completion was verified, but neither completion nor this agent's reactions establish human enjoyment or whole-story quality."
}
```

### Chapter reviewer’s added assessment

Chapter reviewer's judgment: 5 worthwhile / 8 actions, including the independent grader's 4 meaningful actions. The independent grade retains its 4/8 menu-assisted diagnostic (0.5) and medium Hook: modest engagement, early constructive agency, and conditional continuation after a satisfying ending. The final cap supplies the additional worthwhile action; its payoff is not credited retroactively to prerequisites. Block preparation and crankshaft seating remain the clearest weaknesses.

- Step 1: Compression rings + Piston → Compression-sealed piston — independent meaningful: yes; story/hook value: no; worthwhile: yes. Independent: meaningful; worthwhile via decision. Chose piston sealing over block preparation, but described the result as label confirmation without explaining the seal.

- Step 2: Oil-control ring + Compression-sealed piston → Ringed piston — independent meaningful: yes; story/hook value: no; worthwhile: yes. Independent: meaningful; worthwhile via decision. Preferred finishing the piston to starting the block. Clear progress alone supplies no separate hook; oil control remained unexplained.

- Step 3: Connecting rod + Ringed piston → Rod aligned in piston — independent meaningful: yes; story/hook value: no; worthwhile: yes. Independent: meaningful; worthwhile via decision. Pursued the new connection goal rather than block preparation. Alignment made sense, but no distinct satisfaction or continuing pull was reported.

- Step 4: Gudgeon pin + Rod aligned in piston → Piston and rod — independent meaningful: yes; story/hook value: no; worthwhile: yes. Independent: meaningful; worthwhile via decision. Predicted a securing pivot while another project remained available. The result did not confirm pivoting; the later confirmation belongs to the final cap action.

- Step 5: Matched main caps and shells + Five-main-bearing block → Lined cylinder block — independent meaningful: no; story/hook value: no; worthwhile: no. Independent: not meaningful; not worthwhile on supplied evidence. Followed the sole combination, could not explain the lining, and identified block preparation as least informative.

- Step 6: Crankshaft + Lined cylinder block → Crank in its bearings — independent meaningful: no; story/hook value: no; worthwhile: no. Independent: not meaningful; not worthwhile on supplied evidence. Seating completed a goal, but bearing support remained unexplained and the final report included this passage among the weakest.

- Step 7: Piston and rod + Crank in its bearings → Rod on crankpin — independent meaningful: no; story/hook value: no; worthwhile: no. Independent: not meaningful; not worthwhile on supplied evidence. The player still relied on part names. Although the final report cites this action alongside the cap, its valued motion explanation was produced by the cap action, not this placement.

- Step 8: Matched big-end cap + Rod on crankpin → Rotating short block — independent meaningful: no; story/hook value: yes; worthwhile: yes. Independent: not meaningful; worthwhile via story/hook. The player explicitly found the explanation satisfying, understood how swinging and rotation relate to piston travel, and wanted similarly clear explanations in another chapter.

Chapter reviewer’s limits: Verified completion: 8 actions, 0 looks, 0 protocol rejections. Reflections and final report are present; no counting gap. Timing and player/grader model identifiers were not supplied. Reported understanding concerns the closing motion relationship, not demonstrated understanding of ring sealing or bearing support.

## Player 2

Worthwhile: 5; meaningful: 4; total gameplay actions: 8. Hook: medium. Outcome: completed.

Player: gpt-6.1-terra, medium. Independent grader: gpt-6-astra, high. Player elapsed: 52704.757792 ms (includes queueing, retries, and engine work). Grader elapsed: 32492.277708 ms (includes queueing and retries). Assignment IDs: car-c1-p2-30ec43ea; car-c1-p2-30ec43ea-g1-bad99ba4. Look refreshes: 0.

### Original independent grade (verbatim JSON)

```json
{
  "verdict": "A modestly engaging assembly sequence with a strong final explanation, but limited sustained decision-making. The piston–crank motion becomes understandable and satisfying; several earlier combinations remain label-led rather than mechanically explained. Interest in continuing is conditional, not eager.",
  "decisions": [
    {
      "step": 1,
      "meaningful": true,
      "reason": "Chooses the piston-sealing project over the independently useful block preparation, explicitly prioritizing one of the two goals."
    },
    {
      "step": 2,
      "meaningful": true,
      "reason": "Chooses to finish sealing the piston rather than start the still-available block construction. This is a practical choice between independent projects, although oil control itself remains unexplained."
    },
    {
      "step": 3,
      "meaningful": true,
      "reason": "Pursues the newly revealed piston-to-crank connection instead of preparing the block, identifying the rod as a likely link and anticipating another joint component."
    },
    {
      "step": 4,
      "meaningful": true,
      "reason": "Chooses to finish the piston joint while block preparation remains available, distinguishing alignment from attachment and predicting that the pin may permit pivoting."
    },
    {
      "step": 5,
      "meaningful": false,
      "reason": "Explicitly follows the only offered combination. The caps and shells' supporting role is tentative and their actual function remains unclear."
    },
    {
      "step": 6,
      "meaningful": false,
      "reason": "Executes the sole offered fitting toward the seating goal, without a new substantive inference about how the lining or supports work."
    },
    {
      "step": 7,
      "meaningful": false,
      "reason": "Joins the completed subassemblies through the only offered combination. Anticipating the remaining cap does not substantially change this prescribed next action."
    },
    {
      "step": 8,
      "meaningful": false,
      "reason": "Applies the only remaining cap through the sole offered combination. The meaningful motion explanation arrives afterward as a payoff, not as an inference required to choose the action."
    }
  ],
  "fun": {
    "meaningful": 4,
    "total": 8,
    "ratio": 0.5,
    "explanation": "This is menu-assisted decision density, not a measurement of enjoyment. Steps 2 and 4 receive borderline credit because the player explicitly chooses to continue a useful construction while independent block preparation remains available—not simply because assembly progresses. Steps 5–8 become prescribed execution, although step 8 delivers the strongest satisfaction."
  },
  "hook": {
    "score": "medium",
    "reason": "The final report expresses willingness to try another chapter to see whether more relationships receive explanations as clear as the closing motion description. That conditional curiosity is supported by the payoff at step 8 and qualified by unresolved terminology and functions at steps 5–6.",
    "steps": [5, 6, 8]
  },
  "strongest": {
    "text": "The final explanation connects the swinging piston joint, offset crankpin and piston stroke. The player reports that this clicked and can now predict piston travel over half a crank turn. It gives the combinations a coherent physical purpose despite requiring no substantial final choice.",
    "steps": [8]
  },
  "weakest": {
    "text": "Preparing the lined block and seating the crankshaft provide names and completion feedback without explaining caps, shells, lining or bearing support. The player explicitly relies on menu compatibility and association with the goal. This is an explanatory gap rather than demonstrated mechanical arbitrariness; oil control also remains unexplained.",
    "steps": [2, 5, 6]
  },
  "limits": "Only this verified eight-action chapter is assessed. Compatible menus establish neither discovered compatibility nor factual automotive accuracy. No board refreshes occurred. The evidence supports a specific reported understanding of motion, not broad automotive learning or human enjoyment. No additional artwork is assumed."
}
```

### Chapter reviewer’s added assessment

Chapter reviewer's judgment: 5 worthwhile / 8 actions, including the independent grader's 4 meaningful actions. Preserve the independent 4/8 menu-assisted diagnostic (0.5), medium Hook, and judgment of modest engagement with a strong closing explanation. The pin action's modest curiosity overlaps existing decision credit; only the final cap increases the worthwhile count. Block preparation remains weak, and even the closing payoff leaves 'split big end' unfamiliar.

- Step 1: Compression rings + Piston → Compression-sealed piston — independent meaningful: yes; story/hook value: no; worthwhile: yes. Independent: meaningful; worthwhile via decision. Prioritized piston sealing over block preparation, but reported only confirmation of the label, not an explanation or valued payoff.

- Step 2: Oil-control ring + Compression-sealed piston → Ringed piston — independent meaningful: yes; story/hook value: no; worthwhile: yes. Independent: meaningful; worthwhile via decision. Explicitly preferred finishing the piston to starting the block. The response acknowledged clear progression but still lacked an explanation of oil control.

- Step 3: Connecting rod + Ringed piston → Rod aligned in piston — independent meaningful: yes; story/hook value: no; worthwhile: yes. Independent: meaningful; worthwhile via decision. Chose the newly revealed connection project. The alignment-versus-attachment distinction made sense, but no separate valued payoff was established.

- Step 4: Gudgeon pin + Rod aligned in piston → Piston and rod — independent meaningful: yes; story/hook value: yes; worthwhile: yes. Independent: meaningful; worthwhile via both routes, counted once. Besides choosing to finish the joint and predicting pivoting, the player explicitly remained curious about how this joined assembly moves. This supports a modest unresolved-question hook, not a confirmed mechanical explanation.

- Step 5: Matched main caps and shells + Five-main-bearing block → Lined cylinder block — independent meaningful: no; story/hook value: no; worthwhile: no. Independent: not meaningful; not worthwhile on supplied evidence. The sole compatible combination left caps, shells and lining unclear; the final report called this preparation less satisfying.

- Step 6: Crankshaft + Lined cylinder block → Crank in its bearings — independent meaningful: no; story/hook value: no; worthwhile: no. Independent: not meaningful; not worthwhile on supplied evidence. Goal completion did not explain how bearings support the crankshaft, and the player included this passage in the least-worthwhile assessment.

- Step 7: Piston and rod + Crank in its bearings → Rod on crankpin — independent meaningful: no; story/hook value: no; worthwhile: no. Independent: not meaningful; not worthwhile on supplied evidence. The connection was taking shape, but its movement remained unexplained. This is progress feedback rather than an independently evidenced payoff.

- Step 8: Matched big-end cap + Rod on crankpin → Rotating short block — independent meaningful: no; story/hook value: yes; worthwhile: yes. Independent: not meaningful; worthwhile via story/hook. The half-turn explanation made the joint's purpose click and enabled a specific prediction about piston travel. The player named this action most worthwhile and linked it to trying another chapter.

Chapter reviewer’s limits: Verified completion: 8 actions, 0 looks, 0 protocol rejections. Reflections and final report are present; no counting gap. Timing and player/grader model identifiers were not supplied. Curiosity following the pin is testimony about an unresolved question, not evidence that the result explained pivoting.

## Player 3

Worthwhile: 5; meaningful: 4; total gameplay actions: 8. Hook: medium. Outcome: completed.

Player: gpt-6.1-terra, medium. Independent grader: gpt-6-astra, high. Player elapsed: 49324.26425 ms (includes queueing, retries, and engine work). Grader elapsed: 32918.148833 ms (includes queueing and retries). Assignment IDs: car-c1-p3-672e5465; car-c1-p3-672e5465-g1-be86cb88. Look refreshes: 0.

### Original independent grade (verbatim JSON)

```json
{
  "verdict": "A modestly engaging assembly sequence with a satisfying final explanation of motion. Early choices between piston and crankshaft work offer some agency, but later play becomes prescribed, and unfamiliar parts often remain unexplained. The closing payoff supports cautious curiosity rather than a strong hook.",
  "decisions": [
    {
      "step": 1,
      "meaningful": true,
      "reason": "Chooses piston sealing over the independently useful block-and-bearing construction, explicitly prioritizing one of two goals."
    },
    {
      "step": 2,
      "meaningful": true,
      "reason": "Chooses to finish the piston’s ring assembly rather than start the still-available crankshaft preparation. This is a modest project-continuation choice, not discovery of the ring’s function."
    },
    {
      "step": 3,
      "meaningful": true,
      "reason": "Pursues the newly revealed piston-to-crank connection instead of block preparation, identifying the rod as a link and anticipating a securing pin."
    },
    {
      "step": 4,
      "meaningful": true,
      "reason": "Chooses to finish the piston connection while block preparation remains available, inferring that the pin secures the aligned parts and may permit pivoting."
    },
    {
      "step": 5,
      "meaningful": false,
      "reason": "Follows the sole offered combination and explicitly does not understand the caps’ and shells’ roles; the earlier independent project choice has disappeared."
    },
    {
      "step": 6,
      "meaningful": false,
      "reason": "Seats the crankshaft through the only offered combination, matching the stated goal without understanding its support mechanism."
    },
    {
      "step": 7,
      "meaningful": false,
      "reason": "Routinely joins the two assemblies through the sole available pair. Anticipating the remaining cap does not materially guide a choice or test."
    },
    {
      "step": 8,
      "meaningful": false,
      "reason": "Adds the cap through the only offered combination. The resulting explanation is valuable, but that payoff does not make the preceding action a substantive decision."
    }
  ],
  "fun": {
    "meaningful": 4,
    "total": 8,
    "ratio": 0.5,
    "explanation": "This is a fast-mode, menu-assisted decision-density diagnostic, not a measurement of enjoyment. Steps 2 and 4 receive borderline credit because the player explicitly chooses to continue a useful construction while a distinct block-preparation project remains available. The final four actions are prescribed, although step 8 provides the strongest satisfaction."
  },
  "hook": {
    "score": "medium",
    "reason": "The final report says 'Yes, cautiously' and expresses curiosity about how the engine becomes a car, conditional on better explanations of unfamiliar parts. Step 8 supports that curiosity; the opacity at step 5 qualifies it.",
    "steps": [5, 8]
  },
  "strongest": {
    "text": "The final motion explanation turns assembled labels into an understandable relationship: the pin permits rod swing, and half a crankpin revolution corresponds to a piston stroke. The player explicitly finds this satisfying and says they can now predict that relationship, while acknowledging incomplete visualization.",
    "steps": [8]
  },
  "weakest": {
    "text": "The ring results merely rename the piston, and caps plus shells becoming a 'lined cylinder block' leaves their placement and function unclear. For this automotive novice, these actions rely on menu compatibility and terminology rather than an explained physical relationship; step 5 is the clearest arbitrary-feeling link.",
    "steps": [1, 2, 5]
  },
  "limits": "Only this agent’s eight-step chapter is evidenced. Compatible menus establish available actions, not independently discovered compatibility or factual automotive accuracy. No board refreshes or protocol failures occurred; the reported friction concerns sparse explanations rather than interface malfunction. Completion alone does not establish enjoyment or whole-story quality."
}
```

### Chapter reviewer’s added assessment

Chapter reviewer's judgment: 5 worthwhile / 8 actions, including the independent grader's 4 meaningful actions. Preserve the independent 4/8 menu-assisted diagnostic (0.5) and medium Hook: some early agency, prescribed later assembly, and cautious continuation. The final cap supplies the additional worthwhile action. Unlike Players 1 and 2, this player selected the two ring actions as least worthwhile; that testimony remains compatible with the grader's narrower project-choice credit.

- Step 1: Compression rings + Piston → Compression-sealed piston — independent meaningful: yes; story/hook value: no; worthwhile: yes. Independent: meaningful; worthwhile via decision. Chose piston sealing over block work, but the final report called ring assembly mechanical and the immediate response noted an unexplained sealing mechanism.

- Step 2: Oil-control ring + Compression-sealed piston → Ringed piston — independent meaningful: yes; story/hook value: no; worthwhile: yes. Independent: meaningful; worthwhile via decision. Preferred continuing the piston project while block preparation remained available. The player nevertheless named both ring actions least worthwhile because their functions were not explained.

- Step 3: Connecting rod + Ringed piston → Rod aligned in piston — independent meaningful: yes; story/hook value: no; worthwhile: yes. Independent: meaningful; worthwhile via decision. Pursued the connection goal and anticipated a securing pin. The result clarified alignment but left placement unclear, without a distinct reported payoff.

- Step 4: Gudgeon pin + Rod aligned in piston → Piston and rod — independent meaningful: yes; story/hook value: no; worthwhile: yes. Independent: meaningful; worthwhile via decision. Chose to finish the connection and predicted possible pivoting. The joined label did not confirm that motion, so the later revelation is credited only to the final cap.

- Step 5: Matched main caps and shells + Five-main-bearing block → Lined cylinder block — independent meaningful: no; story/hook value: no; worthwhile: no. Independent: not meaningful; not worthwhile on supplied evidence. The sole offered combination produced an opaque 'lined' label; the player explicitly followed the menu without understanding placement or function.

- Step 6: Crankshaft + Lined cylinder block → Crank in its bearings — independent meaningful: no; story/hook value: no; worthwhile: no. Independent: not meaningful; not worthwhile on supplied evidence. Seating completed the goal but left bearing support unclear. No separate satisfaction or hook was reported.

- Step 7: Piston and rod + Crank in its bearings → Rod on crankpin — independent meaningful: no; story/hook value: no; worthwhile: no. Independent: not meaningful; not worthwhile on supplied evidence. The player described a clear sequence but still could not see how the joint moves; required placement alone does not establish value.

- Step 8: Matched big-end cap + Rod on crankpin → Rotating short block — independent meaningful: no; story/hook value: yes; worthwhile: yes. Independent: not meaningful; worthwhile via story/hook. The player explicitly found the motion satisfying to understand, could predict piston travel over half a turn, and expressed cautious curiosity about how the engine becomes a car.

Chapter reviewer’s limits: Verified completion: 8 actions, 0 looks, 0 protocol rejections. Reflections and final report are present; no counting gap. Timing and player/grader model identifiers were not supplied. The player explicitly could not visualize every fitting from the text despite understanding the closing motion relationship.

## Cross-player comparisons

With identical initial goals and menus, Players 1, 2 and 3 all chose Compression rings + Piston at their local step 1 instead of preparing the block. Each then added the oil-control ring at local step 2 and pursued the connecting rod at local step 3 while block preparation remained available. Their stated priorities support the independent graders' project-choice credit, despite no observed route divergence; this is not evidence of discovering compatibility.

For Gudgeon pin + Rod aligned in piston, Player 1 at local step 4 proposed securing the rod while permitting pivoting; Players 2 and 3 at their local step 4 likewise predicted possible pivoting and preferred finishing the joint. These comparable explanations support the preserved meaningful classifications. All found the result insufficient to confirm motion. Player 2 additionally expressed continuing curiosity about joint movement, supporting a modest hook credit without changing the worthwhile count.

All three postponed Matched main caps and shells + Five-main-bearing block until their local step 5, when it was the sole combination, then seated the crankshaft at local step 6. Their matching routes removed the earlier project choice and left support functions opaque, supporting the independent nonmeaningful classifications. Players 1 and 2 named this passage least worthwhile; Player 3 instead selected Compression rings + Piston and Oil-control ring + Compression-sealed piston at local steps 1–2, while also criticizing the block preparation.

All three applied Matched big-end cap + Rod on crankpin at local step 8 through a sole offered combination. Each valued the resulting explanation and could describe or predict the relationship between a half-turn and piston travel. This supports story/hook credit without revising any grader's nonmeaningful classification. Player 1's final report also cites the preceding rod placement at local step 7, but the explanation it praises appeared only after the cap. Continuation remained qualified for all three, consistent with unanimous medium Hook.

## Run metadata

Run began: 2026-12-11T09:20:10.347Z. Frozen runtime SHA-256: 0628da656263da9abc2217df4097ea375d153f2d26b207742614227ccbd1219c. The original player and grader assignments and their elapsed times appear above. Each participant received only its own public assignment. All responses came from tool-free model requests.

Additional guidance: You are a curious adult who has never studied cars. You know everyday shapes, motions and controls but no specialist automotive vocabulary. Judge using what the game gives you. Identify which relationships you can now explain or predict and where you had to rely on a label, guess or an unexplained term. Picture lines stand in for planned illustrations or motion. Do not assume extra artwork or knowledge.

Records: 3; completed: 3. Gameplay-action range: 8–8.

Fresh Astra High synthesizer: fresh-chapter-1-882c9467-b3b0-4769-a76b-936b7732d067

Manuscript SHA-256: bb8dc4c3f3c33d44af24cf5d7f50bf9cd4e5622650e6f5286158570e144f07f2

Chapter synthesizer: gpt-6-astra, high. Scope: assignment fresh-chapter-1-882c9467-b3b0-4769-a76b-936b7732d067; Chapter 1: A piston turns a crank; Story: runs/car-novice/original.md; Play style: --fast. Three records included, all three replay-verified and completed; each contains 8 gameplay actions, so the route-length range is 8–8. No looks, protocol rejections or interrupted records occur. Final reports and automatic transitions are excluded from counts; valued explanations are attached to their producing actions. All independent grades retain 4 meaningful / 8 total and medium Hook. Chapter-reviewer worthwhile counts are 5, 5 and 5; Fun: not measured (--fast). No timings, model identifiers or manuscript revision hash were supplied, and no additional versions were consulted. Story/hook classifications are reviewer additions grounded in testimony; false means no supported separate credit, not proof of worthlessness. These agent records provide qualitative evidence, not a population estimate, factual automotive authentication or proof of human enjoyment. No extra illustrations are assumed. Identical guidance was supplied for all records: You are a curious adult who has never studied cars. You know everyday shapes, motions and controls but no specialist automotive vocabulary. Judge using what the game gives you. Identify which relationships you can now explain or predict and where you had to rely on a label, guess or an unexplained term. Picture lines stand in for planned illustrations or motion. Do not assume extra artwork or knowledge.

The fresh checkpoint assignments provide local chapter evidence, not continuous player attachment, browser UX, human enjoyment, or independent factual authentication. Fast diagnostics and detailed Fun are distinct conditions.

## Chapter synthesis

<!-- chapter-synthesis:start -->
Worthwhile: 5/8 worthwhile decisions (average across 3 players)

Fun: not measured (--fast)

Hook: medium

Strongest moments: Adding the big-end cap to the rod on the crankpin, producing the rotating short block, was the shared payoff. All three valued the explanation connecting rod swing, the offset turning pin and piston travel; it supported a concrete half-turn prediction and conditional interest in continuing despite being a routine final choice. Choosing piston sealing and then the piston–rod connection while block preparation remained available supplied the clearest agency. All three preferred the same project sequence for practical reasons; agreement does not erase the independent project choices credited by their graders.

Weakest moments: Combining caps and shells with the block, then seating the crankshaft, left all three relying on labels rather than understanding lining or bearing support. Players 1 and 2 selected this as their weakest passage. The problem was sparse explanation for novices, not demonstrated interface malfunction or proven mechanical inaccuracy. Adding the compression and oil-control rings renamed the piston without explaining how either ring works. Player 3 explicitly called these actions least worthwhile; Players 1 and 2 also noted the explanatory gap but preferred them to block preparation. Preserve the graders' project-choice credit without treating it as evidence of satisfaction.
<!-- chapter-synthesis:end -->
