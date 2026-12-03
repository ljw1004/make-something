import type {Story} from '../story/types.ts';
import {act, recipeFor, type State} from '../engine/game.ts';
import {planChapter} from '../engine/chapter-plan.ts';
import {completesHotspotTutorial} from '../engine/tutorial.ts';
import {browserReadings} from './item-readings.ts';
import type {TutorialProgress, TutorialKind} from './tutorial-progress.ts';

/** Consider only the successful route. Speculative branches and prior chapters teach nothing. */
export function chooseChapterLesson(story: Story, entry: State, progress: TutorialProgress): TutorialKind | 'none' {
  const done = progress.completion;
  const goals = !done.goalsDone && story.chapters[entry.chapter].goals.length > 0;
  const reminder = done.encyclopediaDone && !done.encyclopediaReminderDone && progress.reminderReady;
  if (!done.hotspotDone || !done.encyclopediaDone || reminder) {
    let state: State = {...entry, actions: []};
    let readable = false;
    try {
      for (const action of planChapter(story, state).actions) {
        const result = action.type === 'combine' && recipeFor(story, state, action)?.result.id;
        if (!done.hotspotDone && completesHotspotTutorial(action) &&
            state.tokens[action.a]?.chapter === entry.chapter && state.tokens[action.b]?.chapter === entry.chapter) return 'hotspot';
        state = act(story, state, action);
        if (result && state.tokens[result]?.chapter === entry.chapter &&
            (!reminder || progress.differentEntry(result)) &&
            browserReadings(story, state, result).some(reading => reading.encyclopedia.trim())) readable = true;
      }
    } catch { /* An unfinished live draft may have no route to its goals. */ }
    if (readable && !done.encyclopediaDone) return 'encyclopedia';
    if (readable && reminder && !goals) return 'encyclopedia-reminder';
  }
  return goals ? 'goals' : 'none';
}
