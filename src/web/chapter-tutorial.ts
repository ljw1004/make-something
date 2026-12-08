import type {Story} from '../story/types.ts';
import {act, type State} from '../engine/game.ts';
import {planChapter} from '../engine/chapter-plan.ts';
import {completesHotspotTutorial} from '../engine/tutorial.ts';
import type {TutorialCompletion} from './tutorial-progress.ts';

/** The planned route selects a hotspot chapter. Book targets come from the player's actual discoveries. */
export function chooseChapterLesson(story: Story, entry: State, done: TutorialCompletion) {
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
  return done.encyclopediaDone ? 'none' : 'encyclopedia';
}
