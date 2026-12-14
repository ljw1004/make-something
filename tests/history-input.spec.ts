import {expect, test, type Locator, type Page} from '@playwright/test';
import {jumpToChapter} from './debug-helpers.ts';

const manuscript = `# Bread
## Mill
Grind the grain.
**Goals**
- Grind -- Flour
**Items**
- Grain
- Stone
- Flour

  Grinding turns grain into flour.

**Combinations**
- Grain [transform] + Stone [preserve] -> Flour

## Bakery
background: ![Kitchen](kitchen.svg)
Mix the dough.
**Hotspots**
- Oven (center 195px, 280px)
**Goals**
- Mix -- Dough
**Items**
- Oven
- Flour
- Water
- Dough
**Combinations**
- Flour [transform] + Water [preserve] -> Dough
`;

const item = (page: Page, id: string) => page.locator(`[data-item="name:${id}"]`);
const button = (page: Page, name: string) => page.getByRole('button', {name, exact:true});
const centre = async (tile: Locator) => {
  const {x,y,width,height} = (await tile.boundingBox())!;
  return {x:x+width/2, y:y+height/2};
};
async function move(page: Page, tile: Locator, x: number, y: number) {
  const from = await centre(tile);
  await page.mouse.move(from.x,from.y);
  await page.mouse.down();
  await page.mouse.move(x,y,{steps:3});
  await page.mouse.up();
}
async function open(page: Page) {
  await page.route('**/bread.md', r => r.fulfill({contentType:'text/markdown', body:manuscript}));
  await page.route('**/kitchen.svg', r => r.fulfill({contentType:'image/svg+xml',
    body:'<svg xmlns="http://www.w3.org/2000/svg" width="390" height="844"/>'}));
  await page.goto('/index.html?story=bread.md');
  await button(page,'Start').click();
  await button(page,'Begin').click();
}
async function grind(page: Page) {
  await item(page,'Grain').dragTo(item(page,'Stone'));
  await button(page,'Continue').click();
  await button(page,'Continue story').click();
  await button(page,'Begin').click();
  await expect(page.locator('.game-surface')).not.toHaveClass(/chapter-sliding/);
}

test('undo spans chapters and restores the pre-pickup stack, redo survives moves and reload until new play', async ({page}) => {
  await page.addInitScript(() => Object.defineProperty(navigator,'platform',{value:'Win32'}));
  await open(page);
  const grain = item(page,'Grain'), stone = item(page,'Stone'), flour = item(page,'Flour');
  const water = item(page,'Water'), dough = item(page,'Dough');
  await move(page, stone, 150, 500);
  const before = await stone.boundingBox();
  const z = (tile: Locator) => tile.evaluate(el => Number(getComputedStyle(el).zIndex));
  expect(await z(stone)).toBeGreaterThan(await z(grain));
  await grind(page);
  await move(page, water, 260, 570);
  const counter = await water.boundingBox();
  await flour.dragTo(water);
  await expect(button(page,'Continue story')).toBeVisible();
  await move(page, water, 120, 360);
  const shelf = await water.boundingBox();

  await page.keyboard.press('Control+z');
  await expect(flour).toBeInViewport();
  expect(await water.boundingBox()).toEqual(counter);
  await move(page, water, 140, 360);
  const rearranged = await water.boundingBox();
  await page.keyboard.press('Control+z');
  await expect(grain).toBeInViewport();
  expect(await stone.boundingBox()).toEqual(before);
  expect(await z(stone)).toBeGreaterThan(await z(grain));
  await move(page, stone, 290, 600);
  await page.reload();
  await expect(grain).toBeVisible();
  await page.keyboard.press('Control+y');
  await expect(flour).toBeInViewport();
  expect(await water.boundingBox()).toEqual(rearranged);
  await page.keyboard.press('Control+Shift+z');
  await expect(dough).toBeInViewport();
  expect(await water.boundingBox()).toEqual(shelf);
  await expect(page.locator('dialog')).toHaveCount(0);

  await page.keyboard.press('Control+z');
  await page.keyboard.press('Control+z');
  await grain.dragTo(stone);
  await page.keyboard.press('Control+z');
  await expect(button(page,'Continue')).toBeVisible();
  await button(page,'Continue').click();
  await page.keyboard.press('Control+y');
  await expect(button(page,'Continue story')).toBeVisible();
  await expect(dough).toHaveCount(0);
});

