import assert from 'node:assert/strict';
import type {Page} from '@playwright/test';
import {availableTokens, type State} from '../../src/engine/game.ts';
import {isFixed} from '../../src/engine/fixed-items.ts';
import type {Story} from '../../src/story/types.ts';
import {Run} from '../../src/web/history.ts';
import {storyQuery} from '../../src/web/story-document.ts';

/** A fresh Playwright context owns all saves. Restore through the normal player so
 * we measure actual tile sizes, stacking, hotspot hitboxes and browser alpha masks. */
export async function restore(page: Page, story: Story, path: string, state: State, crowd = false) {
  const run = Run.generated(story, state);
  if (crowd) {
    // Use the player's missing-layout recovery to make room for discoveries as
    // they appear. This is one reproducible arrangement, not a recorded player.
    for (const step of run.data.past.slice(run.session.cut)) {
      if (step.result) step.place = [step.result];
    }
  }
  await page.evaluate(async ({path,data,chapterView}) => {
    const {Progress} = await import('../../src/web/persistence.ts');
    const {Run} = await import('../../src/web/history.ts');
    const {storyProgressKey} = await import('../../src/web/progress-keys.ts');
    const {fingerprint} = await import('../../src/web/story-document.ts');
    const {parseStory} = await import('../../src/story/parser.ts');
    const url = new URL(path, location.href).href;
    const text = await (await fetch(url)).text();
    const story = parseStory(text,{id:url,file:url});
    const progress = new Progress(storyProgressKey(url),url,fingerprint(text));
    localStorage.removeItem(progress.key);
    progress.load(story);
    progress.write(Run.replay(story,data), {chapterView});
  }, {path,data:run.data,chapterView:state.visited.length-1});
  await page.goto('/index.html'+storyQuery(path));
  await page.locator(`.chapter-panel[data-chapter="${state.chapter}"] [data-item]`).first().waitFor();
}

export async function measure(page: Page, story: Story, state: State) {
  const board = await page.locator('.chapter-panel').last().evaluate(async panel => {
    const {SlipArtwork} = await import('../../src/web/drop-slip.ts');
    const art = new SlipArtwork();
    const frame = panel.getBoundingClientRect();
    const scale = parseFloat((panel as HTMLElement).style.getPropertyValue('--board-scale'));
    const bounds = {x:frame.x,y:frame.y,width:frame.width,height:frame.height};
    const elements = [...panel.querySelectorAll<HTMLElement>('[data-item],[data-hotspot]')];
    await Promise.all([...panel.querySelectorAll<HTMLImageElement>('.icon-stack img')].map(i=>i.decode()));
    const tiles = elements.map(el => {
      const r = el.getBoundingClientRect();
      const circular = el.classList.contains('hotspot-circular');
      const width = circular ? Math.min(r.width,r.height) : r.width, height = circular ? width : r.height;
      const region = {x:r.x+(r.width-width)/2,y:r.y+(r.height-height)/2,width,height,circular};
      return {item:el.dataset.item,hotspot:el.dataset.hotspot,chapter:Number(panel.getAttribute('data-chapter')),
        name:el.getAttribute('aria-label')!,region,zIndex:Number(getComputedStyle(el).zIndex)||0,
        parts:el.dataset.item ? art.mask(el) : []};
    });
    return {tiles,bounds,scale};
  });
  const ids = availableTokens(state).filter(t=>t.chapter===state.chapter && !isFixed(story,t)).map(t=>t.id);
  assert.deepEqual(board.tiles.flatMap(t=>t.item ? [t.item] : []).sort(),ids.sort());
  assert.ok(Math.abs(board.bounds.x + board.bounds.width/2 - 195)<1 &&
    Math.abs(board.bounds.y + board.bounds.height/2 - 422)<1 && board.scale>0, 'active chapter is off screen');
  return {...board, tiles:board.tiles.map(t=>({...t,value:t.region,rect:t.region,mask:()=>t.parts}))};
}
export type Board = Awaited<ReturnType<typeof measure>>;
