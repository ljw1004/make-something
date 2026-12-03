import type {Story} from '../story/types.ts';
import type {State} from '../engine/types.ts';
import {act, newGame} from '../engine/game.ts';
import {planChapter} from '../engine/chapter-plan.ts';

/** Developer-only dependency planner. Every checkpoint is a replay of real legal actions. */
export function checkpoint(story: Story, target: number, initial?: State): State {
  if (!Number.isInteger(target) || target < 0 || target > story.chapters.length) throw new Error('Checkpoint chapter is out of range.');
  let state = initial ? structuredClone(initial) : newGame(story);
  while (state.chapter < target && !state.completed) {
    state = act(story, planChapter(story, state), {type:'advance'});
  }
  return state;
}
