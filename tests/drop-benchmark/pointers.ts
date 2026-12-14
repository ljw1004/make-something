import assert from 'node:assert/strict';
import type {Locator, Page} from '@playwright/test';
import type {Point} from '../../src/story/coordinates.ts';
import {containsPoint} from '../../src/web/hotspot-view.ts';
import {fitOnBoard} from '../../src/web/board-geometry.ts';
import {centre, distance, Results} from './sweep.ts';
import type {Board} from './boards.ts';

const item = (page: Page, id: string) => page.locator(`[data-item="${id}"]`);

async function drag(page: Page, from: Point, to: Point) {
  await page.mouse.move(from.x,from.y);
  await page.mouse.down();
  await page.mouse.move(to.x,to.y,{steps:3});
  await page.mouse.up();
}

/** Handpicked first-time mistakes and previously successful gestures. */
export async function attempt(page: Page, results: Results, name: string, source: string, target: string) {
  const el = item(page,source);
  const before = await el.boundingBox();
  assert.ok(before);
  const from = centre(before);
  assert.equal(await page.evaluate(p=>document.elementFromPoint(p.x,p.y)?.closest<HTMLElement>('[data-item]')?.dataset.item,from),source);
  const to = centre((await item(page,target).boundingBox())!);
  await drag(page,from,to);
  const end = await el.boundingBox();
  assert.ok(end);
  results.add(name,distance(centre(end),to));
}

/** A useful placement should stay put and still accept its partner. */
export async function makeYoghurt(page: Page, first: 'Milk' | 'Yoghurt starter') {
  const shelf = page.locator('[data-hotspot="name:Warm shelf"]');
  const ingredient = item(page,'name:'+first);
  const partner = item(page,first==='Milk' ? 'name:Yoghurt starter' : 'name:Milk');
  const target = centre((await shelf.boundingBox())!);
  await drag(page,centre((await ingredient.boundingBox())!),target);
  assert.ok(distance(centre((await ingredient.boundingBox())!),target)<5, first+' slipped off the Warm shelf');
  const adjusted = {x:target.x-25,y:target.y+8};
  await drag(page,centre((await ingredient.boundingBox())!),adjusted);
  assert.ok(distance(centre((await ingredient.boundingBox())!),adjusted)<5, first+' slipped while adjusting it on the Warm shelf');
  await partner.dragTo(ingredient);
  await item(page,'name:Unstrained yoghurt').waitFor();
}

export async function retries(page: Page, results: Results) {
  const waters = page.locator('[data-hotspot="name:Waters of the deep"]');
  const space = page.locator('[data-hotspot="name:Void"]');
  const next = page.getByRole('button',{name:'Continue',exact:true});
  const fire = item(page,'name:Fire'), world = item(page,'id:primordial-world');
  await item(page,'name:Air').dragTo(waters);
  await next.click();
  await fire.dragTo(space);
  await next.click();
  await item(page,'name:Earth').dragTo(space,{targetPosition:{x:215,y:64}});
  await next.click();
  // The expanded Waters under Void can still make Stars. Exhaust that first.
  await fire.dragTo(waters,{targetPosition:{x:40,y:40}});
  await item(page,'name:Stars').waitFor();
  const rect = (await space.boundingBox())!;
  const bare = {x:rect.x+31,y:rect.y+36.5};
  await drag(page,centre((await fire.boundingBox())!),bare);
  results.add('Retry / Fire into Void',distance(bare,centre((await fire.boundingBox())!)));
  await item(page,'name:Sun').dragTo(world);
  await item(page,'name:Light').waitFor();
  await attempt(page,results,'Retry / Sun onto Proto-Earth','name:Sun','id:primordial-world');
}

// Sample the centre first, then try exposed strips if another piece is on top.
function pickup(tile: Element) {
  const r = tile.getBoundingClientRect();
  for (const u of [.5,.25,.75,.1,.9]) for (const v of [.5,.25,.75,.1,.9]) {
    const x = r.x+u*r.width, y = r.y+v*r.height;
    if (document.elementFromPoint(x,y)?.closest('[data-item]') === tile) return {x,y};
  }
}

async function reposition(page: Page, el: Locator, target: Point) {
  const pick = await el.evaluate(pickup);
  if (!pick) return 'blocked';
  const start = centre((await el.boundingBox())!);
  await page.mouse.move(pick.x,pick.y);
  await page.mouse.down();
  await page.mouse.move(pick.x+target.x-start.x,pick.y+target.y-start.y,{steps:3});
  const diverted = await page.locator('.will-create,.will-place').count();
  // Cancel unintended recipes so subsequent moves have the same inventory.
  if (diverted) await page.evaluate(()=>window.dispatchEvent(new Event('blur')));
  await page.mouse.up();
  if (diverted) return 'diverted';
  return distance(centre((await el.boundingBox())!),target);
}

