import { test, expect } from '@playwright/test';
import type { Page } from '@playwright/test';
import { jumpToChapter, openDebugPanel } from './debug-helpers.ts';

const manuscript = `# Library fixture
## Workshop
Workshop introduction.

**Goals**
- Finish -- Final

**Items**
- Grain

  A grain explanation.

- Stone

  A stone explanation.

- Flour

  A flour explanation.

- Tool
- Final

**Combinations**
- Grain [transform] + Stone [consume] -> Flour
- Flour [preserve] + Tool [preserve] -> Final
`;

async function openFixture(page: Page, text = manuscript) {
  await page.route('**/library-fixture/story.md', route => route.fulfill({ contentType: 'text/markdown', body: text }));
  await page.goto('/index.html?story=library-fixture/story.md');
  await page.getByRole('button', { name: 'Start', exact: true }).click();
  await expect(page.locator('dialog button')).toHaveCount(1);
  await page.getByRole('button', { name: 'Begin', exact: true }).click();
}

for (const variant of [
  {name: 'split', popup: 'Freshly milled.', entry: 'A longer explanation with a [source](https://example.com/flour).'},
  {name: 'encyclopedia only', popup: '', entry: 'A longer explanation with a [source](https://example.com/flour).'},
  {name: 'popup only', popup: 'Freshly milled.', entry: ''},
]) {
  test(`${variant.name} wonders keep creation, rereading and access to the book independent`, async ({page}) => {
    const reading = `${variant.popup}\n\n---\n\n${variant.entry}`.split('\n').join('\n  ');
    await openFixture(page, manuscript.replace('A flour explanation.', reading));
    await page.locator('[data-item="name:Grain"]').dragTo(page.locator('[data-item="name:Stone"]'));
    const flour = page.locator('[data-item="name:Flour"]');
    await expect(flour).toBeVisible();
    if (variant.popup) {
      await expect(page.locator('dialog.wonder .reading-text')).toHaveText(variant.popup);
      await expect(page.locator('.tutorial-overlay')).toBeHidden();
      await page.reload();
      await expect(page.locator('dialog.wonder .reading-text')).toHaveText(variant.popup);
      const more = page.getByRole('link', {name: 'Encyclopedia', exact: true});
      if (variant.entry) {
        await more.click();
        await expect(page.locator('.encyclopedia-reading')).toHaveText('A longer explanation with a source.');
        await page.getByRole('button', {name:'Close', exact:true}).click();
      } else {
        await expect(more).toHaveCount(0);
        await page.getByRole('button', {name: 'Close', exact: true}).click();
      }
    } else {
      await expect(page.locator('dialog')).toHaveCount(0);
    }
    await expect(flour.locator('.reading-indicator')).toHaveCount(variant.entry ? 1 : 0);
    const instruction = page.locator('[data-tutorial="encyclopedia"] .tutorial-label');
    await expect(instruction).toBeHidden();
    await flour.dblclick();
    if (variant.entry) {
      await expect(page.locator('.encyclopedia-reading')).toHaveText('A longer explanation with a source.');
      await expect(page.locator('.encyclopedia-reading a')).toHaveAttribute('href', 'https://example.com/flour');
      await expect(page.locator('.encyclopedia-list a')).toHaveText(['Grain', 'Stone', 'Flour']);
      await page.getByRole('button', {name: 'Close', exact: true}).click();
      await expect(instruction).toBeHidden();
    } else {
      await expect(page.locator('dialog')).toHaveCount(0);
    }
    await page.reload();
    await expect(page.locator('dialog')).toHaveCount(0);
    await page.getByRole('button', {name: 'Read this chapter'}).click();
    await expect(page.getByRole('button', {name: 'Encyclopedia', exact: true})).toBeVisible();
  });
}

test('an unfinished encyclopedia cue survives reload with reduced motion and a direct reading completes it', async ({ page }) => {
  await page.setViewportSize({width: 320, height: 600});
  await page.emulateMedia({reducedMotion: 'reduce'});
  await openFixture(page, manuscript.replace('A flour explanation.', 'Freshly milled.\n  ---\n  A flour explanation.')
    .replace('## Workshop', '## Arrival\nArrive.\n**Goals**\n- Arrive -- Ready\n**Combinations**\n- A [preserve] + B [preserve] -> Part (tutorial)\n- Part + B -> Ready\n## Workshop'));
  await page.getByRole('button', {name:'Read this chapter'}).click();
  await page.getByRole('button', {name:'Close', exact:true}).click();
  await page.locator('[data-item="name:A"]').dragTo(page.locator('[data-item="name:B"]'));
  await page.locator('[data-item="name:Part"]').dragTo(page.locator('[data-item="name:B"]'));
  await page.getByRole('button', {name:'Continue story'}).click();
  await page.getByRole('button', {name:'Begin',exact:true}).click();
  const label = page.locator('[data-tutorial="encyclopedia"] .tutorial-label');
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
  await page.locator('[data-item="name:Grain"]').dragTo(page.locator('[data-item="name:Stone"]'));
  await expect(page.locator('dialog.wonder')).toBeVisible();
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
  await page.getByRole('link', {name:'Encyclopedia',exact:true}).click();
  await page.getByRole('button', {name:'Close',exact:true}).click();
  await expect(label).toHaveText('Double-click for Encyclopedia');
  await expect(label).toBeVisible();
  await expect(page.locator('.tutorial-gesture')).toBeHidden();
  await expect(page.locator('.tutorial-target')).toBeVisible();
  const bounds = (await label.boundingBox())!, target = (await page.locator('[data-item="name:Flour"] .item-label').boundingBox())!;
  expect(bounds.x).toBeGreaterThanOrEqual(8);
  expect(bounds.x + bounds.width).toBeLessThanOrEqual(312);
  expect(bounds.y + bounds.height).toBeCloseTo(target.y, 0);
  await page.reload();
  await expect(label).toBeVisible();
  await page.locator('[data-item="name:Flour"]').dblclick();
  await page.getByRole('button', {name: 'Close', exact: true}).click();
  await page.reload();
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
  await expect(label).toBeHidden();
});

async function makeIllustratedWonder(page: Page, transparent = false, popup = 'A flour explanation.') {
  await page.route('**/library-fixture/flour.svg', route => route.fulfill({contentType:'image/svg+xml',
    body:`<svg xmlns="http://www.w3.org/2000/svg" width="200" height="200">${transparent ? '' : '<circle cx="100" cy="100" r="88" fill="gold"/>'}</svg>`}));
  await openFixture(page, manuscript.replace('- Flour\n', '- Flour\n  - icon: ![Flour](flour.svg)\n')
    .replace('A flour explanation.', popup + '\n  ---\n  More about flour.\n\n  ![Grain detail](flour.svg)'));
  await page.locator('[data-item="name:Grain"]').dragTo(page.locator('[data-item="name:Stone"]'));
  await expect(page.locator('dialog.wonder')).toBeVisible();
  return page.locator('[data-item="name:Flour"]');
}

