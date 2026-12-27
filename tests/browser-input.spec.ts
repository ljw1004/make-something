import { test, expect, type Locator, type Page } from '@playwright/test';

const manuscript = `# Input fixture
## Workshop
A **workshop** introduction.

![Reading illustration](illustration.svg)

**Goals**
- Finish -- Final
**Items**
- Grain

  A grain explanation.

- Stone

  A stone explanation.

- Flour

  A **flour** explanation.

- Tool

  A tool explanation.

- Final
**Combinations**
- Grain [transform] + Stone [consume] -> Flour
- Flour [preserve] + Tool [preserve] -> Final
`;

async function openFixture(page: Page, touch = false, source = manuscript) {
  await page.emulateMedia({ reducedMotion: 'reduce' });
  await page.route('**/input-fixture/story.md', route => route.fulfill({ contentType: 'text/markdown', body: source }));
  await page.route('**/input-fixture/illustration.svg', route => route.fulfill({ contentType: 'image/svg+xml', body: '<svg xmlns="http://www.w3.org/2000/svg" width="80" height="30"><rect width="80" height="30" fill="#765"/></svg>' }));
  await page.goto('/index.html?story=input-fixture/story.md');
  const start = page.getByRole('button', { name: 'Start', exact: true });
  if (touch) await start.tap(); else await start.click();
}

test.describe('Goals restart menu', () => {
  test.use({isMobile:true, hasTouch:true});

  test('earlier goals retain their bridge, reading and measured restart after reload', async ({page}) => {
    await openFixture(page, true, `# Bread
dialogs: ![Paper](illustration.svg)
## Mill
Grind the grain.
**Goals**
- Grind -- Flour
**Items**
- Grain

  Read about grain.

- Stone
- Flour
**Combinations**
- Grain [transform] + Stone [preserve] -> Flour
## Pantry
[If skipped] The flour is ready.
**Goals**
- Stock up -- Flour
## Bakery
Mix the dough.
--
The dough is resting.

${'Give it time to rise.\n\n'.repeat(24)}
**Goals**
- Find ingredients -- Flour
- next: Mix -- Dough
**Items**
- Water
- Dough
**Combinations**
- Flour [transform] + Water [consume] -> Dough
## Oven
Bake the bread.
**Goals**
- Bake -- Loaf
**Items**
- Heat
- Loaf
**Combinations**
- Dough [transform] + Heat [preserve] -> Loaf
`);
    const button = (name: string) => page.getByRole('button', {name, exact:true});
    const dialog = page.getByRole('dialog'), prose = dialog.locator('.reading-text');
    const item = (name: string) => page.locator(`[data-item="name:${name}"]`);
    const bakery = page.locator('.scene-page[data-chapter="2"]');
    await button('Begin').tap();
    await item('Grain').dragTo(item('Stone'));
    await button('Continue story').tap();
    await expect(dialog).toContainText('The flour is ready.');
    await button('Begin').tap();
    const arrival = await item('Flour').boundingBox();
    await item('Flour').dragTo(item('Water'));
    await button('Continue story').tap();
    await button('Begin').tap();
    await page.reload();
    await expect(page.locator('.scene-page')).toHaveCount(3);
    await page.keyboard.press('ArrowLeft');
    await expect(bakery).toBeInViewport();
    await expect(bakery.locator('.objective-line.done .goal-text')).toHaveText(['Mix']);
    await bakery.getByRole('button').tap();
    await expect(prose).toContainText('The flour is ready.');
    await expect(prose).toContainText('The dough is resting.');
    await expect(dialog.locator('.intro-task .done .goal-text')).toHaveText(['Mix']);
    await button('Encyclopedia').tap();
    await button('Close').tap();
    await expect(bakery).toBeInViewport();
    await bakery.getByRole('button').tap();
    await prose.evaluate(el => { el.scrollTop = 130; });
    const ask = async () => {
      await button('Restart').tap();
      await button('Restart from this chapter...').tap();
      await expect(dialog.getByRole('heading')).toHaveText('Restart from this chapter?');
    };
    await ask();
    await expect(dialog).not.toContainText(/\d/);
    await expect(dialog).toContainText('this chapter and all later chapters');
    const confirm = button('Restart from this chapter');
    await expect(confirm).toHaveCSS('background-color','rgb(135, 45, 56)');
    await expect(confirm).toHaveCSS('color','rgb(255, 255, 255)');
    await button('Cancel').tap();
    await expect(prose).toContainText('The dough is resting.');
    expect(await prose.evaluate(el => el.scrollTop)).toBe(130);
    await expect(item('Dough')).toHaveCount(1);
    await expect(item('Flour')).toHaveCount(0);
    await ask();
    await confirm.tap();
    await expect(dialog).toContainText('Mix the dough.');
    await expect(dialog).toContainText('The flour is ready.');
    await button('Begin').tap();
    await expect(page.locator('.scene-page')).toHaveCount(2);
    await expect(item('Heat')).toHaveCount(0);
    expect(await item('Flour').boundingBox()).toEqual(arrival);
    await expect(item('Water')).toBeInViewport();
  });

  test('tapping Restart story opens the confirmation', async ({page}) => {
    await openFixture(page, true);
    const button = (name: string) => page.getByRole('button', {name, exact:true});
    await button('Begin').tap();
    await button('Read this chapter').tap();
    const ask = async () => {
      await button('Restart').tap();
      await button('Restart story...').tap();
      await expect(page.getByRole('heading', {name:'Restart this story?'})).toBeVisible();
    };
    await ask();
    const band = page.locator('dialog .reading-band');
    await expect(band).toHaveCount(1);
    await expect(page.locator('dialog .reading-footer')).toHaveCount(0);
    await expect(page.locator('.game-dialog-layer')).toHaveCSS('background-color', 'rgba(0, 0, 0, 0)');
    await expect(band.getByRole('button')).toHaveText(['Cancel', 'Restart']);
    await expect(button('Cancel')).toBeFocused();
    await band.getByText('This cannot be undone.').tap();
    await expect(button('Restart')).toBeVisible();
    await ask();
    await page.touchscreen.tap(15, 70);
    await expect(button('Restart')).toBeVisible();
    await ask();
    await button('Restart story').tap();
    await expect(button('Begin')).toBeVisible();
  });
});