/** Clear the upper two thirds. Overlap and arbitrary positions inside the band are fine. */
export async function heap(page: Page, board: Board, compact: boolean) {
  const {bounds} = board;
  const line = bounds.y + bounds.height*2/3;
  const pieces = board.tiles.filter(t=>t.item).sort((a,b)=>b.zIndex-a.zIndex);
  const top = (piece: typeof pieces[number]) => Math.min(...piece.parts.map(p=>p.y*piece.rect.height));
  const pending = pieces.filter(t=>t.rect.y+top(t)<line);
  const summary: string[] = [];
  const label = compact ? 'Tight heap' : 'Loose heap';
  for (const pass of [1,2]) {
    let blocked = 0, diverted = 0, moved = 0, slipped = 0, spilled = 0;
    for (const [i,piece] of pending.entries()) {
      const el = item(page,piece.item!);
      if ((await el.boundingBox())!.y+top(piece)>=line) continue;
      // Aim at a small patch, or scatter across the band. Vary aim on retry.
      const {width,height} = piece.rect;
      const u = ((i*7+pass*3)%17)/16, v = ((i*5+pass*4)%13)/12;
      const rangeX = compact ? 48 : bounds.width-width-4;
      const rangeY = compact ? 48 : bounds.height/3-height-4;
      const target = {x:bounds.x+bounds.width/2+(u-.5)*rangeX,y:line+bounds.height/6+(v-.5)*rangeY};
      const outcome = await reposition(page,el,target);
      if (outcome==='blocked') { blocked++; continue; }
      if (outcome==='diverted') { diverted++; continue; }
      moved++;
      if (outcome>=5) slipped++;
      if ((await el.boundingBox())!.y+top(piece)<line) spilled++;
    }
    const positions = await Promise.all(pieces.map(t=>item(page,t.item!).boundingBox()));
    const inside = positions.filter((r,i)=>r && r.y+top(pieces[i])>=line).length;
    assert.equal(inside+blocked+diverted+spilled,pieces.length,'an unintended piece moved');
    summary.push(`${label}, pass ${pass}: ${inside}/${pieces.length} inside, ${moved} drops, ${slipped} slid ≥5px, ${spilled} outside, ${blocked} blocked, ${diverted} diverted`);
    if (inside===pieces.length) break;
  }
  const points = await Promise.all(pieces.map(t=>item(page,t.item!).evaluate(pickup)));
  summary.push(`${label}: ${points.filter(Boolean).length}/${pieces.length} pieces with a sampled pickup point afterwards`);
  return summary;
}

/** Keep all previous moves. Use the nearest free cell in a five-column grid.
 * Try exposed pickup points, and count any piece we cannot reach or place. */
export async function arrange(page: Page, board: Board) {
  const {bounds} = board;
  const cells = Array.from({length:50},(_,i)=>({x:41+77*(i%5), y:54+76*Math.floor(i/5)}));
  const targets = board.tiles.filter(t=>t.item).map(t=>{
    const start = centre(t.rect);
    cells.sort((a,b)=>distance(a,start)-distance(b,start));
    const cell = cells.shift()!;
    const {width,height} = t.rect;
    const fitted = fitOnBoard(cell.x-width/2,cell.y-height/2,width,height,bounds);
    return {id:t.item!,target:centre({...fitted,width,height})};
  });
  const summary: string[] = [];
  for (const pass of [1,2]) {
    let already = 0, unreachable = 0, diverted = 0;
    for (const {id,target} of targets) {
      const el = item(page,id);
      const start = centre((await el.boundingBox())!);
      if (distance(start,target)<5) { already++; continue; }
      const outcome = await reposition(page,el,target);
      if (outcome==='blocked') unreachable++;
      if (outcome==='diverted') diverted++;
    }
    const errors = await page.evaluate(targets=>targets.map(({id,target})=>{
      const r = document.querySelector(`[data-item="${id}"]`)!.getBoundingClientRect();
      return Math.hypot(r.x+r.width/2-target.x,r.y+r.height/2-target.y);
    }),targets);
    summary.push(`Grid of ${targets.length}, pass ${pass}: ${errors.filter(e=>e<5).length} within 5px at end (${already} already there), ${unreachable} without pickup, ${diverted} diverted, worst miss ${Math.max(...errors).toFixed(1)}px`);
  }
  return summary;
}

// Reproduce observed releases exactly on the 390×844 boards. The two Shovel
// drops straddle 30% painted overlap despite being just one CSS pixel apart.
const crossings = [
  {story:'mars',chapter:3,source:'shovel',target:'fabric',from:{x:71,y:387},to:{x:294,y:401}},
  {story:'mars',chapter:3,source:'shovel',target:'fabric',from:{x:71,y:387},to:{x:295,y:401}},
  {story:'2cv',chapter:6,source:'petrol-dipstick',target:'petrol-line',from:{x:357,y:301},to:{x:297,y:618}},
  {story:'2cv',chapter:8,source:'manifold',target:'exhaust-pipe',from:{x:151,y:449},to:{x:251,y:646}},
  {story:'2cv',chapter:29,source:'cross-link',target:'wiper-blade',from:{x:205,y:561},to:{x:131,y:567}},
  {story:'2cv',chapter:35,source:'wiring-loom',target:'lighting-stalk',from:{x:149,y:411},to:{x:204,y:604}},
];

export async function checkCrossings(page: Page, results: Results, board: Board, story: string, chapter: number, reset: () => Promise<void>) {
  const cases = crossings.filter(c=>c.story===story && c.chapter===chapter);
  for (const [i,{source,target,from,to}] of cases.entries()) {
    if (i) await reset();
    const el = item(page,'id:'+source);
    const start = (await el.boundingBox())!;
    const receiver = (await item(page,'id:'+target).boundingBox())!;
    assert.ok(containsPoint(receiver,to), target+' moved away from the release');
    await page.mouse.move(from.x,from.y);
    await page.mouse.down();
    await page.mouse.move(to.x,to.y,{steps:7});
    assert.ok(await el.evaluate(e=>e.classList.contains('dragging')), source+' was not picked up');
    assert.equal(await page.locator('.will-create,.will-place').count(),0, source+' now has a useful drop');
    const release = fitOnBoard(start.x+to.x-from.x,start.y+to.y-from.y,start.width,start.height,board.bounds);
    await page.mouse.up();
    results.add(`Pointer / ${source} onto ${target} at ${to.x},${to.y}`,distance((await el.boundingBox())!,release));
  }
}