test('a wonder borrows one movable icon and returns to its board position even on early dismissal', async ({page}) => {
  await page.addInitScript(() => {
    new MutationObserver(records => {
      for (const record of records) for (const node of record.addedNodes) {
        if (node instanceof Element && node.matches('.wonder-flight')) node.getAnimations()[0]?.pause();
      }
    }).observe(document, {subtree:true, childList:true});
  });
  const tile = await makeIllustratedWonder(page);
  const flight = page.locator('.wonder-flight');
  await expect(flight).toBeVisible();
  await expect(tile).toBeHidden();
  await expect(page.locator('[data-item="name:Tool"]')).toBeVisible();
  const position = await tile.evaluate(el => [el.getBoundingClientRect().x, el.getBoundingClientRect().y]);
  await flight.evaluate(el => { el.getAnimations()[0].currentTime = 85; });
  const midway = (await flight.boundingBox())!;
  await page.keyboard.press('Escape');
  await expect(page.locator('dialog')).toHaveCount(0);
  const returning = (await flight.boundingBox())!;
  expect(returning.x).toBeCloseTo(midway.x, 0);
  expect(returning.y).toBeCloseTo(midway.y, 0);
  await flight.evaluate(el => el.getAnimations()[0].finish());
  await expect(flight).toHaveCount(0);
  await expect(tile).toBeVisible();
  const back = (await tile.boundingBox())!;
  expect([back.x, back.y]).toEqual(position);
});

test('an illustration after the popup prose leaves the movable piece on the board', async ({page}) => {
  const tile = await makeIllustratedWonder(page, false, 'A flour explanation.\n\n  ![Flour detail](flour.svg)');
  await expect(page.locator('dialog.wonder img')).toHaveAttribute('alt', 'Flour detail');
  await expect(page.locator('dialog.wonder .icon-stack,.wonder-flight')).toHaveCount(0);
  await expect(tile).toBeVisible();
  await page.keyboard.press('Escape');
  await expect(page.locator('.wonder-flight')).toHaveCount(0);
  await expect(tile).toBeVisible();
});

test('a transparent result leaves no icon space in the reading', async ({page}) => {
  const tile = await makeIllustratedWonder(page, true);
  await expect(tile).toBeVisible();
  await expect(page.locator('dialog.wonder .icon-stack,.wonder-flight')).toHaveCount(0);
  await expect(page.locator('dialog.wonder .reading-text')).toHaveText('A flour explanation.');
});

test('reduced motion transfers the icon immediately and restores it on opening the book', async ({page}) => {
  await page.emulateMedia({reducedMotion:'reduce'});
  const tile = await makeIllustratedWonder(page);
  await expect(page.locator('.wonder .item-icon')).toBeVisible();
  await expect(page.locator('.wonder-flight')).toHaveCount(0);
  await expect(tile).toBeHidden();
  await page.locator('.wonder-book-link').click();
  await expect(page.locator('.encyclopedia-reading')).toContainText('More about flour.');
  await expect(tile).toBeVisible();
});

test('pulling a wonder moves its icon, book link and other pieces together', async ({page}) => {
  const tile = await makeIllustratedWonder(page);
  const other = page.locator('[data-item="name:Tool"]');
  const original = await other.boundingBox();
  const icon = page.locator('.wonder .icon-stack');
  await expect(icon).toBeVisible();
  await expect(tile).toBeHidden();
  const box = (await icon.boundingBox())!;
  await page.mouse.move(box.x - 25, box.y + box.height/2);
  await page.mouse.down();
  const link = page.locator('.wonder .reading-band .wonder-book-link');
  const linkTop = (await link.boundingBox())!.y;
  await page.mouse.move(box.x - 25, box.y + box.height/2 + 110, {steps:4});
  expect((await link.boundingBox())!.y).toBeCloseTo(linkTop + 110, 0);
  expect((await icon.boundingBox())!.y).toBeCloseTo(box.y + 110, 0);
  expect((await other.boundingBox())!.y).toBeCloseTo(original!.y + 110, 0);
  await page.mouse.move(box.x - 25, box.y + box.height/2, {steps:4});
  await page.mouse.up();
  await expect(icon).toBeVisible();
  await page.mouse.click(box.x + box.width/2, box.y + box.height/2);
  await expect(page.locator('dialog.wonder,.wonder-flight')).toHaveCount(0);
  await expect(tile).toBeVisible();
  expect(await other.boundingBox()).toEqual(original);
});

test('dragging the enlarged wonder icon picks up the board piece at the same point and combines it', async ({page}) => {
  const flour = await makeIllustratedWonder(page);
  const icon = page.locator('.wonder .icon-stack');
  await expect(icon).toBeVisible();
  const box = (await icon.boundingBox())!;
  const size = (await flour.boundingBox())!;
  const x = Math.round(box.x + box.width * .3), y = Math.round(box.y + box.height * .65);
  await page.mouse.move(x,y);
  await page.mouse.down();
  await page.mouse.move(x+2,y);
  await expect(icon).toBeVisible();
  await page.mouse.move(x+30,y+60);
  await expect(page.locator('dialog,.wonder-flight')).toHaveCount(0);
  await expect(flour).toHaveClass(/dragging/);
  const held = (await flour.boundingBox())!;
  expect(held.width).toBe(size.width);
  expect(held.height).toBe(size.height);
  expect(held.x + held.width * .3).toBeCloseTo(x + 30, 0);
  expect(held.y + held.height * .65).toBeCloseTo(y + 60, 0);
  const tool = page.locator('[data-item="name:Tool"]');
  const target = (await tool.boundingBox())!;
  await page.mouse.move(target.x + target.width/2, target.y + target.height/2);
  await expect(tool).toHaveClass(/will-create/);
  await page.mouse.up();
  await expect(page.locator('[data-item="name:Final"]')).toBeVisible();
});

test('a downward touch drag on a wonder icon moves the piece and stays in the story', async ({browser}) => {
  const page = await browser.newPage({viewport:{width:390,height:844}, isMobile:true, hasTouch:true, reducedMotion:'reduce'});
  try {
    const flour = await makeIllustratedWonder(page);
    const box = (await page.locator('.wonder .icon-stack').boundingBox())!;
    const x = box.x + box.width/2, y = box.y + box.height/2;
    const client = await page.context().newCDPSession(page);
    await client.send('Input.dispatchTouchEvent', {type:'touchStart',touchPoints:[{x,y}]});
    await client.send('Input.dispatchTouchEvent', {type:'touchMove',touchPoints:[{x,y:y+100}]});
    await expect(page.locator('dialog,.wonder-flight')).toHaveCount(0);
    await expect(flour).toHaveClass(/dragging/);
    await client.send('Input.dispatchTouchEvent', {type:'touchMove',touchPoints:[{x:200,y:610}]});
    await client.send('Input.dispatchTouchEvent', {type:'touchEnd',touchPoints:[]});
    const placed = (await flour.boundingBox())!;
    expect(placed.x + placed.width/2).toBeCloseTo(200,0);
    expect(placed.y + placed.height/2).toBeCloseTo(610,0);
    await page.reload();
    await expect(page.locator('dialog')).toHaveCount(0);
    expect(await flour.boundingBox()).toEqual(placed);
  } finally { await page.close(); }
});

test('dragging another piece combines with a returning wonder in one mouse gesture', async ({page}) => {
  const flour = await makeIllustratedWonder(page);
  const tool = page.locator('[data-item="name:Tool"]');
  await expect(page.locator('.wonder .icon-stack')).toBeVisible();
  const start = (await tool.boundingBox())!, target = (await flour.boundingBox())!;
  await page.mouse.move(start.x + 14, start.y + 12);
  await page.mouse.down();
  await page.mouse.move(start.x + 12, start.y + 12);
  await expect(page.locator('dialog.wonder')).toBeVisible();
  await page.mouse.move(start.x - 26, start.y - 12);
  await expect(page.locator('dialog')).toHaveCount(0);
  await expect(tool).toHaveClass(/dragging/);
  await expect(page.locator('.wonder-flight')).toBeVisible();
  const held = (await tool.boundingBox())!;
  expect(held.x).toBeCloseTo(start.x - 40, 0);
  expect(held.y).toBeCloseTo(start.y - 24, 0);
  await page.mouse.move(target.x + target.width/2, target.y + target.height/2);
  await expect(flour).toHaveClass(/will-create/);
  await page.mouse.up();
  await expect(page.locator('[data-item="name:Final"]')).toBeVisible();
  await expect(flour).toBeVisible();
  await page.reload();
  await expect(page.locator('[data-item="name:Final"]')).toBeVisible();
  await expect(page.locator('dialog')).toHaveCount(0);
});