test.describe('reading popup swipes', () => {
  test.use({hasTouch:true});
  for (const input of ['mouse', 'touch'] as const) {
    test(`${input} keeps readings attached to the first chapter and pulls the story down to leave`, async ({page, browserName}) => {
      test.skip(input === 'touch' && browserName !== 'chromium', 'Touch injection uses Chromium CDP.');
      await openFixture(page, input === 'touch');
      await page.emulateMedia({reducedMotion:'no-preference'});
      const popup = page.getByRole('dialog', {name:'Story reading'});
      const client = input === 'touch' ? await page.context().newCDPSession(page) : undefined;
      async function drag(dx: number, dy = 0) {
        // Start mouse swipes in the line spacing so drags on letters still select.
        const box = (await popup.locator('.reading-text p').first().boundingBox())!;
        const x = box.x + box.width / 2;
        const y = box.y + (client ? box.height / 2 : 1);
        const board = page.locator('.game-surface');
        const top = (await popup.boundingBox())!.y;
        if (client) {
          await client.send('Input.dispatchTouchEvent', {type:'touchStart', touchPoints:[{x,y}]});
          await client.send('Input.dispatchTouchEvent', {type:'touchMove', touchPoints:[{x:x+dx,y:y+dy}]});
        } else {
          await page.mouse.move(x,y);
          await page.mouse.down();
          await page.mouse.move(x+dx,y+dy,{steps:4});
        }
        const offset = Math.max(0, dy);
        await expect.poll(async () => Math.round((await board.boundingBox())!.y)).toBe(offset);
        expect((await popup.boundingBox())!.y - top).toBeCloseTo(offset, 0);
        expect((await popup.boundingBox())!.x).toBe(0);
        if (client) await client.send('Input.dispatchTouchEvent', {type:'touchEnd', touchPoints:[]});
        else await page.mouse.up();
      }
      await expect(popup).toContainText('workshop introduction');
      await drag(120);
      await drag(-120);
      await expect(popup).toBeVisible();
      await popup.getByRole('button', {name:'Begin'}).click();
      const goals = page.getByRole('button', {name:'Read this chapter'});
      await goals.click();
      if (input === 'mouse') {
        const word = (await popup.locator('strong').boundingBox())!;
        const y = word.y + word.height / 2;
        await page.mouse.move(word.x + 1, y);
        await page.mouse.down();
        await page.mouse.move(word.x + word.width - 1, y, {steps:4});
        await page.mouse.up();
        expect(await page.evaluate(() => getSelection()?.toString())).toBe('workshop');
      }
      if (client) {
        await popup.locator('.reading-text').tap();
        await expect(popup).toHaveCount(0);
        await goals.click();
      } else {
        await popup.locator('.reading-text').click();
        await expect(popup).toBeVisible();
      }
      await drag(0, -120);
      await expect(popup).toBeVisible();
      await popup.getByRole('button', {name:'Close', exact:true}).click();
      await page.locator('[data-item="name:Grain"]').dragTo(page.locator('[data-item="name:Stone"]'));
      await expect(popup).toContainText('flour explanation');
      await drag(0, 120);
      await expect(page.locator('.story-carousel')).toBeVisible();
      await page.goto('/index.html?story=input-fixture/story.md');
      await expect(page.locator('[data-item="name:Flour"]')).toBeVisible();
      await expect(popup).toHaveCount(0);
    });
  }
});

