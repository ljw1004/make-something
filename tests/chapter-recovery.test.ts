import {test} from 'node:test';
import assert from 'node:assert/strict';
import {catalogueStoryStatus, chapterCombinationCount} from '../src/web/chapter-recovery.ts';

const hasStarted = (state: unknown, chapterSession?: unknown) => catalogueStoryStatus(JSON.stringify({state,chapterSession})).canContinue;

test('carousel labels new, move-only and legacy first-chapter saves by actual combinations', () => {
  const move = {type:'move'}, combo = {type:'combine'};
  assert.deepEqual(catalogueStoryStatus(null), {canContinue:false, earlierEntry:false});
  assert.equal(catalogueStoryStatus('invalid JSON').earlierEntry, false);
  assert.equal(catalogueStoryStatus(JSON.stringify({state:{chapter:0}})).earlierEntry, true);
  assert.equal(catalogueStoryStatus(JSON.stringify({state:{chapter:1}, entryTracked:true})).earlierEntry, false);
  assert.equal(hasStarted(null), false);
  assert.equal(hasStarted({chapter:-1, actions:[combo]}), false);
  assert.equal(hasStarted({chapter:0, actions:[move]}, {movement:true}), false);
  assert.equal(hasStarted({chapter:0, actions:[move]}, {combined:false}), false);
  assert.equal(hasStarted({chapter:0, actions:[move]}, {combined:true}), true);
  assert.equal(hasStarted({chapter:0, actions:[move, combo]}, {moved:true}), true);
  assert.equal(hasStarted({chapter:0, actions:[combo, {type:'advance'}, move]}), false);
});
test('older sessions recover the current chapter count from history or the surviving combination flag', () => {
  const combine = {type:'combine'};
  const state = {actions:[combine, {type:'advance'}, combine, {type:'move'}, combine]};
  assert.equal(chapterCombinationCount(state, {combined:true}), 2);
  assert.equal(chapterCombinationCount({actions:[]}, {combined:true}), 1);
  assert.equal(chapterCombinationCount({actions:[]}, {combinations:2}), 2);
});
test('later or completed chapters continue even without a current chapter combination', () => {
  assert.equal(hasStarted({chapter:1, completed:false, actions:[]}, {combined:false}), true);
  assert.equal(hasStarted({chapter:0, completed:true, actions:[]}, {combined:false}), true);
});