test('touch drags from reopened Goals and a wonder can each make the next combination', async ({browser}) => {
  const page = await browser.newPage({viewport:{width:390,height:844}, isMobile:true, hasTouch:true, reducedMotion:'reduce'});
  try {
    await openFixture(page, manuscript);
    const client = await page.context().newCDPSession(page);
    const piece = (name:string) => page.locator(`[data-item="name:${name}"]`);
    async function combine(from:string, to:string) {
      const start = (await piece(from).boundingBox())!, end = (await piece(to).boundingBox())!;
      await client.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[{x:start.x+24,y:start.y+20}]});
      await client.send('Input.dispatchTouchEvent',{type:'touchMove',touchPoints:[{x:start.x+24,y:start.y-30}]});
      await expect(page.locator('dialog')).toHaveCount(0);
      await expect(piece(from)).toHaveClass(/dragging/);
      await client.send('Input.dispatchTouchEvent',{type:'touchMove',touchPoints:[{x:end.x+end.width/2,y:end.y+end.height/2}]});
      await client.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});
    }
    await page.getByRole('button',{name:'Read this chapter'}).tap();
    await expect(page.locator('.chapter-popup')).toBeVisible();
    await combine('Grain','Stone');
    await expect(page.locator('dialog.wonder')).toBeVisible();
    await combine('Tool','Flour');
    await expect(piece('Final')).toBeVisible();
  } finally { await page.close(); }
});

test('cancelling a pickup after a wonder reveals the next reading and restores the piece', async ({page}) => {
  await openFixture(page, manuscript.replace('A flour explanation.', 'First discovery.\n\n- Flour\n  Second discovery.'));
  await page.locator('[data-item="name:Grain"]').dragTo(page.locator('[data-item="name:Stone"]'));
  const tool = page.locator('[data-item="name:Tool"]'), reading = page.locator('dialog.wonder');
  await expect(reading).toContainText('First discovery.');
  const start = (await tool.boundingBox())!;
  await page.mouse.move(start.x + 20, start.y + 20);
  await page.mouse.down();
  await page.mouse.move(start.x + 20, start.y - 100);
  await expect(reading).toHaveCount(0);
  await expect(tool).toHaveClass(/dragging/);
  await page.evaluate(() => window.dispatchEvent(new Event('blur')));
  await page.mouse.up();
  await expect(reading).toContainText('Second discovery.');
  expect(await tool.boundingBox()).toEqual(start);
  await page.reload();
  await expect(reading).toContainText('Second discovery.');
});

test('only the band over a text card gets stronger blur and tint', async ({page}) => {
  await page.setViewportSize({width:390,height:844});
  await page.emulateMedia({reducedMotion:'reduce'});
  await openFixture(page);
  await page.getByRole('button', {name:'Read this chapter'}).click();
  const band = page.locator('.chapter-popup .reading-band');
  const footer = page.locator('.chapter-popup .reading-footer');
  await expect(band).toHaveAttribute('data-ink', /dark|light/);
  await page.locator('[data-item="name:Tool"]').evaluate(card => {
    card.style.top = '50%';
    card.dispatchEvent(new Event('load'));
  });
  await expect(band).toHaveCSS('backdrop-filter', 'blur(8px)');
  await expect(band).toHaveCSS('background-color', /0\.65\)/);
  await expect(footer).toHaveCSS('backdrop-filter', 'blur(5px)');
  await expect(footer).toHaveCSS('background-color', /0\.4\)/);
});

test('the divider controls the link for each queued wonder, even with identical halves', async ({page}) => {
  const wonders = 'A shared reading.\n  ---\n  A shared reading.\n\n- Flour\n  A second unsplit reading.';
  await openFixture(page, manuscript.replace('A flour explanation.', wonders));
  await page.locator('[data-item="name:Grain"]').dragTo(page.locator('[data-item="name:Stone"]'));
  const more = page.getByRole('link', {name:'Encyclopedia',exact:true});
  await expect(page.locator('.wonder .reading-footer')).toHaveCount(0);
  const band = page.locator('.wonder .reading-band');
  const dismiss = band.getByRole('button', {name:'Close', exact:true});
  await expect(dismiss).toBeFocused();
  await expect(band).toHaveAttribute('data-ink', /light|dark/);
  await expect(dismiss).toHaveCSS('font-weight', '400');
  await expect(dismiss).toHaveCSS('text-transform', 'none');
  await expect(page.locator('dialog.wonder button')).toHaveCount(1);
  const row = (await band.boundingBox())!, button = (await dismiss.boundingBox())!, target = (await more.boundingBox())!;
  expect(button.height).toBeGreaterThanOrEqual(44);
  expect(button.x + button.width).toBeCloseTo(row.x + row.width - 8, 0);
  expect(target.height).toBeGreaterThanOrEqual(44);
  expect(target.x + target.width/2).toBeCloseTo(row.x + row.width/2, 0);
  expect(target.y).toBeGreaterThan(button.y + button.height);
  expect(target.y).toBeGreaterThanOrEqual(await band.locator('.reading-text').evaluate(el => el.getBoundingClientRect().bottom));
  expect(target.y + target.height).toBeLessThanOrEqual(row.y + row.height);
  await expect(more.locator('svg')).toBeVisible();
  await expect(more).toHaveText('Encyclopedia');
  await more.click({position:{x:2,y:2}});
  await expect(page.locator('.encyclopedia-reading')).toContainText('A shared reading.');
  await page.getByRole('button', {name:'Close',exact:true}).click();
  await expect(page.locator('dialog.wonder .reading-text')).toHaveText('A second unsplit reading.');
  await expect(more).toHaveCount(0);
  await expect(page.locator('.reading-footer')).toHaveCount(0);
  await page.getByRole('button', {name:'Close',exact:true}).click();
  await page.reload();
  await expect(page.locator('dialog')).toHaveCount(0);
});

test('goals offer the encyclopedia once an item with a reading is encountered', async ({page}) => {
  await openFixture(page, manuscript.replace('A grain explanation.', '').replace('A stone explanation.', ''));
  const book = page.getByRole('button', {name:'Encyclopedia', exact:true});
  const goals = page.getByRole('button', {name:'Read this chapter'});
  await goals.click();
  await expect(book).toHaveCount(0);
  await page.getByRole('button', {name:'Close', exact:true}).click();
  await page.locator('[data-item="name:Grain"]').dragTo(page.locator('[data-item="name:Stone"]'));
  await expect(page.locator('dialog.wonder').getByRole('link', {name:'Encyclopedia'})).toHaveCount(0);
  await page.getByRole('button', {name:'Close', exact:true}).click();
  await goals.click();
  await book.click();
  await expect(page.locator('.encyclopedia-list a')).toHaveText(['Flour']);
});