test.describe('reading scroll', () => {
  async function settleReading(page: Page) {
    // WebKit can defer native focus scrolling until layout, after show() returns.
    await page.evaluate(() => new Promise<void>(resolve => requestAnimationFrame(() => requestAnimationFrame(() => resolve()))));
  }

  test('long introductions and successive rewards open at the beginning and preserve board scroll', async ({ page }) => {
    await page.setViewportSize({ width: 390, height: 664 });
    const reading = `![Opening illustration](large-illustration.svg)\n\nRead from the beginning. ${'The moving parts make a useful new toy. '.repeat(35)}`;
    const source = manuscript.replace('Finish -- Final', 'Finish -- Flour')
      .replace('A **workshop** introduction.', reading)
      .replace('A **flour** explanation.', reading.replaceAll('\n', '\n  '))
      + `\n## Next workshop\nTry the finished tool.\n\n**Goals**\n- Finish -- Final\n\n**Items**\n- Final\n\n  ${reading.replaceAll('\n', '\n  ')}\n`;
    await page.route('**/input-fixture/large-illustration.svg', route => route.fulfill({
      contentType: 'image/svg+xml',
      body: '<svg xmlns="http://www.w3.org/2000/svg" width="400" height="300"><rect width="400" height="300" fill="#376"/></svg>',
    }));
    async function expectReadingStart(button: string) {
      const dialog = page.locator('dialog');
      const illustration = dialog.locator('img').first();
      await illustration.evaluate(image => (image as HTMLImageElement).decode());
      await settleReading(page);
      const scroller = dialog.locator('.reading-text');
      if (button === 'Begin') {
        await expect(dialog.locator('.intro-goals')).toBeInViewport({ratio:1});
        await expect(dialog.getByRole('button', {name:button})).toBeInViewport({ratio:1});
      }
      expect(await scroller.evaluate(element => element.scrollHeight)).toBeGreaterThan(await scroller.evaluate(element => element.clientHeight));
      await expect.poll(() => scroller.evaluate(element => element.scrollTop)).toBe(0);
      const imageBox = (await illustration.boundingBox())!;
      const dialogBox = (await dialog.boundingBox())!;
      expect(imageBox.y).toBeGreaterThanOrEqual(dialogBox.y);
      await expect(page.getByRole('button', { name: button, exact: true })).toBeFocused();
    }
    await openFixture(page, false, source);
    await expectReadingStart('Begin');
    await page.keyboard.press('Enter');
    await page.locator('[data-item="name:Grain"]').dragTo(page.locator('[data-item="name:Stone"]'));
    await expectReadingStart('Close');
    await page.locator('dialog.wonder .reading-text').evaluate(element => { element.scrollTop = element.scrollHeight; });
    await page.getByRole('button', { name: 'Close', exact: true }).click();
    await page.getByRole('button', { name: 'Continue story', exact: true }).click();
    await page.getByRole('button', { name: 'Begin', exact: true }).click();
    const viewport = page.locator('.viewport');
    const before = await viewport.evaluate(element => element.scrollLeft);
    expect(before).toBeGreaterThan(0);
    await page.locator('[data-item="name:Flour"]').last().dragTo(page.locator('[data-item="name:Tool"]').last());
    await expectReadingStart('Close');
    await page.getByRole('button', { name: 'Close', exact: true }).click();
    expect(await viewport.evaluate(element => element.scrollLeft)).toBe(before);
  });

  test('live edits preserve wonder scroll and editor focus', async ({ page }) => {
    await page.setViewportSize({ width: 1280, height: 664 });
    const source = manuscript.replace('A **flour** explanation.', `Read this wonder. ${'The moving parts make a useful new toy. '.repeat(35)}`);
    await openFixture(page, false, source);
    await page.getByRole('button', { name: 'Begin', exact: true }).click();
    await page.getByRole('button', { name: 'Toggle debug panel' }).click();
    await page.locator('[data-item="name:Grain"]').dragTo(page.locator('[data-item="name:Stone"]'));
    const dialog = page.locator('dialog.wonder .reading-text');
    await expect(dialog).toBeVisible();
    await settleReading(page);
    expect(await dialog.evaluate(element => element.scrollTop)).toBe(0);
    await dialog.evaluate(element => { element.scrollTop = 160; });
    const editor = page.getByRole('textbox', { name: 'Story Markdown' });
    await editor.focus();
    await page.keyboard.press('ControlOrMeta+A');
    await page.keyboard.insertText(source.replace('Read this wonder.', 'Read this update.'));
    await expect(dialog).toContainText('Read this update.');
    await settleReading(page);
    expect(await dialog.evaluate(element => element.scrollTop)).toBe(160);
    await expect(editor).toBeFocused();
  });
});

