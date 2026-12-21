import {test, expect, type Page, type Locator} from '@playwright/test';
import {savedGame} from './saved-game.ts';
import {openDebugPanel} from './debug-helpers.ts';

async function openFixture(page: Page, icons = false) {
  const items = ['A', 'B', 'C', 'D', 'E'].map(id => `- ${id}${icons ? `\n  - icon: ![${id}](tile.svg)` : ''}`).join('\n');
  const text = `# Overlapping items
## Workshop
Arrange the pieces.
**Goals**
- Make D -- D
- Make E -- E
**Items**
${items}
**Combinations**
- C [preserve] + B [preserve] -> D
- C [preserve] + D [preserve] -> E
`;
  await page.route('**/drag-order/story.md', route => route.fulfill({contentType: 'text/markdown', body: text}));
  await page.route('**/drag-order/tile.svg', route => route.fulfill({contentType: 'image/svg+xml', body: '<svg xmlns="http://www.w3.org/2000/svg" width="224" height="224"><rect width="224" height="224" rx="12" fill="#b8ad80"/></svg>'}));
  await page.goto('/index.html?story=drag-order/story.md');
  await page.getByRole('button', {name: 'Start', exact: true}).click();
  await page.getByRole('button', {name: 'Begin', exact: true}).click();
  return text;
}
const item = (page: Page, id: string) => page.locator(`[data-item="name:${id}"]`);
const zIndex = (tile: Locator) => tile.evaluate(el => Number(getComputedStyle(el).zIndex));
const topAt = (page: Page, point: {x: number; y: number}) => page.evaluate(({x,y}) => document.elementFromPoint(x,y)?.closest<HTMLElement>('[data-item]')?.dataset.item, point);
async function moveTo(page: Page, tile: Locator, x: number, y: number) {
  const box = (await tile.boundingBox())!;
  await page.mouse.move(box.x + 10, box.y + 10); await page.mouse.down();
  await page.mouse.move(x + 10, y + 10, {steps: 4}); await page.mouse.up();
}

for (const icons of [false, true]) test(`${icons ? 'icons' : 'cards'} keep incompatible drops, stable overlap, and highlights within each item layer`, async ({page}) => {
  await openFixture(page, icons);
  const a = item(page, 'A'), b = item(page, 'B'), c = item(page, 'C');
  await moveTo(page, b, 150, 360);
  await moveTo(page, c, 20, 560);
  const receiver = (await b.boundingBox())!, source = (await a.boundingBox())!;
  const destination = {x: receiver.x + receiver.width * .72, y: receiver.y};
  await page.mouse.move(source.x + 10, source.y + 10); await page.mouse.down();
  expect(await zIndex(a)).toBeGreaterThan(await zIndex(b));
  await page.mouse.move(destination.x + 10, destination.y + 10, {steps: 4});
  const preview = (await a.boundingBox())!;
  await expect(b).not.toHaveClass(/will-create/);
  await page.mouse.up();
  expect(await a.boundingBox()).toEqual(preview);
  expect(preview.x).toBeCloseTo(destination.x, 1); expect(preview.y).toBeCloseTo(destination.y, 1);
  expect(await b.boundingBox()).toEqual(receiver);

  const overlap = {x: destination.x + 2, y: destination.y + 20};
  const exposed = {x: receiver.x + 5, y: receiver.y + 20};
  expect(await topAt(page, overlap)).toBe('name:A');
  await page.waitForTimeout(450); // Let the release-feedback window end before hovering B.
  await page.mouse.move(exposed.x, exposed.y);
  await expect(b).toHaveClass(/pressed/); await expect(c).not.toHaveClass(/possible/);
  expect(await topAt(page, overlap)).toBe('name:A');
  expect(await zIndex(b)).toBeLessThan(await zIndex(a));
  await b.focus();
  expect(await topAt(page, overlap)).toBe('name:A');
  await page.getByRole('button', {name: 'Read this chapter'}).click();
  await page.getByRole('button', {name: 'Close', exact: true}).click();
  expect(await topAt(page, overlap)).toBe('name:A');

  await page.reload(); await expect(a).toBeVisible();
  expect(await a.boundingBox()).toEqual(preview);
  expect(await topAt(page, overlap)).toBe('name:A');
  await page.setViewportSize({width: 320, height: 844});
  await expect.poll(async () => (await page.locator('.chapter-panel').boundingBox())!.width).toBeCloseTo(320, 1);
  expect(await zIndex(b)).toBeLessThan(await zIndex(a));
  await page.setViewportSize({width: 390, height: 844});
  await expect.poll(async () => (await a.boundingBox())!.x).toBeCloseTo(preview.x, 1);

  // B is partly covered by A. Its amber combination cue must stay beneath A too.
  const ingredient = (await c.boundingBox())!;
  await page.mouse.move(ingredient.x + 10, ingredient.y + 10); await page.mouse.down();
  await expect(b).toHaveClass(/possible/);
  expect(await topAt(page, overlap)).toBe('name:A');
  await page.mouse.move(exposed.x, exposed.y, {steps: 4});
  await expect(b).toHaveClass(/will-create/);
  expect(await zIndex(b)).toBeLessThan(await zIndex(a));
  expect(await topAt(page, overlap)).toBe('name:A');
  await page.mouse.up();
  const created = item(page, 'D'); await expect(created).toBeVisible();
  for (const existing of [a, b, c]) expect(await zIndex(created)).toBeGreaterThan(await zIndex(existing));
  expect(await b.boundingBox()).toEqual(receiver);

  // Picking the overlap moves A; B can only be picked at its exposed edge.
  await page.mouse.move(overlap.x, overlap.y); await page.mouse.down();
  expect(await zIndex(a)).toBeGreaterThan(await zIndex(created));
  await page.mouse.move(overlap.x + 9, overlap.y, {steps: 3}); await page.mouse.up();
  expect((await a.boundingBox())!.x).toBeCloseTo(preview.x + 9, 1);
  expect(await b.boundingBox()).toEqual(receiver);
  await page.mouse.move(exposed.x, exposed.y); await page.mouse.down();
  expect(await topAt(page, {x: overlap.x + 9, y: overlap.y})).toBe('name:B');
  expect(await zIndex(b)).toBeGreaterThan(await zIndex(a));
  await page.mouse.up();
  await page.reload(); await expect(b).toBeVisible();
  expect(await topAt(page, {x: overlap.x + 9, y: overlap.y})).toBe('name:B');
});

