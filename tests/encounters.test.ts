import { test } from 'node:test';
import assert from 'node:assert/strict';
import { parseStory } from '../src/story/parser.ts';
import { act, newGame, replay } from '../src/engine/game.ts';
import { captureChapter } from '../src/web/chapter-session.ts';
import type { State } from '../src/engine/types.ts';
import type { Story } from '../src/story/types.ts';

const text = `# Encounters
## First
First introduction.
**Goals**
- Make flour -- Flour
**Items**
- Grain
- Stone
**Combinations**
- Grain [transform] + Stone [consume] -> Flour

## Second
Second introduction.
**Goals**
- Finish -- Bread
**Items**
- Water
**Combinations**
- Flour [preserve] + Water [preserve] -> Bread
`;
const parse = (source = text) => parseStory(source, { id: 'encounters' });
const dismiss = (story: Story, original: State) => {
  let state = original;
  while (state.pending.length) state = act(story, state, { type: 'dismiss' });
  return state;
};
function second(story = parse()) {
  let state = act(story, newGame(story), { type: 'combine', a: 'name:Grain', b: 'name:Stone' });
  return act(story, dismiss(story, state), { type: 'advance' });
}
const encounters = (state: State) => Object.fromEntries(Object.values(state.tokens).map(t => [t.id, t.firstSeen]));

test('encounter chapter and order survive retirement, carry, placement, replay and chapter reset', () => {
  const story = parse(), entry = newGame(story), state = second(story);
  assert.equal(state.tokens['name:Grain'].status, 'transform');
  assert.equal(state.tokens['name:Stone'].status, 'consume');
  assert.equal(state.tokens['name:Flour'].chapter, 1);
  assert.equal(state.tokens['name:Flour'].firstSeen?.chapter, 0);
  assert.equal(state.tokens['name:Water'].firstSeen?.chapter, 1);
  assert.deepEqual(Object.values(state.tokens).map(t => t.firstSeen?.order), [0, 1, 2, 3]);
  const session = captureChapter(state);
  const moved = act(story, state, { type: 'move', item: 'name:Water', chapter: 0, x: 30, y: 50 });
  const made = act(story, moved, { type: 'combine', a: 'name:Flour', b: 'name:Water' });
  assert.equal(made.tokens['name:Bread'].chapter, 0, 'the result is placed in the old scene');
  assert.equal(made.tokens['name:Bread'].firstSeen?.chapter, 1, 'first encounter follows progression, not placement');
  assert.equal(made.tokens['name:Water'].firstSeen?.chapter, 1);
  const legacy = structuredClone(made);
  for (const token of Object.values(legacy.tokens)) delete token.firstSeen;
  assert.deepEqual(encounters(replay(story, legacy.actions)), encounters(made));
  assert.deepEqual(encounters(session.entry), encounters(state));
  assert.equal(session.entry.tokens['name:Bread'], undefined);
  assert.deepEqual(encounters(newGame(story)), encounters(entry));
});

test('installation never changes the owner or component encounter history', () => {
  const story = parse(`# Box
## First
**Goals**
- Complete -- Box[Motor]
**Items**
- Box (compound)
  - slot: power, accepts Motor
- Motor
`);
  const before = newGame(story);
  const after = act(story, before, { type: 'combine', a: 'name:Motor', b: 'name:Box' });
  assert.equal(after.tokens['name:Motor'].status, 'installed');
  assert.deepEqual(encounters(after), encounters(before));
});