test('Introductions, Goals and wonders dismiss on taps without mistaking selection for a tap', async ({ page }) => {
  await page.setViewportSize({ width: 320, height: 600 });
  await page.route('**/library-fixture/story.md', route => route.fulfill({ contentType: 'text/markdown', body: manuscript }));
  await page.goto('/index.html?story=library-fixture/story.md');
  await page.getByRole('button', { name: 'Start', exact: true }).click();
  const backdrop = page.locator('.game-dialog-layer');
  const outside = () => backdrop.click({ position: { x: 4, y: 4 } });
  await expect(page.getByRole('button', { name: 'Begin', exact: true })).toBeVisible();
  await outside();
  await expect(page.locator('dialog')).toHaveCount(0);
  const goals = page.getByRole('button', { name: 'Read this chapter' });
  await goals.click();
  const dialog = page.locator('dialog'), close = page.getByRole('button', { name: 'Close', exact: true });
  await expect(close.locator('svg')).toBeVisible();
  await expect(page.getByRole('button', { name: 'Encyclopedia', exact: true })).toBeVisible();
  const popup = (await dialog.locator('.reading-band').boundingBox())!, x = (await close.boundingBox())!;
  expect([x.width, x.height]).toEqual([44, 44]);
  expect(x.x + x.width).toBeLessThanOrEqual(popup.x + popup.width);
  expect(x.y - popup.y).toBeLessThan(30);
  const footer = (await page.locator('.chapter-actions').boundingBox())!;
  expect(footer.height).toBe(44);
  expect(footer.y).toBeGreaterThanOrEqual(popup.y + popup.height);
  expect(footer.y + footer.height).toBe(600);
  await page.locator('.chapter-popup .reading-text').click();
  await expect(dialog).toHaveCount(0);
  await goals.click();
  // A text-selection gesture ending outside must not become a backdrop dismissal.
  const prose = (await page.locator('.chapter-popup .reading-text').boundingBox())!;
  expect(prose.x + prose.width / 2).toBeCloseTo(popup.x + popup.width / 2, 0);
  const task = (await page.locator('.chapter-popup .intro-task').boundingBox())!;
  expect(task.y).toBeGreaterThan(prose.y + prose.height);
  expect(task.y + task.height).toBeLessThan(popup.y + popup.height);
  await page.mouse.move(prose.x + 10, prose.y + 10); await page.mouse.down();
  await page.mouse.move(4, 4); await page.mouse.up();
  await expect(dialog).toBeVisible();
  // Start below the band so the reverse drag into the text isn't a swipe down to Home.
  await page.mouse.move(4, popup.y + popup.height + 4);
  await page.mouse.down(); await page.mouse.move(prose.x + 10, prose.y + 10); await page.mouse.up();
  await expect(dialog).toBeVisible();
  await outside();
  await expect(dialog).toHaveCount(0);
  await expect(goals).toBeFocused();
  await goals.click(); await close.click();
  await expect(dialog).toHaveCount(0);
  await page.locator('[data-item="name:Grain"]').dragTo(page.locator('[data-item="name:Stone"]'));
  await expect(dialog.getByRole('button', {name:'Close', exact:true})).toBeFocused();
  await dialog.locator('.reading-text').click();
  await expect(dialog).toHaveCount(0);
  await goals.click();
  await expect(page.getByRole('button', { name: 'Restart' })).toBeVisible();
  await expect(page.getByRole('button', {name:'Encyclopedia', exact:true})).toBeVisible();
});

test('the compact chapter row opens the book through either its icon or label and keeps long prose scrollable', async ({ page }) => {
  await page.setViewportSize({ width: 320, height: 600 });
  const text = manuscript.replace('- Tool\n', '- Extra\n\n  Extra description.\n\n- Tool\n')
    .replace('Workshop introduction.', Array.from({ length: 20 }, () => 'Workshop introduction.').join('\n\n'));
  await openFixture(page, text);
  const goals = page.getByRole('button', { name: 'Read this chapter' });
  await goals.click();
  const book = page.getByRole('button', { name: 'Encyclopedia', exact: true });
  const label = book.locator('.chapter-book-label');
  const body = page.locator('.chapter-popup .reading-text');
  expect(await body.evaluate(el => el.scrollHeight > el.clientHeight)).toBe(true);
  await body.evaluate(el => { el.scrollTop = el.scrollHeight; });
  await expect(page.getByRole('button', { name: 'Close', exact: true })).toBeInViewport();
  await expect(book).toBeInViewport();
  const bookBox = (await book.boundingBox())!, row = (await page.locator('.chapter-actions').boundingBox())!;
  const restart = (await page.getByRole('button', { name: 'Restart', exact: true }).boundingBox())!;
  expect(restart.x).toBeCloseTo(row.x, 0);
  expect((restart.x + bookBox.x + bookBox.width) / 2).toBeCloseTo(row.x + row.width / 2, 0);
  expect(bookBox.y + bookBox.height / 2).toBeCloseTo(restart.y + restart.height / 2, 0);
  const prose = (await body.boundingBox())!;
  expect(bookBox.y).toBeGreaterThanOrEqual(prose.y + prose.height);
  await expect(label).toHaveCSS('text-decoration-line', 'none');
  await label.hover();
  await expect(label).toHaveCSS('text-decoration-line', 'none');
  expect(await book.evaluate(el => getComputedStyle(el).borderWidth)).toBe('0px');
  const restartControl = page.getByRole('button', {name:'Restart', exact:true});
  await expect(restartControl.locator('.popup-action-icon')).toBeVisible();
  await expect(book.locator('.popup-action-icon')).toBeVisible();
  await page.addStyleTag({content:'.chapter-actions{width:112px}'});
  await expect(page.locator('.chapter-actions')).toHaveClass(/icons-only/);
  await expect(restartControl.locator('.popup-action-icon')).toBeVisible();
  await expect(book.locator('.popup-action-icon')).toBeVisible();
  await expect(restartControl).toBeVisible();
  await expect(book).toBeVisible();
  await book.click();
  await expect(page.getByRole('dialog', {name:'Encyclopedia',exact:true})).toBeVisible();
  await page.getByRole('button', {name:'Close',exact:true}).click();
  await page.evaluate(() => [...document.querySelectorAll('style')].find(node => node.textContent?.includes('width:112px'))?.remove());
  await goals.click();
  await expect(book.locator('.popup-action-icon')).toBeVisible();
  await book.locator('.chapter-book-icon').click();
  await expect(page.getByRole('dialog', { name: 'Encyclopedia', exact: true })).toBeVisible();
  await page.getByRole('button', { name: 'Close', exact: true }).click();
  await goals.click(); await label.click();
  await expect(page.getByRole('dialog', { name: 'Encyclopedia', exact: true })).toBeVisible();
  await page.getByRole('button', { name: 'Close', exact: true }).click();
  await goals.click();
  await page.getByRole('button', { name: 'Close', exact: true }).focus();
  await page.keyboard.press('Tab');
  // Chromium exposes the scrollable prose as a keyboard scroll target.
  await expect(body).toBeFocused();
  await page.keyboard.press('Tab');
  await expect(restartControl).toBeFocused();
  await page.keyboard.press('Tab');
  await expect(book).toBeFocused();
  expect(await book.evaluate(el => getComputedStyle(el).outlineStyle)).toBe('none');
  await page.keyboard.press('Enter');
  await expect(page.getByRole('dialog', { name: 'Encyclopedia', exact: true })).toBeVisible();
});