test('drop coverage counts alpha 1 and leaves alpha 0 empty', async ({page}) => {
  await page.goto('/');
  const mask = await page.evaluate(async () => {
    const {SlipArtwork} = await import('../src/web/drop-slip.ts');
    const canvas = document.createElement('canvas');
    canvas.width = canvas.height = 32;
    const ctx = canvas.getContext('2d')!;
    ctx.globalAlpha = 1 / 255;
    ctx.fillRect(0, 0, 16, 32);
    const image = new Image();
    image.src = canvas.toDataURL();
    await image.decode();
    const tile = document.createElement('div');
    const stack = tile.appendChild(document.createElement('span'));
    stack.className = 'icon-stack';
    stack.append(image);
    return new SlipArtwork().mask(tile);
  });
  expect(mask).toEqual([{x:0, y:0, width:.5, height:1}]);
});

test('a failed drop slips the released icon back and saves the exposed receiver', async ({page}) => {
  await page.emulateMedia({reducedMotion:'reduce'});
  await openFixture(page, true);
  const a = item(page, 'A'), b = item(page, 'B');
  await moveTo(page, b, 140, 360);
  await moveTo(page, a, 30, 360);
  const receiver = (await b.boundingBox())!;
  await moveTo(page, a, receiver.x - receiver.width / 4, receiver.y);
  const settled = (await a.boundingBox())!;
  const dx = receiver.x - settled.x;
  expect(dx).toBeCloseTo(receiver.width * .7, 0);
  expect(settled.y).toBeCloseTo(receiver.y, 1);
  expect(await b.boundingBox()).toEqual(receiver);
  expect(await topAt(page, {x:receiver.x + receiver.width - dx / 2, y:receiver.y + receiver.height / 2})).toBe('name:B');
  await page.reload();
  await expect(a).toBeVisible();
  expect(await a.boundingBox()).toEqual(settled);
});