async function selectedByDoubleClick(page: Page, target: Locator) {
  await page.evaluate(() => getSelection()?.removeAllRanges());
  await target.dblclick();
  return page.evaluate(() => getSelection()?.toString().trim());
}

test('only chapter and wonder prose can be selected in all four reading views', async ({ page }) => {
  // Both encyclopedia pages must be visible for their native selection checks.
  await page.setViewportSize({ width: 1100, height: 844 });
  await openFixture(page);
  const prose = page.locator('.reading-text');
  expect(await selectedByDoubleClick(page, prose.locator('strong'))).toBe('workshop');
  await page.getByRole('button', { name: 'Begin', exact: true }).click();
  expect(await selectedByDoubleClick(page, page.locator('.viewport'))).toBe('');
  await page.getByRole('button', { name: 'Read this chapter' }).click();
  expect(await selectedByDoubleClick(page, prose.locator('strong'))).toBe('workshop');
  // Selection can extend beyond the prose without selecting the popup controls.
  await page.evaluate(() => getSelection()?.removeAllRanges());
  const word = (await prose.locator('strong').boundingBox())!;
  await page.mouse.move(word.x + 1, word.y + word.height / 2);
  await page.mouse.down();
  await page.mouse.move(980, 830, { steps: 5 });
  await page.mouse.up();
  const selected = await page.evaluate(() => getSelection()?.toString());
  expect(selected).toContain('workshop');
  expect(selected).not.toMatch(/Restart|Encyclopedia/);
  await page.getByRole('button', { name: 'Close', exact: true }).click();
  await page.locator('[data-item="name:Grain"]').dragTo(page.locator('[data-item="name:Stone"]'));
  await expect(page.locator('dialog.wonder')).toBeVisible();
  expect(await selectedByDoubleClick(page, prose.locator('strong'))).toBe('flour');
  await page.getByRole('button', { name: 'Close', exact: true }).click();
  await page.locator('[data-item="name:Flour"]').dblclick();
  await expect(page.locator('dialog.encyclopedia')).toBeVisible();
  expect(await selectedByDoubleClick(page, page.locator('.encyclopedia-index h1'))).toBe('');
  expect(await selectedByDoubleClick(page, page.locator('.encyclopedia-detail strong'))).toBe('flour');
});