test('The encyclopedia includes retired discoveries in the index; reading, Index, page-local Close, reload and reset preserve their boundaries', async ({ page }) => {
  await openFixture(page);
  await page.getByRole('button', { name: 'Read this chapter' }).click();
  await expect(page.getByRole('button', { name: 'Encyclopedia', exact: true })).toBeVisible();
  await page.getByRole('button', { name: 'Close', exact: true }).click();
  await page.locator('[data-item="name:Grain"]').dragTo(page.locator('[data-item="name:Stone"]'));
  await expect(page.locator('dialog.wonder .open-book')).toHaveCount(0);
  await expect(page.locator('dialog.wonder')).toBeVisible();
  await expect(page.locator('dialog button')).toHaveCount(1);
  await expect(page.getByRole('button', { name: 'Index', exact: true })).toHaveCount(0);
  await page.getByRole('button', { name: 'Close', exact: true }).click();
  await page.reload();
  await page.getByRole('button', { name: 'Read this chapter' }).click();
  await page.getByRole('button', { name: 'Encyclopedia', exact: true }).click();
  await expect(page.locator('.encyclopedia-list a')).toHaveText(['Grain', 'Stone', 'Flour']);
  await page.getByRole('link', { name: 'Grain', exact: true }).click();
  await expect(page.locator('dialog .reading-text')).toHaveText('A grain explanation.');
  await expect(page.locator('dialog.wonder .open-book')).toHaveCount(0);
  await expect(page.getByRole('button', { name: 'Close', exact: true })).toHaveCount(1);
  await page.getByRole('button', { name: 'Index', exact: true }).click();
  await expect(page.getByRole('dialog', { name: 'Encyclopedia', exact: true })).toBeVisible();
  await expect(page.getByRole('link', { name: 'Grain', exact: true })).toBeFocused();
  await page.getByRole('button', { name: 'Close', exact: true }).click();
  await expect(page.locator('dialog')).toHaveCount(0);
  await page.getByRole('button', { name: 'Read this chapter' }).click();
  await page.getByRole('button', {name: 'Restart', exact: true}).click();
  await page.getByRole('button', { name: 'Restart chapter' }).click();
  await expect(page.locator('dialog button')).toHaveCount(1);
  await page.getByRole('button', { name: 'Begin', exact: true }).click();
  await page.getByRole('button', { name: 'Read this chapter' }).click();
  await expect(page.getByRole('button', { name: 'Encyclopedia', exact: true })).toBeVisible();
});

test('hovered and pressed described items get a book, through drag and lingering release', async ({ page }) => {
  await page.emulateMedia({ reducedMotion: 'reduce' });
  await openFixture(page);
  const grain = page.locator('[data-item="name:Grain"]'), stone = page.locator('[data-item="name:Stone"]');
  const book = grain.locator('.reading-indicator');
  await expect(book).toBeHidden();
  await grain.hover();
  await expect(book).toBeVisible();
  await expect(stone.locator('.reading-indicator')).toBeHidden();
  await page.mouse.move(5, 700);
  await expect(book).toBeHidden();
  const box = (await grain.boundingBox())!;
  await page.mouse.move(box.x + 20, box.y + 20); await page.mouse.down();
  await expect(book).toBeVisible();
  await expect(stone).toHaveClass(/possible/);
  await expect(stone.locator('.reading-indicator')).toBeHidden();
  expect(await book.evaluate(el => getComputedStyle(el).animationName)).toBe('none');
  expect(await book.locator('.open-book').evaluate(el => [getComputedStyle(el).width, getComputedStyle(el).height])).toEqual(['12.5px', '11.5px']);
  expect(await book.evaluate(el => getComputedStyle(el).opacity)).toBe('0.7');
  expect(await book.evaluate(el => getComputedStyle(el).filter)).toBe('saturate(0.3)');
  await page.mouse.move(70, 550, { steps: 4 });
  await expect(book).toBeVisible();
  await page.mouse.up(); await page.mouse.move(5, 700);
  await expect(book).toBeVisible();
  await page.waitForTimeout(450);
  await expect(book).toBeHidden();
  await grain.dblclick();
  await expect(page.getByRole('dialog', { name: 'Encyclopedia', exact: true })).toBeVisible();
  await expect(page.locator('.encyclopedia-pages')).toHaveClass(/show-detail/);
  await expect(page.locator('.encyclopedia-reading')).toHaveText('A grain explanation.');
  await expect(page.locator('dialog .open-book')).toHaveCount(0);
  await page.getByRole('button', { name: 'Index', exact: true }).click();
  await expect(page.locator('.encyclopedia-list a')).toHaveText(['Grain', 'Stone']);
  await page.getByRole('button', { name: 'Close', exact: true }).click();
  await expect(book).toBeHidden();
});

test('long mobile encyclopedia scrolls without horizontal overflow and supports stable pages, Index scroll/focus and Escape', async ({ page }) => {
  const entries = Array.from({ length: 30 }, (_, i) => `- Entry ${String(i).padStart(2, '0')}\n\n  Description ${i}.`).join('\n\n');
  await page.setViewportSize({ width: 320, height: 600 });
  await openFixture(page, manuscript.replace('- Tool\n', `${entries}\n\n- Tool\n`));
  // This deliberately overcrowded inventory is only a long-index fixture.
  await page.getByRole('button', { name: 'Read this chapter' }).focus();
  await page.keyboard.press('Enter');
  await page.getByRole('button', { name: 'Encyclopedia', exact: true }).click();
  const list = page.locator('.encyclopedia-list');
  expect(await list.evaluate(el => el.scrollHeight > el.clientHeight)).toBe(true);
  await list.evaluate(el => { el.scrollTop = el.scrollHeight; });
  expect(await list.evaluate(el => el.scrollTop)).toBeGreaterThan(0);
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true);
  const dialogNode = (await page.locator('dialog').elementHandle())!;
  const indexNode = (await page.locator('.encyclopedia-index').elementHandle())!;
  const entry = page.getByRole('link', { name: 'Entry 29', exact: true });
  await entry.focus();
  const scroll = await list.evaluate(el => el.scrollTop);
  await page.keyboard.press('Enter');
  await expect(page.locator('dialog .reading-text')).toHaveText('Description 29.');
  expect(await dialogNode.evaluate(el => el.isConnected)).toBe(true);
  expect(await indexNode.evaluate(el => el.isConnected)).toBe(true);
  await expect(page.locator('.encyclopedia-index')).toHaveAttribute('inert', '');
  await expect(page.locator('.encyclopedia-index')).toHaveAttribute('aria-hidden', 'true');
  await expect(list).toHaveCSS('scrollbar-color', 'auto');
  const back = page.getByRole('button', { name: 'Index', exact: true });
  await expect(page.getByRole('button', { name: 'Close', exact: true })).toHaveCount(1);
  await expect(page.locator('.encyclopedia-detail [data-command="close"]')).toHaveCount(1);
  await back.focus();
  const inactiveClose = page.locator('.encyclopedia-index [data-command="close"]');
  await inactiveClose.evaluate(el => (el as HTMLElement).focus());
  await expect(inactiveClose).not.toBeFocused();
  await expect(back).toBeFocused();
  // Enter must activate Index, never the off-page index Close.
  await page.keyboard.press('Enter');
  await expect(entry).toBeFocused();
  expect(await list.evaluate(el => el.scrollTop)).toBeCloseTo(scroll, 0);
  await expect(entry).toHaveAttribute('aria-current', 'true');
  await expect(page.locator('.encyclopedia-detail')).toHaveAttribute('inert', '');
  await expect(page.locator('.encyclopedia-detail')).toHaveAttribute('aria-hidden', 'true');
  await entry.click();
  await page.keyboard.press('Escape');
  await expect(page.getByRole('dialog', { name: 'Encyclopedia', exact: true })).toBeVisible();
  await page.keyboard.press('Escape');
  await expect(page.locator('dialog')).toHaveCount(0);
});