for (const [name, receiverName] of [['Fire', 'Stone'], ['Stone', 'Fire'], ['Stone', 'Stone hammer'], ['Stone hammer', 'Stone']]) test(
  `Settlement respects the travel cap and slips to 30% coverage when dropping ${name} onto ${receiverName}`, async ({page}) => {
  // Keep the real artwork and its rendered dimensions, with no eligible recipes between the three.
  const icons = [['Fire', 'fire'], ['Stone', 'stone'], ['Stone hammer', 'stone-hammer']];
  const story = `# Settlement drop check
## Workshop
Arrange the pieces.
**Goals**
- Make D -- D
**Items**
${icons.map(([name, file]) => `- ${name}\n  - icon: ![${name}](assets/icons/${file}.png)`).join('\n')}
- D
**Combinations**
- Stone hammer + Stone hammer -> D
`;
  await page.route('**/stories/settlement/settlement.md', route => route.fulfill({contentType:'text/markdown', body:story}));
  await page.emulateMedia({reducedMotion:'reduce'});
  await page.goto('/index.html?story=stories/settlement/settlement.md');
  await page.getByRole('button', {name:'Start', exact:true}).click();
  await page.getByRole('button', {name:'Begin', exact:true}).click();
  const dragged = item(page, name), receiver = item(page, receiverName);
  await moveTo(page, dragged, 35, 260);
  await moveTo(page, receiver, 170, 480);
  const a = (await dragged.boundingBox())!, b = (await receiver.boundingBox())!;
  const x = b.x + (b.width - a.width) / 2, y = b.y + (b.height - a.height) / 2;
  await moveTo(page, dragged, x, y);
  const settled = (await dragged.boundingBox())!;
  const distance = Math.hypot(settled.x - x, settled.y - y);
  expect(distance, `${name} onto ${receiverName}`).toBeGreaterThan(1);
  expect(distance).toBeLessThanOrEqual(Math.min(a.width, a.height, b.width, b.height) + .02);
  const overlapWidth = Math.min(settled.x + a.width, b.x + b.width) - Math.max(settled.x, b.x);
  const overlapHeight = Math.min(settled.y + a.height, b.y + b.height) - Math.max(settled.y, b.y);
  expect(overlapWidth * overlapHeight / Math.min(a.width * a.height, b.width * b.height)).toBeCloseTo(.3, 2);
  expect(await receiver.boundingBox()).toEqual(b);
});

async function openChapterOne(page: Page, story: string) {
  await page.emulateMedia({reducedMotion:'reduce'});
  await page.goto(`/index.html?story=stories/${story}/${story}.md`);
  for (const name of ['Start', 'Begin']) await page.getByRole('button', {name, exact:true}).click();
}

async function expectCentredSlip(page: Page, dragged: Locator, receiver: Locator) {
  const a = (await dragged.boundingBox())!, b = (await receiver.boundingBox())!;
  const x = b.x + (b.width - a.width) / 2, y = b.y + (b.height - a.height) / 2;
  const limit = Math.min(a.width, a.height, b.width, b.height);
  expect(Math.hypot(a.x - x, a.y - y)).toBeGreaterThan(limit);
  await moveTo(page, dragged, x, y);
  const settled = (await dragged.boundingBox())!;
  const distance = Math.hypot(settled.x - x, settled.y - y);
  expect(distance).toBeGreaterThan(5);
  expect(distance).toBeLessThanOrEqual(limit + .02);
  expect(await receiver.boundingBox()).toEqual(b);
}

test('Settlement chapter one slips Air and Plant in either order after making Grain', async ({page}) => {
  await openChapterOne(page, 'settlement');
  const air = item(page, 'Air'), plant = item(page, 'Plant');
  await air.dragTo(item(page, 'Water'));
  await item(page, 'Earth').dragTo(item(page, 'Rain'));
  const next = page.getByRole('button', {name:'Continue', exact:true});
  await next.click();
  await expect(plant).toBeVisible();
  await moveTo(page, plant, 170, 530);
  await air.dragTo(plant);
  await next.click();
  await expect(item(page, 'Grain')).toBeVisible();
  await moveTo(page, item(page, 'Grain'), 285, 630);
  await expectCentredSlip(page, air, plant);
  await moveTo(page, air, 50, 640);
  await expectCentredSlip(page, plant, air);
});

