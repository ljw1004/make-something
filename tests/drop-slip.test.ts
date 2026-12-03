import assert from 'node:assert/strict';
import test from 'node:test';
import {slipDrop} from '../src/web/drop-slip.ts';

const solid = [{x:0, y:0, width:1, height:1}];
const tile = (x: number, y: number, width = 100, height = 100, mask = solid) =>
  ({rect:{x, y, width, height}, mask:() => mask});
const board = {x:0, y:0, width:400, height:400};
const left = {x:-1, y:0};
const moved = tile(150, 150, 40, 40);

test('slip stops at 30% of the lower item and favours the return direction in clear space', () => {
  const point = slipDrop(moved, [moved], board, left)!;
  assert.ok(Math.abs(point.x - 122) < .02);
  assert.equal(point.y, 150);
  for (const dx of [28, 29]) assert.equal(slipDrop(moved, [tile(150 + dx, 150, 40, 40)], board, left), undefined);
});

test('an edge or an occupied return path takes priority over the direction back', () => {
  const corner = tile(0, 0, 40, 40);
  const edge = slipDrop(corner, [corner], board, left)!;
  assert.ok(edge.x >= 0 && edge.y >= 0 && Math.hypot(edge.x, edge.y) <= 32);
  const clear = slipDrop(moved, [moved, tile(50, 150)], board, left)!;
  assert.ok(clear.x >= moved.rect.x - 1e-7);
});

test('only the nearest qualifying item sets the required movement', () => {
  const moved = tile(150, 150);
  const tiny = tile(195, 195, 10, 10);
  const other = tile(195, 150);
  assert.ok(slipDrop(moved, [other], board, left));
  assert.equal(slipDrop(moved, [other, tiny], board, left), undefined);
});

test('irregular artwork can share a bounding box without triggering a slip', () => {
  const topHalf = [{x:0, y:0, width:1, height:.5}];
  const bottomHalf = [{x:0, y:.5, width:1, height:.5}];
  const upper = tile(150, 150, 100, 80, topHalf);
  assert.equal(slipDrop(upper, [tile(150, 150, 100, 80, bottomHalf)], board, left), undefined);
  const point = slipDrop(upper, [upper], board, {x:0,y:-1})!;
  assert.ok(Math.abs(point.y - 122) < .02);
});

test('an ordinary hotspot drop can slip only to a centre within its receiving shape', () => {
  const smallCircle = {x:150, y:150, width:40, height:40, circular:true};
  assert.equal(slipDrop(moved, [moved], board, left, smallCircle), undefined);
  const station = {x:170, y:130, width:80, height:80, circular:true};
  const slipped = slipDrop(moved, [moved], board, left, station)!;
  assert.ok(Math.hypot(slipped.x + 20 - 210, slipped.y + 20 - 170) <= 40 + 1e-7);
});
