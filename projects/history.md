# Story history, recovery and manuscript edits

Design brief for the graphical player on the web and in the bundled app. See the [implementation plan](history-plan.md) for the work sequence and checks. The [UX contract](../docs/ux.md) owns the agreed interactions. The [backlog](backlog.md#story-history) tracks outstanding decisions. No changes to game rules, story syntax, manuscripts or text play are needed for this design.

Players should be able to revisit an explanation, try a different combination and return to a story after an update without losing their work. Authors should be able to undo a text edit and tell whether their copy still differs from the published story.

## One play history per story

Keep a chronological record for each [manuscript URL](../docs/ux.md#catalogue-and-story-identity). The design target is the entire run, persisted across reloads and story switches. One cursor divides the recorded past from the future available to redo. Playing Cookbook leaves Mars alone.

Track what the player is viewing separately from how far they have progressed. For example, someone working in the dining room can swipe back to the bakery and use an item there. The history cursor determines which actions have happened and therefore which chapter's rules apply. Browsing changes only the view. Browser navigation and the editor's text history remain separate.

| Operation | Where to look in the history |
| --- | --- |
| Read an earlier chapter | Look up its arrival and the combinations made during that chapter. Leave the cursor alone. |
| Undo | Immediately before the most recent successful combination, including the arrangement before pickup. |
| Redo | Restore the point that Undo left. Include the combination and subsequent moves, advances and reading acknowledgments up to the next combination's pickup or the end of recorded play. |
| Restart from a chapter | Its original arrival after layout, before acknowledging the introduction. Restart the active chapter immediately. Require confirmation before discarding later chapters. |
| Recover after a story update | Replay the past against the revised story. Validate the future separately. |

For example, make flour, move a bowl to the counter, make dough, dismiss its discovery, advance and move the bowl to a shelf. Undo restores the flour and the bowl on the counter. One Redo returns to the later chapter with the bowl on the shelf and the discovery still dismissed. This also works when the last combination was followed only by placements or the ending. Moving the bowl while undone keeps Redo available. Making a different combination ends that redo path.

### Earlier boards

Use the [goals presentation](../docs/ux.md#goals-and-readings) and [chapter controls](../docs/ux.md#minimal-chapter-flow) on the board being viewed. Each scene needs its own goal layout, contrast sampling and reading target. Scope the existing single-panel selectors for arrival measurements, reminders, pulses and tutorial pointers to the progression chapter. Earlier boards still contain real movable items, so reading history must never swap in old inventory.

Reuse the last displayed rows, including the checked final stage of each completed goal chain. Derive checks from recorded achievements, including alternatives and goals satisfied before arrival. Keep the arrival's bridge prose and the applicable reading after a combination. Do not create pages for chapters skipped by the engine. Keep the reading's chapter identity through the encyclopedia, cancellation, Home and resume. Confirm against that same chapter even if the player has browsed away from their current work.

### What to record

Build on [engine actions](../src/engine/types.ts), [chapter sessions](../src/web/chapter-session.ts) and the [browser commit path](../src/web/main.ts). Keep one replayable sequence with two kinds of marked positions, chapter arrivals and successful combinations. A fitting or a single-item operation at a hotspot can be a combination. A placement can complete a goal without creating an undo step.

- Record the story revision, save format version, visited chapter names, cursor and enough information to identify the expected result of each combination or fitting. The same operands can produce a different result after an update.
- Retain moves, chapter transitions and acknowledgments as needed to reconstruct play. Preserve hotspot membership, goal achievements, choices, installed components, discovery order and item availability through replay. Preserve placements, stacking changes, measured arrivals and creation positions that logical replay cannot reconstruct. Pickup changes stacking before a drop is accepted.
- Preserve the viewed board and current reading separately for resume. Acknowledgments need stable associations with the chapter or discovery. Blindly replaying a dismissal after new prose was inserted could dismiss the wrong reading.
- Retain the exact position left by each Undo, including the viewed board. An immediate Undo → Redo must round-trip even through reload. Keep moves made *after* Undo separate from the recorded future. Whether to retain those new moves on Redo remains open, particularly if a move takes an ingredient off a required hotspot.
- If replay is slow, cache recent reconstructed states in memory. Measure before adding persistent checkpoints. A full replay per keystroke could be slow on long stories. Coalesce movements only when intermediate positions have no effect on goals, placement, ordering or an undo boundary.
- Restore without awarding tutorial achievements, firing haptics, replaying transient effects or treating a generated solution as player work. Recompute the chapter reading variant, accessible discoveries and catalogue status from the restored run. Keep editor focus and native text undo intact.

## Recovering a changed story

**Use the existing descriptive chapter name as the stable key.** The name survives insertion and reordering and already serves as an encyclopedia heading. Save it at each visited arrival along with any existing explicit identifier. No numbered identifiers or manuscript edits are needed.

The [format](../docs/story-format-spec.md#specification) permits repeated titles. A name can also be reused across versions. Suppose ``## `bread` Kitchen`` becomes ``## `bread` Bakery``, and a new ``## `soup` Kitchen`` appears. Matching only “Kitchen” would send a baker to the soup chapter. Use the existing identifier to resolve such cases. Without one, use an unambiguous name and fall back if the match is uncertain. A name alone cannot detect a rename followed by reuse of the old name.

Run this recovery when loading progress against a changed **published** story. Live edits never invoke it. Ordinary progress needs a fingerprint of the manuscript actually played and a compact history. It need not contain the old Markdown. Keep the version used to interpret play distinct from the downloaded revision on which a draft is based.

1. **Try the player's path first.** On a revision change, reconstruct from the revised opening with the [normal engine](../src/engine/game.ts). Match chapter arrivals by name, respect skipped chapters and check each expected result. Let the revised rules decide what to supply, retain, consume or exclude. Restore compatible coordinates and stacking within current bounds. For unchanged rules, aim to preserve the entire history through prose, artwork and ordering edits.
2. **Repair local differences through legal actions.** Drop an obsolete move if safe. Skip obsolete work only if its effects are no longer needed. Use the [chapter planner](../src/engine/chapter-plan.ts) for missing prerequisites where feasible. Retain surviving optional creations and branch choices when possible. Avoid granting arbitrary items, reviving consumed inputs or copying old goal flags into changed requirements. Check the target chapter, expected progress and [continuation analysis](../src/engine/analysis.ts). That analysis can expose a blocked inventory. A positive result alone cannot establish that the state could have been reached.
3. **Fall back to the current chapter's arrival.** If repair is unreliable, use the [checkpoint generator](../src/debug/checkpoint.ts) to play legally to the matched chapter in the new version. Verify the actual arrival, since a chapter can be solved early and skipped. Use the revised arrival layout. This can lose optional creations, precise positions and work within the chapter. Preserve compatible placements where safe. If the chapter disappeared or the planner cannot reach it, try the nearest earlier identifiable visited chapter. Handle an already completed ending explicitly.
4. **Commit only a usable result.** Keep the original save recoverable until the replacement has been validated and durably written. Resume silently even when a checkpoint changes choices or loses work. Show no migration message, comparison or explanation. If no playable result can be loaded, retain the save and use the ordinary failure and restart controls. See the [recovery UX](../docs/ux.md#persistence-and-draft-recovery).

Keep actual combinations that survived replay undoable. A generated checkpoint establishes a new undo boundary. Never expose simulated combinations as the player's own steps. Keep only a validated redo path. An incompatible future must not prevent recovery of the past.

**Regression example.** In the old bakery, flour and starter make dough and consume the starter. The revised loaf recipe needs starter again. Copying the old inventory leaves an unusable kitchen. Replaying the dough combination lets the engine retain the starter. If the dough recipe itself now requires water instead, the old move may fail and a generated bakery checkpoint can provide the revised start. Compare the [Anatomy recovery finding](anatomy-study/working-notes.md#prototype-saved-progress-mismatch-reported-after-the-rewrite).

## Draft equality and conflicts

Keep the developer editor lightweight. Draft text and saved copies persist. Test boards are disposable. The history and recovery guarantees above apply to published play.

The [draft loader](../src/web/story-document.ts) currently returns a stored draft before fetching the original. The [editor session](../src/web/authoring.ts) marks every change as edited. Both paths need the same comparison, including loading a saved copy, text undo/redo and reopening a story.

Use three values. **Base** is the hash of the download on which this draft began. **Local** is the current editor text. **Published** is the latest successfully downloaded text for the same URL. Compare available text directly with consistent line endings. Use the hash for the stored base. Store the base hash with **each saved copy** and restore it with that copy's text. Replacing it with the latest download's hash would conceal a conflict. No copy of the original download is needed for this comparison.

| Comparison | Consequence |
| --- | --- |
| Local equals Published | Clean. Clear the edited marker and any conflict, including when the author undoes an edit or the published version catches up. |
| Local differs from Published, Base equals Published | Local edits only. Use the draft and show the edited marker. |
| Local edits remain, Published differs from Base and Local | Conflict. Keep the buffer and indicate that the published story changed since editing began. |
| No outstanding local edits and a new download arrives | Use the new publication when loading the story. |
| Download unavailable or legacy base unknown | Keep recoverable work. Distinguish an unverified comparison from a confirmed conflict. Compare again when possible. |

Compare text in the editor's line-ending convention, preserving meaningful whitespace and all Markdown. When Local equals Published, use that revision as the base for the next edit. Record that this session is clean so an equal saved copy cannot shadow a later publication or promote an older recovery copy. Clearing the marker must preserve editor undo, other tabs' work and [Saved copies](../docs/ux.md#persistence-and-draft-recovery). A change in another tab and a changed publication are separate conditions.

Revalidate even when a draft exists. Check on entry and when resuming editing, guard against stale responses and compare against the latest buffer. Keep autosave and save-failure warnings independent of the comparison. Indicate a conflict and leave the existing editing and deletion controls in place. No extra switch to the published version or merge workflow.

### Live editing

Save the draft and update its preview without changing the player's items or history. Bypass the current inventory reconciliation in [live-story.ts](../src/web/live-story.ts) on edits, including text undo and redo. Never add, remove, move or remap items to fit revised rules. Reading or scrolling must not commit a repaired inventory either. If the author breaks the position, leave it alone. **Drafts never replay automatically**, even on reload. Only the author's manual checkpoint command from the chapter dropdown invokes replay. Keep this separate from recovery on a published update.

## Storage budget

Aim for **100,000 bytes per story** for ordinary progress including full undo and redo. Treat this as a design target. Measure both encoded payloads and actual quota behavior. Author drafts and independent recovery copies need their own accounting.

The [current writer](../src/web/main.ts) stores the manuscript, current state and chapter entry, plus another copy of those states for live editing. Each state includes an action sequence. Near the end, much of that sequence appears four times. Remove that duplication before considering any history limit. Keep a small readable catalogue summary so opening the carousel need not replay every story.

| Sizing scenario | Six bundled stories | Eight web stories sampled |
| --- | ---: | ---: |
| Existing JSON, minimal movement | 2.46 MB | 3.75 MB |
| Existing JSON, three extra moves per combination | 3.57 MB | 5.28 MB |
| Single compressed history, three extra moves per combination | 184 KB | 259 KB |
| Same history with a compressed manuscript as well | 488 KB | 712 KB |

These are planning estimates from legal reference routes with synthetic coordinates and movement counts. The sample predates the 2CV and MGB stories. The compact model used gzip and Base64 for text storage. At three extra moves per combination it used roughly 13–47 KB per story, and at ten it used 24–96 KB. These figures exclude independent drafts and any additional migration metadata. They are neither device limits nor an upper bound on play. Storage failures occurred with the current format in isolated desktop WebKit and Chromium. Verify the bundled app separately.

## Implementation and acceptance

1. **Save format and compatibility.** Start with a versioned format. This rollout may reset incompatible pre-release game progress for the affected story. Skip conversion. Keep drafts, tutorial history and other stories intact. Treat future format upgrades as separate preservation decisions. Check unknown versions and storage failures without overwriting the original.
2. **History and chapter controls.** Exercise [hidden Undo](../docs/ux.md#gameplay-undo-and-redo) with Cmd+Z on Mac, Ctrl+Z on Windows and two fingers tapping empty scenery on mobile. If either finger starts on an item, hotspot, goal, reading or control, verify existing input behavior continues and no Undo fires. Check both touch orders. Cover a fitting, a placement-only goal, an earlier-board combination, a skipped chapter and the advance arrow. In Cookbook, finish dinner with iced chocolate cake, advance and dismiss the ending. One Undo followed by one Redo must restore the chosen cake, ending board and dismissal. Repeat across reload, rearrangement, divergent play and story switches. Open an earlier chapter through its checked goals. Verify the red **Restart from this chapter** confirmation has no chapter number. Cancel and check that play and the viewed reading are intact, then confirm and verify the original arrival.
3. **Revision recovery.** Try a prose edit, inserted or reordered chapter, reused name, changed recipe, removed optional result, changed exclusive choice, deleted chapter and failed checkpoint. Verify silent fallback even with lost progress. Check that recovery cannot award a synthetic undo step or destroy the last good save.
4. **Authoring.** Check edit → undo to clean, a publication conflict and a manual checkpoint jump. Editing alone must leave the inventory and published play history untouched.
5. **Budget and responsiveness.** Repeat the size scenarios across shipped stories. Time load, undo, redo and save on desktop and iOS. Exercise quota failure with drafts present. Follow the [engineering guidance](../docs/engineering.md) for focused tests and retain only concise outcomes.
