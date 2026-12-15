// Run with node "archive/2026.12.12 2cv study/check-inventory.mjs" from the repository root.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { parseStory } from '../../src/story/parser.ts';
import { choices, choose, itemName, startAdventure } from '../../src/playtest/adventure.ts';
import { availableTokens, recipeFor } from '../../src/engine/game.ts';

const story = parseStory(readFileSync(new URL('../../stories/2cv/2cv.md', import.meta.url), 'utf8'), { id: '2cv' });
// Physical requirements independent of the recipe fates. Each of these supplies
// stays after its first fitting only. The second wheel is the spare in the boot.
const usedTwice = new Set(['sealed-piston', 'piston-pin', 'finned-barrel', 'shimmed-head', 'road-wheel']
  .map(name => 'id:' + name));
// Each loose fitting must still work after either of the others goes on.
const independent = {
  'id:doors-and-windows': {
    receivers: ['front-door', 'panel-with-window', 'panel-with-latch', 'glazed-panel-with-latch',
      'hanging-door', 'hanging-door-with-window', 'hanging-door-with-latch'],
    parts: ['middle-pillar', 'folding-window', 'door-latch'],
  },
  'id:electrical-system': {
    receivers: ['wiring-loom', 'loom-with-lamp', 'loom-with-lamp-and-horn', 'loom-with-horn',
      'regulated-loom', 'loom-with-rear-lamp', 'loom-with-controls'],
    parts: ['regulator', 'horn-control', 'number-plate-lamp'],
  },
  'id:dashboard-and-heater': {
    receivers: ['dashboard-shelf', 'shelf-with-instruments', 'shelf-with-switches', 'shelf-with-heater',
      'dashboard-with-instruments', 'heated-shelf-with-switches', 'heated-shelf-with-wipers'],
    parts: ['switch-panel', 'warm-air-supply', 'speedometer-and-wipers'],
  },
};
const covered = new Set();
let moves = 0;

function board(state) {
  return availableTokens(state).filter(t => t.chapter === state.chapter).map(t => t.id).sort();
}

function checkChapter(entry) {
  const seen = new Set();
  let next;
  function visit(game, remaining, path) {
    const { state, frame } = game;
    const items = board(state);
    const where = 'Chapter ' + (state.chapter + 1) + ' / ' + path.join(' / ');
    if (frame.phase === 'complete') {
      const expected = [path.at(-1)];
      if (story.chapters[state.chapter].id === 'id:wheels-and-jack') expected.push('id:road-wheel');
      assert.deepEqual(items, expected.sort(), where);
      return;
    }
    // Independent fits can converge. Layout and popup history do not affect
    // these two-part joins. Check every incoming move before merging paths.
    const key = JSON.stringify([items, state.achieved.slice().sort(), [...remaining]]);
    if (seen.has(key)) return;
    seen.add(key);
    const menu = choices(story, state);
    const fits = independent[story.chapters[state.chapter].id];
    if (fits) {
      const receiver = items.find(id => fits.receivers.includes(id.slice(3)));
      for (const part of items.filter(id => fits.parts.includes(id.slice(3)))) {
        assert(receiver, where);
        assert(menu.some(a => a.a === part && a.b === receiver), where + ' / missing ' + part + ' on ' + receiver);
      }
    }
    for (const [index, action] of menu.entries()) {
      const recipe = recipeFor(story, state, action);
      const result = recipe.result.id;
      const expected = new Set(items);
      const left = new Set(remaining);
      for (const input of [action.a, action.b]) {
        if (!left.delete(input)) expected.delete(input);
      }
      expected.add(result);
      const after = choose(story, game, frame.step, index + 1);
      assert.deepEqual(board(after.state), [...expected].sort(),
        where + ' / ' + action.a + ' + ' + action.b + ' -> ' + result);
      if (result === 'id:platform-without-wheel-nuts') {
        assert.equal(itemName(story, after.state, 'id:road-wheel'), 'Spare wheel');
      }
      moves++;
      covered.add(recipe.id);
      visit(after, left, [...path, result]);
      // Keep the final board observable above, then advance one representative
      // route through the text player's normal chapter transition.
      if (!next && after.frame.phase === 'complete') {
        next = { game: choose(story, { ...game, mode: 'story' }, frame.step, index + 1), remaining: left };
      }
    }
  }
  visit({ ...entry.game, mode: 'chapter' }, entry.remaining, []);
  assert(next, 'No terminal inventory for chapter ' + (entry.game.state.chapter + 1));
  return next;
}

let entry = { game: startAdventure(story), remaining: usedTwice };
while (entry.game.frame.phase === 'choose') entry = checkChapter(entry);
assert.deepEqual(entry.remaining, new Set());
assert.deepEqual(availableTokens(entry.game.state).map(t => t.id), ['id:citroen-2cv-1952']);
assert.deepEqual(covered, new Set(story.recipes.map(r => r.id)));
console.log('Inventory checked after ' + moves + ' moves across ' + covered.size + ' recipes.');