test('Mac shortcuts restore the chosen chocolate cake and the dismissed Cookbook ending across reload', async ({page}) => {
  test.setTimeout(30000); // Two loads of the illustrated boards through the final chapter.
  await page.addInitScript(() => Object.defineProperty(navigator,'platform',{value:'MacIntel'}));
  await page.emulateMedia({reducedMotion:'reduce'});
  await page.goto('/index.html?story=stories/cookbook/cookbook.md');
  await button(page,'Start').click();
  await button(page,'Begin').click();
  await jumpToChapter(page,'Dinner is served');
  await button(page,'Begin').click();
  const table = item(page,'Dining table'), cake = item(page,'Iced chocolate cake');
  const fitted = table.locator('[data-icon-slot="name:Iced chocolate cake"]');
  for (const name of ['Beef Wellington','Bean pie','Green salad with croutons','Apple juice','Fruit cream tart','Chocolate profiteroles','Iced chocolate cake']) {
    const serving = item(page,name);
    await serving.dragTo(table);
    await expect(serving).toHaveCount(0);
  }
  await expect(fitted).toHaveCount(1);
  await button(page,'Continue story').click();
  await button(page,'Close').click();
  await page.keyboard.press('Meta+z');
  await expect(cake).toBeInViewport();
  await expect(fitted).toHaveCount(0);
  await page.reload();
  await expect(cake).toBeInViewport();
  await page.keyboard.press('Meta+Shift+z');
  await expect(page.getByText('The End',{exact:true})).toBeInViewport();
  await expect(page.locator('dialog')).toHaveCount(0);
  await expect(fitted).toHaveCount(1);
  await expect(table.locator('[data-icon-slot="name:Vanilla sandwich cake"]')).toHaveCount(0);
});

test.describe('scenery taps', () => {
  test.use({hasTouch:true, isMobile:true, reducedMotion:'reduce'});

  test('two fingers undo, three redo, mixed targets and cancelled or moving contacts keep ordinary play', async ({page, context}) => {
    await open(page);
    const cdp = await context.newCDPSession(page);
    type Point = {x:number; y:number};
    const send = (type: 'touchStart'|'touchMove'|'touchEnd'|'touchCancel', ...touchPoints: Point[]) =>
      cdp.send('Input.dispatchTouchEvent', {type,touchPoints});
    const tap = async (...points: Point[]) => {
      await send('touchStart',...points);
      await send('touchEnd');
    };
    const a = {x:45,y:140}, b = {x:155,y:140}, c = {x:265,y:140};
    await tap(a,b);
    await grind(page);
    const water = item(page,'Water'), oven = page.locator('[data-hotspot="name:Oven"]');
    for (const tile of [water, oven]) {
      const point = await centre(tile);
      for (const contacts of [[point,a], [a,point]]) {
        await send('touchStart',...contacts);
        await expect(tile).toHaveClass(/pressed/);
        await send('touchEnd');
        await expect(water).toBeInViewport();
      }
    }
    for (const name of ['Read this chapter', 'Toggle debug panel']) {
      const point = await centre(button(page,name));
      await tap(point,a);
      await tap(a,point);
      await expect(water).toBeInViewport();
    }
    await send('touchStart',a,b);
    await send('touchCancel');
    await send('touchStart',a,b);
    await send('touchMove',a,{...b,y:b.y-50});
    await send('touchEnd');
    await expect(water).toBeInViewport();

    await tap(a,b);
    await expect(item(page,'Grain')).toBeInViewport();
    await tap(a,b,c);
    await expect(water).toBeInViewport();
    await expect(page.locator('dialog')).toHaveCount(0);
    await send('touchStart',a,b);
    await send('touchMove',{...a,x:a.x+130},b);
    await send('touchEnd');
    await expect(item(page,'Stone')).toBeInViewport();
    await expect(water).not.toBeInViewport();
  });
});
