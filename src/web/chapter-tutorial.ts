import type {Story} from '../story/types.ts';
import {act, type State} from '../engine/game.ts';
import {localClosure} from '../engine/analysis.ts';
import {browserItemText} from '../story/text-only.ts';
import {planChapter} from '../engine/chapter-plan.ts';
import {completesHotspotTutorial} from '../engine/tutorial.ts';
import type {TutorialCompletion} from './tutorial-progress.ts';

/** The planned route selects a hotspot chapter. Book targets come from the player's actual discoveries. */
export function chooseChapterLesson(story: Story, entry: State, done: TutorialCompletion, goalsOpened: boolean) {
  if (!done.hotspotDone) {
    let state: State = {...entry, actions:[]};
    try {
      for (const action of planChapter(story, state).actions) {
        if (completesHotspotTutorial(action) && state.tokens[action.a]?.chapter === entry.chapter &&
            state.tokens[action.b]?.chapter === entry.chapter) return 'hotspot';
        state = act(story, state, action);
      }
    } catch { /* An unfinished live draft may have no route to its goals. */ }
  }
  if (!goalsOpened) return 'options';
  if (!done.encyclopediaDone) {
    // Reserve optional discoveries too, even when their ingredients are on an earlier board.
    const possible = localClosure(story, entry, true);
    for (const [id, slots] of possible) {
      if (!entry.tokens[id] && story.items[id]?.wonders.some(wonder => wonder.divided &&
          wonder.requires.every(slot => slots.has(slot)) && browserItemText(wonder.encyclopedia))) return 'encyclopedia';
    }
  }
  return 'none';
}
