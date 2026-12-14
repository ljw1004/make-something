import assert from 'node:assert/strict';
import test from 'node:test';
import {slipDrop} from '../src/web/drop-slip.ts';

const solid = [{x:0, y:0, width:1, height:1}];
const tile = (x: number, y: number, width = 100, height = 100, mask = solid) =>
  ({rect:{x, y, width, height}, mask:() => mask});
const board = {x:0, y:0, width:400, height:400};
const left = {x:-1, y:0};
const moved = tile(150, 150, 40, 40);

test('slip stops at 30% overlap and favours the return direction in clear space', () => {
  const square = tile(150, 150, 50, 50);
  const point = slipDrop(square, [square], board, left)!;
  assert.ok(Math.abs(point.x - 115) < .02);
  assert.equal(point.y, 150);
  for (const dx of [28, 29]) assert.equal(slipDrop(moved, [tile(150 + dx, 150, 40, 40)], board, left), undefined);
});

test('slip measures the smaller artwork in either drag direction, even on equal tiles', () => {
  const band = tile(150, 150, 100, 100, [{x:0, y:.375, width:1, height:.25}]);
  const square = tile(150, 150);
  for (const [dragged, receiver] of [[band, square], [square, band]]) {
    const point = slipDrop(dragged, [receiver], board, left)!;
    assert.ok(Math.abs(point.x - 80) < .02);
    assert.equal(point.y, 150);
  }
});

test('an edge or an occupied return path takes priority over the direction back', () => {
  const corner = tile(0, 0, 40, 40);
  const edge = slipDrop(corner, [corner], board, left)!;
  assert.ok(edge.x >= 0 && edge.y >= 0 && Math.hypot(edge.x, edge.y) <= 40);
  const clear = slipDrop(moved, [moved, tile(50, 150)], board, left)!;
  assert.ok(clear.x >= moved.rect.x - 1e-7);
});

test('only the nearest qualifying item sets the required movement', () => {
  const moved = tile(150, 150);
  const tiny = tile(195, 195, 10, 10);
  const other = tile(195, 150);
  assert.ok(slipDrop(moved, [other], board, left));
  // The nearest piece stays completely buried even at the limit. Give a short response.
  const end = slipDrop(moved, [other, tiny], board, left)!;
  assert.ok(Math.abs(Math.hypot(end.x-150, end.y-150) - 10) < .01);
});

test('a mismatched pair can use a full tile of travel, even for a partial uncovering', () => {
  const larger = tile(140, 140, 60, 60);
  const huge = tile(125, 125, 90, 90);
  for (const [a,b] of [[moved,larger],[larger,moved]]) {
    const end = slipDrop(a, [b], board, left)!;
    assert.ok(Math.abs(a.rect.x - end.x - 38) < .02);
    assert.equal(end.y, a.rect.y);
  }
  for (const [a,b] of [[moved,huge],[huge,moved]]) {
    const end = slipDrop(a, [b], board, left)!;
    assert.ok(Math.abs(Math.hypot(a.rect.x - end.x, a.rect.y - end.y) - 40) < .02);
  }
});

test('irregular artwork can share a bounding box without triggering a slip', () => {
  const topHalf = [{x:0, y:0, width:1, height:.5}];
  const bottomHalf = [{x:0, y:.5, width:1, height:.5}];
  const upper = tile(150, 150, 100, 80, topHalf);
  assert.equal(slipDrop(upper, [tile(150, 150, 100, 80, bottomHalf)], board, left), undefined);
  const point = slipDrop(upper, [upper], board, {x:0,y:-1})!;
  assert.equal(point.y, 118);
});

test('an ordinary hotspot drop can slip only to a centre within its receiving shape', () => {
  const smallCircle = {x:150, y:150, width:40, height:40, circular:true};
  const partial = slipDrop(moved, [moved], board, left, smallCircle)!;
  const travel = Math.hypot(partial.x-150, partial.y-150);
  assert.ok(travel > 19.98 && travel <= 20.001);
  const station = {x:170, y:130, width:80, height:80, circular:true};
  const slipped = slipDrop(moved, [moved], board, left, station)!;
  assert.ok(Math.hypot(slipped.x + 20 - 210, slipped.y + 20 - 170) <= 40 + 1e-7);
});

test('an unsuccessful station drop gives a short slide even without another piece', () => {
  assert.equal(slipDrop(moved, [], board, left), undefined);
  assert.deepEqual(slipDrop(moved, [], board, left, board), {x:134, y:150});
  const edge = tile(1, 150, 40, 40);
  const end = slipDrop(edge, [], board, left, board)!;
  assert.ok(end.x >= 0 && Math.abs(Math.hypot(end.x-1,end.y-150)-16) < .01);
});

test('thin crossings respond to the tile centres or an off-centre grip aimed at the receiver', () => {
  const bar = tile(150, 150, 80, 80, [{x:0,y:.4,width:1,height:.2}]);
  const stem = (x: number) => tile(x, 150, 80, 80, [{x:.4,y:0,width:.2,height:1}]);
  // Each crossing covers the same 20% of the smaller drawing.
  const end = slipDrop(bar, [stem(155)], board, left)!;
  assert.deepEqual(end, {x:118, y:150});
  assert.equal(slipDrop(bar, [stem(175)], board, left, undefined, {x:190,y:190}), undefined);
  assert.deepEqual(slipDrop(bar, [stem(175)], board, left, undefined, {x:215,y:190}), {x:118,y:150});
});

test('a large board-fitted item can slide along an edge station even when its centre cannot fit', () => {
  const station = {x:320,y:100,width:80,height:100};
  const end = slipDrop(tile(200, 100, 200, 100), [], board, left, station)!;
  assert.equal(end.x, 200);
  assert.equal(Math.abs(end.y-100), 16);
});

test('crossing the coverage threshold by a pixel keeps a direct attempt crisp', () => {
  const bar = tile(150, 150, 100, 100, [{x:0,y:.35,width:1,height:.3}]);
  // Move a vertical stem past the end of the bar. Both drops point
  // into its centre, and going straight back exposes the crossing.
  const wide = (x: number) => tile(x, 150, 100, 100, [{x:.3,y:0,width:.4,height:1}]);
  for (const x of [189, 190, 191]) {
    const end = slipDrop(bar, [wide(x)], board, left, undefined, {x:240,y:200});
    assert.deepEqual(end, {x:118,y:150});
  }
});