test('Stars can move freely within Waters of the deep and across to Void', async ({page}) => {
  await openChapterOne(page, 'creation');
  const waters = page.locator('[data-hotspot="name:Waters of the deep"]');
  await item(page, 'Air').dragTo(waters);
  await page.getByRole('button', {name:'Continue', exact:true}).click();
  await item(page, 'Fire').dragTo(waters, {targetPosition:{x:40, y:40}});
  const stars = item(page, 'Stars'), start = (await stars.boundingBox())!;
  const space = (await page.locator('[data-hotspot="name:Void"]').boundingBox())!;
  for (const [x, y] of [[start.x, start.y + 10],
    [space.x + (space.width - start.width)/2, space.y + (space.height - start.height)/2]]) {
    await moveTo(page, stars, x, y);
    const end = (await stars.boundingBox())!;
    expect(end.y).toBeCloseTo(y, 0);
    expect(end.x).toBeCloseTo(x, 0);
  }
});

test('a neutral drop keeps exposed Waters quiet until the mouse moves', async ({page}) => {
  // Fitting Stars inside the safe area leaves the pointer over water, without a slide.
  const session = await page.context().newCDPSession(page);
  await session.send('Emulation.setSafeAreaInsetsOverride', {insets:{left:44}});
  await openChapterOne(page, 'creation');
  const waters = page.locator('[data-hotspot="name:Waters of the deep"]');
  await item(page, 'Air').dragTo(waters);
  await page.getByRole('button', {name:'Continue', exact:true}).click();
  await item(page, 'Fire').dragTo(waters, {targetPosition:{x:40, y:40}});
  const stars = item(page, 'Stars'), label = waters.locator('.icon-name');
  await stars.hover();
  await page.mouse.down();
  await page.mouse.move(32, 410, {steps:4});
  await expect(label).toBeHidden();
  await page.mouse.up();
  expect((await stars.boundingBox())!.x).toBeCloseTo(44, 0);
  expect(await waters.evaluate(el => el.contains(document.elementFromPoint(32, 410)))).toBe(true);
  expect(await label.isVisible()).toBe(false);
  await expect(stars).not.toHaveClass(/pressed/);
  expect(await waters.evaluate(el => getComputedStyle(el, '::after').borderStyle)).toBe('none');
  await expect(label).toBeHidden();
  await page.mouse.move(34, 410);
  await expect(label).toBeVisible();
});

test('the spent Void lets incoming and nearby pieces land or slide off other pieces', async ({page}) => {
  await openChapterOne(page, 'creation');
  const waters = page.locator('[data-hotspot="name:Waters of the deep"]'), space = page.locator('[data-hotspot="name:Void"]');
  const fire = item(page, 'Fire'), world = page.locator('[data-item="id:primordial-world"]');
  const next = page.getByRole('button', {name:'Continue', exact:true});
  await item(page, 'Air').dragTo(waters);
  await next.click();
  // Exhaust both of Fire's station recipes before testing an ordinary drop over the Void.
  await fire.dragTo(waters, {targetPosition:{x:40, y:40}});
  await fire.dragTo(space);
  await next.click();
  await item(page, 'Earth').dragTo(space, {targetPosition:{x:215, y:64}});
  await next.click();
  // Land on a bare part of the spent Void, away from the Sun and Proto-Earth.
  const station = (await space.boundingBox())!, size = (await fire.boundingBox())!;
  await moveTo(page, fire, station.x + 31 - size.width/2, station.y + 36.5 - size.height/2);
  const endFire = (await fire.boundingBox())!;
  expect(endFire.x + endFire.width/2).toBeCloseTo(station.x + 31, 0);
  expect(endFire.y + endFire.height/2).toBeCloseTo(station.y + 36.5, 0);
  expect((await savedGame(page)).tokens['name:Fire'].hotspot).toBeUndefined();
  await expectCentredSlip(page, fire, world);
  // Clear Fire from the top-left corner used to pick up Proto-Earth.
  await moveTo(page, fire, size.x, size.y);
  const planet = (await world.boundingBox())!;
  const left = station.x + 31 - planet.width/2, top = station.y + 36.5 - planet.height/2;
  await moveTo(page, world, left, top);
  const end = (await world.boundingBox())!;
  expect(end.x).toBeCloseTo(left, 0);
  expect(end.y).toBeCloseTo(top, 0);
  expect((await savedGame(page)).tokens['id:primordial-world'].hotspot).toBeUndefined();
  await expectCentredSlip(page, world, item(page, 'Stars'));
});