test('touch opens an encyclopedia entry at the start of play and dismisses reopened goals through their backdrop', async ({ browser }) => {
  const context = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
  const page = await context.newPage();
  await openFixture(page);
  const grain = page.locator('[data-item="name:Grain"]'), box = (await grain.boundingBox())!;
  await page.touchscreen.tap(box.x + 20, box.y + 20);
  await expect(page.locator('dialog')).toHaveCount(0);
  await page.touchscreen.tap(box.x + 20, box.y + 20);
  await expect(page.getByRole('dialog', { name: 'Encyclopedia', exact: true })).toBeVisible();
  await expect(page.locator('dialog .reading-text')).toHaveText('A grain explanation.');
  await expect(page.locator('dialog .open-book')).toHaveCount(0);
  await expect(page.getByRole('button', { name: 'Index', exact: true })).toBeVisible();
  await expect(page.getByRole('button', { name: 'Close', exact: true })).toHaveCount(1);
  await page.getByRole('button', { name: 'Close', exact: true }).tap();
  await expect(page.locator('dialog')).toHaveCount(0);
  await page.getByRole('button', { name: 'Read this chapter' }).tap();
  await expect(page.locator('dialog.chapter-popup')).toBeVisible();
  await page.touchscreen.tap(4, 4);
  await expect(page.locator('dialog')).toHaveCount(0);
  await context.close();
});

test('the active page is centered with a facing edge; wide proportions expose both pages', async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 800 });
  await page.emulateMedia({ reducedMotion: 'reduce' });
  await openFixture(page, manuscript.replace('- Tool\n', '- Extra\n\n  Extra description.\n\n- Tool\n'));
  await page.getByRole('button', { name: 'Read this chapter' }).click();
  const glyph = page.getByRole('button', { name: 'Encyclopedia', exact: true }).locator('svg');
  expect(await glyph.evaluate(el => [getComputedStyle(el).width, getComputedStyle(el).height])).toEqual(['19px', '19px']);
  await page.getByRole('button', { name: 'Encyclopedia', exact: true }).click();
  const dialog = page.getByRole('dialog', { name: 'Encyclopedia', exact: true });
  const index = page.locator('.encyclopedia-index'), detail = page.locator('.encyclopedia-detail');
  const pages = page.locator('.encyclopedia-pages'), spine = page.locator('.encyclopedia-spine');
  const node = (await dialog.elementHandle())!;
  for (const width of [320, 390, 639]) {
    await page.setViewportSize({ width, height: 800 });
    await expect(index).toHaveAttribute('aria-hidden', 'false');
    await expect(detail).toHaveAttribute('aria-hidden', 'true');
    expect(await detail.evaluate(el => (el as HTMLElement).inert)).toBe(true);
    await expect(page.getByRole('heading', { name: 'Index', exact: true })).toBeVisible();
    await expect(page.getByRole('button', { name: 'Close', exact: true })).toHaveCount(1);
    expect(await page.getByRole('heading', { name: 'Index', exact: true }).evaluate(el => !!el.closest('.encyclopedia-index .encyclopedia-header'))).toBe(true);
    expect(await page.getByRole('button', { name: 'Close', exact: true }).evaluate(el => !!el.closest('.encyclopedia-index'))).toBe(true);
    const viewport = (await pages.boundingBox())!, left = (await index.boundingBox())!, fold = (await spine.boundingBox())!, right = (await detail.boundingBox())!;
    expect(viewport.x).toBe(0);
    expect(viewport.width).toBe(width);
    expect(left.x + left.width / 2).toBeCloseTo(width / 2, 0);
    expect(left.x).toBeGreaterThan(0);
    expect(fold.width).toBeCloseTo(12, 0);
    expect(right.x).toBeLessThan(width);
    expect(right.x + right.width).toBeGreaterThan(width);
    expect(await page.evaluate(() => !!document.elementFromPoint(innerWidth - 1, 400)?.closest('.encyclopedia-track'))).toBe(true);
    await page.getByRole('link', { name: 'Stone', exact: true }).click();
    await expect(index).toHaveAttribute('aria-hidden', 'true');
    await expect(detail).toHaveAttribute('aria-hidden', 'false');
    expect(await index.evaluate(el => (el as HTMLElement).inert)).toBe(true);
    await expect(page.getByRole('heading', { name: 'Index', exact: true })).toHaveCount(0);
    await expect(page.getByRole('button', { name: 'Close', exact: true })).toHaveCount(1);
    await expect(detail.locator('[data-command="close"]')).toHaveCount(1);
    expect(await page.getByRole('button', { name: 'Index', exact: true }).evaluate(el => !!el.closest('.encyclopedia-detail .encyclopedia-header'))).toBe(true);
    const closeBox = (await page.getByRole('button', { name: 'Close', exact: true }).boundingBox())!;
    const indexBox = (await page.getByRole('button', { name: 'Index', exact: true }).boundingBox())!;
    expect(closeBox.x).toBeGreaterThan(indexBox.x + indexBox.width);
    expect(closeBox.y).toBeCloseTo(indexBox.y, 0);
    const turned = (await detail.boundingBox())!;
    expect(turned.x + turned.width / 2).toBeCloseTo(width / 2, 0);
    expect(turned.width).toBeCloseTo(left.width, 0);
    const facing = (await index.boundingBox())!;
    expect(facing.x).toBeLessThan(0);
    expect(facing.x + facing.width).toBeGreaterThan(0);
    expect(await page.evaluate(() => !!document.elementFromPoint(1, 400)?.closest('.encyclopedia-track'))).toBe(true);
    expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBe(width);
    expect(await page.locator('.encyclopedia-track').evaluate(el => getComputedStyle(el).transitionDuration)).toBe('0s');
    await expect(detail.locator('.reading-text')).toHaveText('A stone explanation.');
    expect(await node.evaluate(el => el.isConnected)).toBe(true);
    await page.getByRole('button', { name: 'Index', exact: true }).click();
    await expect(page.getByRole('link', { name: 'Stone', exact: true })).toBeFocused();
    await expect(page.getByRole('link', { name: 'Stone', exact: true })).toHaveAttribute('aria-current', 'true');
  }
  await page.setViewportSize({ width: 1024, height: 1366 });
  await expect(detail).toHaveAttribute('inert', '');
  const tabletPage = (await index.boundingBox())!, tabletWindow = (await pages.boundingBox())!;
  const facingPage = (await detail.boundingBox())!;
  expect(tabletPage.x + tabletPage.width / 2).toBeCloseTo(512, 0);
  expect(tabletPage.width / tabletPage.height).toBeCloseTo(.7, 2);
  expect(tabletWindow.x).toBe(0);
  expect(tabletWindow.width).toBe(1024);
  expect(facingPage.x + facingPage.width).toBeGreaterThan(1024);
  expect(await detail.locator('.reading-text').evaluate(el => {
    const text = document.createRange(); text.selectNodeContents(el);
    const ink = text.getBoundingClientRect();
    return ink.width > 0 && ink.left < innerWidth;
  })).toBe(true);
  await expect.poll(() => page.evaluate(() => !!document.elementFromPoint(innerWidth - 1, innerHeight / 2)?.closest('.encyclopedia-track'))).toBe(true);
  await page.getByRole('link', { name: 'Grain', exact: true }).click();
  await expect(index.locator('.reading-close')).toBeHidden();
  expect((await index.boundingBox())!.x).toBeLessThan(0);
  expect(await page.evaluate(() => !!document.elementFromPoint(1, innerHeight / 2)?.closest('.encyclopedia-track'))).toBe(true);
  await page.setViewportSize({ width: 2200, height: 1800 });
  await expect(index).toHaveAttribute('inert', '');
  expect((await index.boundingBox())!.x).toBeLessThan(0);
  expect(await page.evaluate(() => !!document.elementFromPoint(1, innerHeight / 2)?.closest('.encyclopedia-track'))).toBe(true);
  for (const {width, height} of [{width: 600, height: 450}, {width: 1200, height: 900}]) {
    await page.setViewportSize({ width, height });
    await expect(index).toHaveAttribute('aria-hidden', 'false');
    await expect(detail).toHaveAttribute('aria-hidden', 'false');
    expect(await index.evaluate(el => (el as HTMLElement).inert)).toBe(false);
    expect(await detail.evaluate(el => (el as HTMLElement).inert)).toBe(false);
    await expect(page.getByRole('button', { name: 'Index', exact: true })).toHaveCount(0);
    await expect(page.getByRole('button', { name: 'Close', exact: true })).toHaveCount(1);
    await expect(detail.getByRole('button', { name: 'Close', exact: true })).toBeVisible();
    const viewport = (await pages.boundingBox())!, left = (await index.boundingBox())!, right = (await detail.boundingBox())!;
    expect(left.x).toBeGreaterThan(viewport.x);
    expect(left.width).toBeCloseTo(right.width, 0);
    expect(right.x).toBeCloseTo(left.x + left.width + 12, 0);
    expect(right.x + right.width).toBeLessThan(viewport.x + viewport.width);
    expect((left.x + right.x + right.width) / 2).toBeCloseTo(width / 2, 0);
    await page.getByRole('link', { name: 'Stone', exact: true }).click();
    await expect(detail.locator('.reading-text')).toHaveText('A stone explanation.');
    await expect(page.getByRole('link', { name: 'Stone', exact: true })).toBeFocused();
    expect(await node.evaluate(el => el.isConnected)).toBe(true);
  }
  // The book stays at its height cap on both sides of this aspect-ratio boundary.
  await page.setViewportSize({ width: 1400, height: 1120 });
  await expect(index).toHaveAttribute('aria-hidden', 'false');
  const cappedHeight = (await dialog.boundingBox())!.height;
  await page.setViewportSize({ width: 1400, height: 1121 });
  await expect(index).toHaveAttribute('inert', '');
  expect((await dialog.boundingBox())!.height).toBe(cappedHeight);
  await page.setViewportSize({ width: 1400, height: 1120 });
  await expect(index).toHaveAttribute('aria-hidden', 'false');
  await page.setViewportSize({ width: 390, height: 800 });
  await expect(index).toHaveAttribute('inert', '');
  await expect(page.getByRole('button', { name: 'Index', exact: true })).toBeFocused();
  await page.setViewportSize({ width: 1100, height: 800 });
  await expect(page.getByRole('link', { name: 'Stone', exact: true })).toBeFocused();
  await page.keyboard.press('Escape');
  await expect(page.locator('dialog')).toHaveCount(0);
  await expect(page.getByRole('button', { name: 'Read this chapter' })).toBeEnabled();
  // A wide browser still has a narrow game area alongside the authoring pane.
  await openDebugPanel(page);
  await page.getByRole('button', { name: 'Read this chapter' }).click();
  await page.getByRole('button', { name: 'Encyclopedia', exact: true }).click();
  await expect(index).toHaveAttribute('aria-hidden', 'false');
  await expect(detail).toHaveAttribute('inert', '');
  await expect(index.getByRole('button', { name: 'Close', exact: true })).toBeVisible();
  const game = (await page.locator('#app').boundingBox())!, previewPage = (await index.boundingBox())!;
  expect(previewPage.x + previewPage.width / 2).toBeCloseTo(game.x + game.width / 2, 0);
  expect((await pages.boundingBox())!.width).toBeCloseTo(game.width, 0);
  expect(await page.evaluate(() => {
    const bounds = document.querySelector('#app')!.getBoundingClientRect();
    return !!document.elementFromPoint(bounds.right - 1, 400)?.closest('.encyclopedia-track');
  })).toBe(true);
});

