import {test} from 'node:test';
import assert from 'node:assert/strict';
import {placePartnerTooltips} from '../src/web/partner-tooltip-layout.ts';

const box = (top: number) => ({top, bottom:top + 10, left:0, right:20});

test('secondary tooltips consider later items before committing to a top placement', () => {
  const main = box(0);
  const first = [box(20), box(40)];
  const second = [box(20), box(60)];
  const third = [box(60)];
  assert.deepEqual(placePartnerTooltips([[main], first, second, third]), [main, first[1], second[0], third[0]]);
});

test('protecting the main banner outranks secondary overlap, then top wins ties', () => {
  const main = box(0);
  const conflict = [box(9), box(30)];
  const fixed = [box(30)];
  const clear = [box(70), box(90)];
  assert.deepEqual(placePartnerTooltips([[main], conflict, fixed, clear]), [main, conflict[1], fixed[0], clear[0]]);
});
