import {test, expect, type Page, type Locator} from '@playwright/test';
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
  await expect(b).toHaveClass(/pressed/); await expect(c).toHaveClass(/possible/);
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
  // A centred drop would have to travel more than 32px to reach 30%.
  const centred = (await dragged.boundingBox())!;
  expect(centred.x).toBeCloseTo(x, 1);
  expect(centred.y).toBeCloseTo(y, 1);
  const offsetX = x - 14;
  await moveTo(page, dragged, offsetX, y);
  const settled = (await dragged.boundingBox())!;
  const distance = Math.hypot(settled.x - offsetX, settled.y - y);
  expect(distance, `${name} onto ${receiverName}`).toBeGreaterThan(1);
  expect(distance).toBeLessThanOrEqual(32.02);
  const overlapWidth = Math.min(settled.x + a.width, b.x + b.width) - Math.max(settled.x, b.x);
  const overlapHeight = Math.min(settled.y + a.height, b.y + b.height) - Math.max(settled.y, b.y);
  expect(overlapWidth * overlapHeight / (b.width * b.height)).toBeCloseTo(.3, 2);
  expect(await receiver.boundingBox()).toEqual(b);
});

test('live renaming and draft reload preserve stacking; chapter reset restores arrival order', async ({page}) => {
  await page.setViewportSize({width: 1100, height: 844});
  const text = await openFixture(page); await openDebugPanel(page);
  const a = item(page, 'A'), b = item(page, 'B'), c = item(page, 'C'), renamed = item(page, 'Bee');
  const arrival = await a.boundingBox();
  expect(await zIndex(a)).toBeLessThan(await zIndex(b));
  expect(await zIndex(b)).toBeLessThan(await zIndex(c));
  await c.dragTo(b); await expect(item(page, 'D')).toBeVisible();
  await moveTo(page, b, 150, 360); await moveTo(page, a, 231, 360);
  const placed = await a.boundingBox(), overlap = {x: 240, y: 380};
  expect(await topAt(page, overlap)).toBe('name:A');
  const editor = page.getByRole('textbox', {name: 'Story Markdown'});
  await editor.focus(); await page.keyboard.press('ControlOrMeta+A');
  await page.keyboard.insertText(text.replace(/\bB\b/g, 'Bee'));
  await expect(renamed).toBeVisible(); await expect(b).toHaveCount(0);
  expect(await topAt(page, overlap)).toBe('name:A');
  expect(await zIndex(renamed)).toBeLessThan(await zIndex(a));
  await page.reload(); await expect(renamed).toBeVisible();
  expect(await a.boundingBox()).toEqual(placed);
  expect(await topAt(page, overlap)).toBe('name:A');
  await page.getByRole('button', {name: 'Read this chapter'}).click();
  await page.getByRole('button', {name: 'Restart', exact: true}).click();
  await page.getByRole('button', {name: 'Restart chapter'}).click();
  await page.getByRole('button', {name: 'Begin', exact: true}).click();
  expect(await a.boundingBox()).toEqual(arrival);
  expect(await zIndex(a)).toBeLessThan(await zIndex(renamed));
  expect(await zIndex(renamed)).toBeLessThan(await zIndex(c));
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