test('mouse drags turn the book pages and preserve text selection', async ({ page }) => {
  await page.setViewportSize({ width: 1024, height: 1366 });
  await page.emulateMedia({ reducedMotion: 'reduce' });
  await openFixture(page);
  await page.locator('[data-item="name:Grain"]').focus();
  await page.keyboard.press('Enter');
  const pages = page.locator('.encyclopedia-pages');
  await expect(pages).toHaveClass(/show-detail/);
  const header = (await page.locator('.encyclopedia-detail-toolbar').boundingBox())!;
  const headerX = header.x + header.width / 2, headerY = header.y + header.height / 2;
  const drag = async (x: number, y: number, dx: number) => {
    await page.mouse.move(x, y);
    await page.mouse.down();
    await page.mouse.move(x + dx, y, { steps: 5 });
    await page.mouse.up();
  };
  await drag(headerX, headerY, 120);
  await expect(pages).not.toHaveClass(/show-detail/);
  const stone = (await page.getByRole('link', { name: 'Stone', exact: true }).boundingBox())!;
  await drag(stone.x + 180, stone.y + stone.height / 2, -120);
  await expect(pages).toHaveClass(/show-detail/);
  await expect(page.locator('.encyclopedia-reading')).toHaveText('A grain explanation.');
  const ink = await page.locator('.encyclopedia-reading .reading-text').evaluate(el => {
    const range = document.createRange(); range.selectNodeContents(el.querySelector('p')!);
    const rect = range.getBoundingClientRect();
    return { x: rect.x, y: rect.y, width: rect.width, height: rect.height };
  });
  await drag(ink.x + 1, ink.y + ink.height / 2, ink.width - 2);
  await expect.poll(() => page.evaluate(() => getSelection()?.toString())).toContain('grain explanation');
  await expect(pages).toHaveClass(/show-detail/);
  await drag(headerX, headerY, -120);
  await expect(page.locator('dialog')).toHaveCount(0);
});

test('chapter opening chooses first, previous selection, then latest shown wonder; mobile always opens the index', async ({ page }) => {
  await page.setViewportSize({ width: 1000, height: 800 });
  await openFixture(page, manuscript.replace('Finish -- Final', 'Finish -- Unfinished')
    .replace('- Tool\n', '- Extra\n\n  Extra description.\n\n- Tool\n')
    .replace('- Final\n', '- Final\n\n  Final explanation.\n\n- Unfinished\n')
    + '- Final [preserve] + Tool [preserve] -> Unfinished\n');
  const openBook = async () => {
    await page.getByRole('button', { name: 'Read this chapter' }).click();
    await page.getByRole('button', { name: 'Encyclopedia', exact: true }).click();
  };
  const close = () => page.getByRole('button', { name: 'Close', exact: true }).click();
  const selected = page.locator('.encyclopedia-list [aria-current]');
  await openBook();
  await expect(selected).toHaveText('Grain');
  await expect(page.locator('.encyclopedia-reading')).toHaveText('A grain explanation.');
  await page.getByRole('link', { name: 'Stone', exact: true }).click();
  await close(); await openBook();
  await expect(selected).toHaveText('Stone');
  await close(); await page.reload(); await openBook();
  await expect(selected).toHaveText('Stone');
  await close();
  await page.locator('[data-item="name:Grain"]').dragTo(page.locator('[data-item="name:Stone"]'));
  await page.getByRole('button', { name: 'Close', exact: true }).click();
  await page.locator('[data-item="name:Extra"]').dblclick();
  await expect(selected).toHaveText('Extra');
  await expect(page.locator('.encyclopedia-reading')).toHaveText('Extra description.');
  await close(); await page.reload(); await openBook();
  await expect(selected).toHaveText('Flour');
  await expect(page.locator('.encyclopedia-reading')).toHaveText('A flour explanation.');
  await close();
  await page.setViewportSize({ width: 390, height: 844 });
  await openBook();
  await expect(page.locator('.encyclopedia-pages')).not.toHaveClass(/show-detail/);
  await expect(page.locator('.encyclopedia-detail')).toHaveAttribute('inert', '');
  await close();
  await page.locator('[data-item="name:Flour"]').dragTo(page.locator('[data-item="name:Tool"]'));
  await page.getByRole('button', { name: 'Close', exact: true }).click();
  await page.setViewportSize({ width: 1000, height: 800 });
  await page.locator('[data-item="name:Extra"]').dblclick();
  await expect(selected).toHaveText('Extra');
  await close(); await page.reload(); await openBook();
  await expect(selected).toHaveText('Final');
  await expect(page.locator('.encyclopedia-reading')).toHaveText('Final explanation.');
});