test('editing and a clean reload preserve stacking, chapter reset restores arrival order', async ({page}) => {
  await page.setViewportSize({width: 1100, height: 844});
  const text = await openFixture(page); await openDebugPanel(page);
  const a = item(page, 'A'), b = item(page, 'B'), c = item(page, 'C');
  const arrival = await a.boundingBox();
  expect(await zIndex(a)).toBeLessThan(await zIndex(b));
  expect(await zIndex(b)).toBeLessThan(await zIndex(c));
  await c.dragTo(b); await expect(item(page, 'D')).toBeVisible();
  await moveTo(page, b, 150, 360); await moveTo(page, a, 231, 360);
  const placed = await a.boundingBox(), overlap = {x: 240, y: 380};
  expect(await topAt(page, overlap)).toBe('name:A');
  const editor = page.getByRole('textbox', {name: 'Story Markdown'});
  await editor.focus(); await page.keyboard.press('ControlOrMeta+A');
  await page.keyboard.insertText(text.replace('Make E', 'Create E'));
  await expect(page.locator('.objective-line').last()).toContainText('Create E');
  expect(await topAt(page, overlap)).toBe('name:A');
  expect(await zIndex(b)).toBeLessThan(await zIndex(a));
  await page.keyboard.press('ControlOrMeta+z');
  await expect(page.locator('.debug-toggle')).not.toHaveClass(/edit-indicator/);
  await page.reload(); await expect(b).toBeVisible();
  expect(await a.boundingBox()).toEqual(placed);
  expect(await topAt(page, overlap)).toBe('name:A');
  await page.getByRole('button', {name: 'Read this chapter'}).click();
  await page.getByRole('button', {name: 'Restart', exact: true}).click();
  await page.getByRole('button', {name: 'Restart chapter'}).click();
  await page.getByRole('button', {name: 'Begin', exact: true}).click();
  expect(await a.boundingBox()).toEqual(arrival);
  expect(await zIndex(a)).toBeLessThan(await zIndex(b));
  expect(await zIndex(b)).toBeLessThan(await zIndex(c));
});

test('touch overlap stays at release and cancellation restores position without undoing pickup order', async ({browser}) => {
  const context = await browser.newContext({viewport: {width: 320, height: 844}, isMobile: true, hasTouch: true});
  const page = await context.newPage(); await openFixture(page, true);
  const a = item(page, 'A'), b = item(page, 'B'), cdp = await context.newCDPSession(page);
  await moveTo(page, b, 110, 300);
  const before = (await a.boundingBox())!, receiver = (await b.boundingBox())!;
  const offset = Math.ceil(receiver.width * .72);
  await cdp.send('Input.dispatchTouchEvent', {type: 'touchStart', touchPoints: [{x: before.x + 8, y: before.y + 10}]});
  await cdp.send('Input.dispatchTouchEvent', {type: 'touchMove', touchPoints: [{x: receiver.x + offset + 8, y: receiver.y + 10}]});
  const preview = (await a.boundingBox())!;
  await cdp.send('Input.dispatchTouchEvent', {type: 'touchEnd', touchPoints: []});
  expect(await a.boundingBox()).toEqual(preview);
  expect(preview.x).toBeCloseTo(receiver.x + offset, 1);
  expect(await b.boundingBox()).toEqual(receiver);
  const overlap = {x: preview.x + 10, y: preview.y + 20};
  expect(await topAt(page, overlap)).toBe('name:A');
  await cdp.send('Input.dispatchTouchEvent', {type: 'touchStart', touchPoints: [{x: receiver.x + 3, y: receiver.y + 20}]});
  expect(await topAt(page, overlap)).toBe('name:B');
  await cdp.send('Input.dispatchTouchEvent', {type: 'touchMove', touchPoints: [{x: 200, y: 520}]});
  await cdp.send('Input.dispatchTouchEvent', {type: 'touchCancel', touchPoints: []});
  expect(await b.boundingBox()).toEqual(receiver);
  expect(await topAt(page, overlap)).toBe('name:B');
  await page.reload(); await expect(a).toBeVisible();
  expect(await a.boundingBox()).toEqual(preview);
  expect(await b.boundingBox()).toEqual(receiver);
  expect(await topAt(page, overlap)).toBe('name:B');
  await context.close();
});
