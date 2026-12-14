import assert from 'node:assert/strict';
import {checkpoint} from '../../src/debug/checkpoint.ts';
import {act, availableTokens, legalActions, recipeFor, type State} from '../../src/engine/game.ts';
import {isFixed} from '../../src/engine/fixed-items.ts';
import type {Story} from '../../src/story/types.ts';

export function dismiss(story: Story, state: State) {
  while (state.pending.length) state = act(story, state, {type:'dismiss'});
  return state;
}

/** Stop advancing at Rain, oceans and tides. Only combine pieces on that panel. */
export function crowd(story: Story, bringForward: boolean) {
  let state = dismiss(story, checkpoint(story, 1));
  const movable = (s: State) => availableTokens(s).filter(t => !isFixed(story, t));
  const older = movable(state).filter(t => t.chapter === 0);
  if (bringForward) {
    // A row at each end leaves the arrival supplies in the middle.
    older.forEach(({id}, i) => {
      state = act(story, state, {type:'move', item:id, chapter:1, x:12 + 94 * (i % 4), y:i < 4 ? 65 : 680});
    });
  }
  const count = (s: State) => movable(s).filter(t => t.chapter === 1).length;
  let peak = state, combinations = 0;
  // Take optional branches before either input retires. Then favour keeping
  // pieces on the board and opening up further combinations.
  const optional = new Set(['Trench','Rainbow','Snowfall','Night vision','Watering place']);
  const uses = (id: string) => story.recipes.filter(r => r.a.ref.id === id || r.b?.ref.id === id).length;
  for (;;) {
    const choices = legalActions(story,state).filter(a => a.b && a.a < a.b &&
      state.tokens[a.a].chapter === 1 && state.tokens[a.b].chapter === 1);
    if (!choices.length) break;
    const candidates = choices.map(action => {
      const recipe = recipeFor(story, state, action)!;
      const next = act(story, state, action);
      const early = recipe.source.line < story.chapters[2].source.line;
      return {next, early, extra:optional.has(story.items[recipe.result.id].name), size:count(next), uses:uses(recipe.result.id)};
    });
    candidates.sort((a,b) => Number(b.early)-Number(a.early) || Number(b.extra)-Number(a.extra) ||
      b.size-a.size || b.uses-a.uses);
    state = dismiss(story, candidates[0].next);
    combinations++;
    if (count(state) > count(peak)) peak = state;
  }
  assert.equal(state.chapter, 1);
  if (bringForward) {
    // Upper bound for this checkpoint: even keeping every ingredient forever
    // cannot produce more distinct results. No new fixed stations are available.
    const possible = new Set(movable(checkpoint(story, 1)).map(t => t.id));
    const initial = possible.size;
    for (let before = -1; before !== possible.size;) {
      before = possible.size;
      for (const r of story.recipes) {
        if (!r.hotspot && r.b && possible.has(r.a.ref.id) && possible.has(r.b.ref.id)) possible.add(r.result.id);
      }
    }
    assert.equal(legalActions(story,state).length, 0);
    assert.equal(combinations, possible.size - initial, 'route missed a potential discovery');
  }
  return {peak, end:state, combinations, peakCount:count(peak), endCount:count(state)};
}
