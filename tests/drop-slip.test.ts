import assert from 'node:assert/strict';
import test from 'node:test';
import {overlapsHotspot} from '../src/web/hotspot-view.ts';
import {rejectHotspot, slipDrop} from '../src/web/drop-slip.ts';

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

test('a rejected drop slides just clear of the circle along the pickup direction', () => {
  const station = {x:120, y:120, width:100, height:100, circular:true};
  const end = rejectHotspot(moved.rect, station, board, {x:-100,y:-100}, [])!;
  assert.ok(Math.abs(end.x - end.y) < .01);
  assert.ok(Math.abs(Math.hypot(170 - end.x - 40, 170 - end.y - 40) - 55) < .01);
});

test('a hotspot slide deflects around a neighbour on the way back', () => {
  const station = {x:110, y:110, width:120, height:120};
  const blocker = tile(60, 145, 50, 50).rect;
  const end = rejectHotspot(moved.rect, station, board, {x:-140,y:0}, [blocker])!;
  const settled = {...moved.rect, ...end};
  assert.ok(end.x < moved.rect.x && end.y !== moved.rect.y);
  assert.ok(!overlapsHotspot(settled, station) && !overlapsHotspot(settled, blocker));
});

test('a crowded rim allows overlap instead of extending the slide or exceeding 45 degrees', () => {
  const station = {x:110, y:110, width:120, height:120};
  const blocker = tile(90, 0, 20, 400).rect;
  const end = rejectHotspot(moved.rect, station, board, {x:-140,y:0}, [blocker])!;
  assert.ok(!overlapsHotspot({...moved.rect, ...end}, station));
  assert.ok(Math.abs(end.y - moved.rect.y) <= moved.rect.x - end.x + 1e-6);
  assert.ok(overlapsHotspot({...moved.rect, ...end}, blocker));
  assert.ok(end.x + moved.rect.width >= station.x - 5.01);
});

test('a crowded hotspot accepts overlap before sliding farther from the centre on any edge', () => {
  const rotate = (r: typeof board) => ({x:400-r.y-r.height, y:r.x, width:r.height, height:r.width});
  let rect = tile(220, 80, 40, 40).rect;
  let station = tile(200, 65, 80, 70).rect;
  let blocker = tile(100, 90, 100, 180).rect;
  let back = {x:-120, y:0};
  for (let i = 0; i < 4; i++) {
    const end = rejectHotspot(rect, station, board, back, [blocker])!;
    const radius = (x: number, y: number) => Math.hypot(x + 20 - 200, y + 20 - 200);
    assert.ok(radius(end.x, end.y) <= Math.max(radius(rect.x, rect.y), radius(rect.x + back.x, rect.y + back.y)));
    assert.ok(!overlapsHotspot({...rect, ...end}, station));
    assert.ok(overlapsHotspot({...rect, ...end}, blocker));
    rect = rotate(rect); station = rotate(station); blocker = rotate(blocker);
    back = {x:-back.y, y:back.x};
  }
});

test('when every exit exceeds the radius, take the smallest excess within 45 degrees', () => {
  const rect = tile(180, 180, 40, 40).rect;
  const station = tile(100, 180, 200, 40).rect;
  const end = rejectHotspot(rect, station, board, {x:20,y:0}, [])!;
  const dx = end.x - rect.x, dy = end.y - rect.y;
  assert.ok(dx >= Math.abs(dy) - 1e-6);
  assert.ok(Math.abs(Math.hypot(dx, dy) - (40 * Math.SQRT2 + 5)) < .02);
});

test('the slide follows the held position when the tile starts partly off the board', () => {
  const station = {x:0, y:100, width:70, height:100};
  const rect = tile(-30, 120, 60, 60).rect;
  const end = rejectHotspot(rect, station, board, {x:1,y:2}, [])!;
  assert.ok(end.x >= 0 && !overlapsHotspot({...rect, ...end}, station));
  assert.ok(Math.abs((end.y - rect.y) - 2 * (end.x - rect.x)) < .01);
});

test('a board edge cannot force a rejection outside the 45 degree limit', () => {
  const rect = tile(0, 140, 40, 40).rect;
  const station = {x:0, y:100, width:80, height:100};
  assert.equal(rejectHotspot(rect, station, board, left, []), undefined);
});

test('a station covering the whole board still gives physical feedback', () => {
  assert.deepEqual(rejectHotspot(moved.rect, board, board, {x:-100,y:0}, []), {x:134, y:150});
});

test('thin crossings respond to the tile centres or an off-centre grip aimed at the receiver', () => {
  const bar = tile(150, 150, 80, 80, [{x:0,y:.4,width:1,height:.2}]);
  const stem = (x: number) => tile(x, 150, 80, 80, [{x:.4,y:0,width:.2,height:1}]);
  // Each crossing covers the same 20% of the smaller drawing.
  const end = slipDrop(bar, [stem(155)], board, left)!;
  assert.deepEqual(end, {x:118, y:150});
  assert.equal(slipDrop(bar, [stem(175)], board, left, {x:190,y:190}), undefined);
  assert.deepEqual(slipDrop(bar, [stem(175)], board, left, {x:215,y:190}), {x:118,y:150});
});

test('a large board-fitted item slides clear of an edge station even when its centre cannot fit', () => {
  const station = {x:320,y:100,width:80,height:100};
  const rect = tile(200, 100, 200, 100).rect;
  const end = rejectHotspot(rect, station, board, left, [])!;
  assert.ok(end.x >= 0 && end.x + rect.width <= station.x);
});

test('crossing the coverage threshold by a pixel keeps a direct attempt crisp', () => {
  const bar = tile(150, 150, 100, 100, [{x:0,y:.35,width:1,height:.3}]);
  // Move a vertical stem past the end of the bar. Both drops point
  // into its centre, and going straight back exposes the crossing.
  const wide = (x: number) => tile(x, 150, 100, 100, [{x:.3,y:0,width:.4,height:1}]);
  for (const x of [189, 190, 191]) {
    const end = slipDrop(bar, [wide(x)], board, left, {x:240,y:200});
    assert.deepEqual(end, {x:118,y:150});
  }
});