test('story restart clears wonder history and the previous selection', async ({ page }) => {
  await page.setViewportSize({ width: 1000, height: 800 });
  const text = manuscript.replace('- Grain [transform] + Stone [consume] -> Flour', '- Grain [preserve] + Stone [preserve] -> Flour')
    .replace('- Tool\n', '- Extra\n\n  Extra description.\n\n- Tool\n');
  await openFixture(page, text);
  await page.locator('[data-item="name:Grain"]').dragTo(page.locator('[data-item="name:Stone"]'));
  await page.getByRole('button', { name: 'Close', exact: true }).click();
  await page.locator('[data-item="name:Stone"]').dblclick();
  await page.getByRole('button', { name: 'Close', exact: true }).click();
  await page.getByRole('button', { name: 'Read this chapter' }).click();
  await page.getByRole('button', {name: 'Restart', exact: true}).click();
  await page.getByRole('button', { name: 'Restart chapter' }).click();
  await page.getByRole('button', { name: 'Begin', exact: true }).click();
  await page.getByRole('button', { name: 'Read this chapter' }).click();
  await page.getByRole('button', { name: 'Encyclopedia', exact: true }).click();
  // Flour's reading is no longer encountered, so the previous Stone visit wins.
  await expect(page.locator('.encyclopedia-list [aria-current]')).toHaveText('Stone');
  await page.getByRole('button', { name: 'Close', exact: true }).click();
  await page.getByRole('button', { name: 'Read this chapter' }).click();
  await page.getByRole('button', {name: 'Restart', exact: true}).click();
  await page.getByRole('button', {name: 'Restart story...', exact: true}).click();
  await page.getByRole('button', { name: 'Restart story', exact: true }).click();
  await page.getByRole('button', { name: 'Begin', exact: true }).click();
  await page.getByRole('button', { name: 'Read this chapter' }).click();
  await page.getByRole('button', { name: 'Encyclopedia', exact: true }).click();
  await expect(page.locator('.encyclopedia-list [aria-current]')).toHaveText('Grain');
  await expect(page.locator('.encyclopedia-reading')).toHaveText('A grain explanation.');
  const history = await page.evaluate(() => {
    const key = Object.keys(localStorage).find(key => key.startsWith('combination-progress-v2:'));
    return key && JSON.parse(localStorage.getItem(key)!).view.encyclopedia;
  });
  expect(history).toEqual({ selected: 'name:Grain' });
});

test('opening a late entry selects it and scrolls the index into view in the spread', async ({ page }) => {
  await page.setViewportSize({ width: 1000, height: 700 });
  const entries = Array.from({ length: 30 }, (_, i) => `- Entry ${String(i).padStart(2, '0')}\n\n  Description ${i}.`).join('\n\n');
  await openFixture(page, manuscript.replace('- Tool\n', `${entries}\n\n- Tool\n`));
  // Keyboard activation avoids the intentionally crowded fixture's overlapping tiles.
  await page.locator('[data-item="name:Entry 29"]').focus();
  await page.keyboard.press('Enter');
  await expect(page.locator('.encyclopedia-reading')).toHaveText('Description 29.');
  const selected = page.getByRole('link', { name: 'Entry 29', exact: true });
  await expect(selected).toHaveAttribute('aria-current', 'true');
  const row = (await selected.boundingBox())!, list = (await page.locator('.encyclopedia-list').boundingBox())!;
  expect(row.y).toBeGreaterThanOrEqual(list.y);
  expect(row.y + row.height).toBeLessThanOrEqual(list.y + list.height + 1);
  expect(await page.locator('.encyclopedia-list').evaluate(el => el.scrollTop)).toBeGreaterThan(0);
  expect(await page.locator('.encyclopedia-pages').evaluate(el => el.scrollLeft)).toBe(0);
});

test('keyboard activation opens the same entry at the start of play; Index and Escape reveal only encountered descriptions', async ({ page }) => {
  await openFixture(page);
  const grain = page.locator('[data-item="name:Grain"]');
  await grain.focus(); await page.keyboard.press('Enter');
  await expect(page.getByRole('dialog', { name: 'Encyclopedia', exact: true })).toBeVisible();
  await expect(page.locator('.encyclopedia-pages')).toHaveClass(/show-detail/);
  await expect(page.locator('.encyclopedia-reading')).toHaveText('A grain explanation.');
  await page.getByRole('button', { name: 'Index', exact: true }).click();
  await expect(page.locator('.encyclopedia-list a')).toHaveText(['Grain', 'Stone']);
  await expect(page.getByRole('link', { name: 'Grain', exact: true })).toBeFocused();
  await page.getByRole('button', { name: 'Close', exact: true }).click();
  await expect(page.locator('dialog')).toHaveCount(0);
  await grain.focus(); await page.keyboard.press('Space');
  await expect(page.locator('.encyclopedia-pages')).toHaveClass(/show-detail/);
  await page.keyboard.press('Escape');
  await expect(page.locator('.encyclopedia-pages')).not.toHaveClass(/show-detail/);
  await expect(page.locator('.encyclopedia-list a')).toHaveText(['Grain', 'Stone']);
  await page.keyboard.press('Escape');
  await expect(page.locator('dialog')).toHaveCount(0);
});

test('book controls and links stay undecorated even during keyboard navigation', async ({ page }) => {
  await openFixture(page);
  await page.locator('[data-item="name:Grain"]').dblclick();
  const index = page.getByRole('button', { name: 'Index', exact: true });
  const close = page.getByRole('button', { name: 'Close', exact: true });
  const noDecoration = async (control: typeof index) => {
    expect(await control.evaluate(el => getComputedStyle(el).outlineStyle)).toBe('none');
    expect(await control.evaluate(el => getComputedStyle(el).boxShadow)).toBe('none');
    expect(await control.evaluate(el => getComputedStyle(el).textDecorationLine)).toBe('none');
  };
  await expect(index).toBeFocused();
  await noDecoration(index);
  await page.keyboard.press('Tab');
  await expect(close).toBeFocused();
  await noDecoration(close);
  await page.keyboard.press('Shift+Tab');
  await expect(index).toBeFocused();
  await noDecoration(index);
  await page.keyboard.press('Enter');
  const entry = page.getByRole('link', { name: 'Grain', exact: true });
  await expect(entry).toBeFocused();
  await noDecoration(entry);
  await page.keyboard.press('Escape');
  await expect(page.locator('dialog')).toHaveCount(0);
});