test('Safari gesture guards block board touchstart while preserving controls and reading selection', async ({ page }) => {
  await openFixture(page);
  async function defaults(target: Locator) {
    return target.evaluate(element => {
      const allowed = (event: Event) => element.dispatchEvent(event);
      const options = { bubbles: true, cancelable: true };
      const touch = (type: string, count: number) => {
        // Exercise the handlers in both Chromium and WebKit, without claiming
        // that synthetic events reproduce Safari's native zoom or magnifier UI.
        const event = new Event(type, options);
        Object.defineProperty(event, 'touches', { value: Array(count).fill({}) });
        return allowed(event);
      };
      return {
        selection: allowed(new Event('selectstart', options)),
        callout: allowed(new Event('contextmenu', options)),
        drag: allowed(new Event('dragstart', options)),
        gestures: ['gesturestart', 'gesturechange', 'gestureend'].map(type => allowed(new Event(type, options))),
        single: [touch('touchstart', 1), touch('touchmove', 1)],
        pinch: [touch('touchstart', 2), touch('touchmove', 2)],
      };
    });
  }
  const blocked = { selection: false, callout: false, drag: false, gestures: [false, false, false], single: [true, true], pinch: [false, false] };
  expect(await defaults(page.locator('.game-dialog-layer'))).toEqual(blocked);
  expect(await defaults(page.locator('.reading-text strong'))).toEqual({ ...blocked, selection: true, callout: true });
  expect(await defaults(page.locator('.reading-text img'))).toEqual(blocked);
  await page.getByRole('button', { name: 'Begin', exact: true }).click();
  const board = { ...blocked, single: [false, true] };
  expect(await defaults(page.locator('.world'))).toEqual(board);
  expect(await defaults(page.locator('[data-item="name:Grain"] .item-label'))).toEqual(board);
  expect(await defaults(page.locator('.objective-overlay .objectives'))).toEqual(blocked);
  await page.locator('.debug-toggle').click();
  expect(await defaults(page.locator('.mobile-debug h2'))).toEqual(blocked);
});

test('touch-opened readings and chapter picker have no focus decorations', async ({ browser }) => {
  const context = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
  try {
    const page = await context.newPage();
    await openFixture(page, true);
    const undecorated = async (control: Locator) => {
      await expect(control).toBeFocused();
      await expect(control).toHaveCSS('outline-style', 'none');
      await expect(control).toHaveCSS('text-decoration-line', 'none');
    };
    const begin = page.getByRole('button', { name: 'Begin', exact: true });
    await undecorated(begin);
    await begin.tap();
    const goals = page.getByRole('button', { name: 'Read this chapter' });
    await goals.tap();
    const close = page.getByRole('button', { name: 'Close', exact: true });
    await undecorated(close);
    await expect(page.locator('.recovery-action .popup-action-label')).toHaveCSS('text-decoration-line', 'none');
    await page.getByRole('button', { name: 'Encyclopedia', exact: true }).tap();
    const grain = page.getByRole('link', { name: 'Grain', exact: true });
    await expect(grain).toBeFocused();
    await grain.tap();
    await undecorated(page.getByRole('button', { name: 'Index', exact: true }));
    await close.tap();
    await page.getByRole('button', { name: 'Toggle debug panel' }).tap();
    await undecorated(page.locator('.mobile-debug [aria-current]'));
    await page.keyboard.press('Escape');
    await goals.focus();
    await page.keyboard.press('Enter');
    await undecorated(close);
    await close.tap();
    await expect(page.locator('dialog')).toHaveCount(0);
  } finally { await context.close(); }
});

test('touch double-taps and pinches keep the viewport scale while item double-taps still open readings', async ({ browser, browserName }) => {
  test.skip(browserName !== 'chromium', 'Real touch injection uses Chromium CDP; WebKit runs selection and event-guard checks.');
  const context = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
  try {
    const page = await context.newPage();
    await openFixture(page);
    const cdp = await context.newCDPSession(page);
    async function tap(x: number, y: number) {
      await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x, y }] });
      await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] });
    }
    async function tryZoom() {
      await tap(195, 400); await tap(195, 400);
      await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x: 155, y: 400 }, { x: 235, y: 400 }] });
      for (let distance = 50; distance <= 120; distance += 10) {
        await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: 195 - distance, y: 400 }, { x: 195 + distance, y: 400 }] });
      }
      await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] });
      await expect.poll(() => page.evaluate(() => visualViewport!.scale)).toBe(1);
    }
    await tryZoom();
    await page.getByRole('button', { name: 'Begin', exact: true }).tap();
    await tryZoom();
    const grain = (await page.locator('[data-item="name:Grain"]').boundingBox())!;
    await tap(grain.x + 10, grain.y + 10); await tap(grain.x + 10, grain.y + 10);
    await expect(page.locator('.encyclopedia-detail .reading-text')).toHaveText('A grain explanation.');
    await tryZoom();
  } finally {
    await context.close();
  }
});
