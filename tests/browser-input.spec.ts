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

test.describe('reading popup swipes', () => {
  test.use({hasTouch:true});
  for (const input of ['mouse', 'touch'] as const) {
    test(`${input} dismisses introductions, goals and wonders with horizontal and vertical swipes`, async ({page, browserName}) => {
      test.skip(input === 'touch' && browserName !== 'chromium', 'Touch injection uses Chromium CDP.');
      await openFixture(page, input === 'touch');
      if (input === 'mouse') await page.emulateMedia({reducedMotion:'no-preference'});
      const popup = page.getByRole('dialog', {name:'Story reading'});
      const client = input === 'touch' ? await page.context().newCDPSession(page) : undefined;
      async function drag(dx: number, dy = 0) {
        // Finger gestures can start on text. Mouse drags on the paper leave
        // the same text available for selection.
        const box = (await popup.locator('.reading-text p').first().boundingBox())!;
        const x = client ? box.x + box.width / 2 : dx <= 0 ? box.x + box.width - 3 : box.x + 3;
        const y = box.y + box.height / 2;
        if (client) {
          await client.send('Input.dispatchTouchEvent', {type:'touchStart', touchPoints:[{x,y}]});
          await client.send('Input.dispatchTouchEvent', {type:'touchMove', touchPoints:[{x:x+dx,y:y+dy}]});
          await client.send('Input.dispatchTouchEvent', {type:'touchEnd', touchPoints:[]});
        } else {
          await page.mouse.move(x,y);
          await page.mouse.down();
          await page.mouse.move(x+dx,y+dy,{steps:4});
          const offset = await popup.evaluate(el => {
            const matrix = new DOMMatrixReadOnly(getComputedStyle(el).transform);
            return [matrix.m41, matrix.m42];
          });
          expect(offset[0]).toBeCloseTo(dx, 0);
          expect(offset[1]).toBeCloseTo(dy, 0);
          await page.mouse.up();
        }
      }
      await expect(popup).toContainText('workshop introduction');
      await drag(24);
      await expect(popup).toBeVisible();
      await expect.poll(() => popup.evaluate(el => el.getAnimations().length)).toBe(0);
      await drag(-120);
      await expect(popup).toHaveCount(0);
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
      const prose = popup.locator('.reading-text');
      if (client) await prose.tap(); else await prose.click();
      await expect(popup).toBeVisible();
      const paper = {position:{x:26, y:10}};
      if (client) await popup.tap(paper); else await popup.click(paper);
      await expect(popup).toBeVisible();
      await drag(0, 120);
      await expect(popup).toHaveCount(0);
      await goals.click();
      await drag(120);
      await expect(popup).toHaveCount(0);
      await page.locator('[data-item="name:Grain"]').dragTo(page.locator('[data-item="name:Stone"]'));
      await expect(popup).toContainText('flour explanation');
      await drag(0, -120);
      await expect(popup).toHaveCount(0);
      await page.reload();
      await expect(page.locator('[data-item="name:Flour"]')).toBeVisible();
      await expect(popup).toHaveCount(0);
    });
  }
});

test.describe('How to play dismissal', () => {
  test.use({hasTouch:true});
  for (const view of ['carousel', 'story'] as const) test(`dismiss instructions on the ${view} and return to the opener`, async ({page}) => {
    await page.emulateMedia({reducedMotion: view === 'story' ? 'reduce' : 'no-preference'});
    await page.goto(view === 'carousel' ? '/' : '/index.html?story=stories/creation/creation.md');
    const opener = view === 'carousel' ? page.getByRole('button', {name:'Instructions', exact:true})
      : page.getByRole('link', {name:'How to play', exact:true});
    const popup = page.getByRole('dialog', {name:'How to play'});
    const paper = popup.locator('.help-card');
    const client = view === 'story' ? await page.context().newCDPSession(page) : undefined;
    const open = async () => {
      if (client) await opener.tap(); else await opener.click();
      await expect(paper).toBeVisible();
    };
    async function swipe(x: number, y: number, dx: number, dy: number) {
      if (client) {
        await client.send('Input.dispatchTouchEvent', {type:'touchStart', touchPoints:[{x,y}]});
        await client.send('Input.dispatchTouchEvent', {type:'touchMove', touchPoints:[{x:x+dx,y:y+dy}]});
        await client.send('Input.dispatchTouchEvent', {type:'touchEnd', touchPoints:[]});
      } else {
        await page.mouse.move(x,y); await page.mouse.down();
        await page.mouse.move(x+dx,y+dy,{steps:4}); await page.mouse.up();
      }
    }
    for (const dx of [-100,100]) {
      await open();
      const box = (await paper.boundingBox())!;
      const x = box.x + box.width/2, y = box.y + box.height/2;
      await swipe(x,y,0,90);
      await expect(paper).toBeVisible();
      await swipe(x,y,dx,0);
      await expect(popup).toHaveCount(0);
    }
    for (const [dx,dy] of [[100,0],[-100,0],[0,100],[0,-100]]) {
      await open();
      // Horizontal swipes start above the card, vertical ones alongside it.
      await swipe(dx ? 195 : 4, dx ? 6 : 420, dx, dy);
      await expect(popup).toHaveCount(0);
    }
    await open();
    if (client) await page.touchscreen.tap(4,6); else await page.mouse.click(4,6);
    await expect(popup).toHaveCount(0);
    await open();
    await popup.getByRole('button', {name:'Close'}).click();
    await expect(popup).toHaveCount(0);
    await expect(opener).toBeFocused();
  });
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
      expect(await dialog.evaluate(element => element.scrollHeight)).toBeGreaterThan(await dialog.evaluate(element => element.clientHeight));
      await expect.poll(() => dialog.evaluate(element => element.scrollTop)).toBe(0);
      const imageBox = (await illustration.boundingBox())!;
      const dialogBox = (await dialog.boundingBox())!;
      expect(imageBox.y).toBeGreaterThanOrEqual(dialogBox.y);
      await expect(page.getByRole('button', { name: button, exact: true })).toBeFocused();
    }
    await openFixture(page, false, source);
    await expectReadingStart('Begin');
    await page.keyboard.press('Enter');
    await page.locator('[data-item="name:Grain"]').dragTo(page.locator('[data-item="name:Stone"]'));
    await expectReadingStart('Continue');
    await page.locator('dialog').evaluate(element => { element.scrollTop = element.scrollHeight; });
    await page.getByRole('button', { name: 'Continue', exact: true }).click();
    await page.getByRole('button', { name: 'Continue story', exact: true }).click();
    await page.getByRole('button', { name: 'Begin', exact: true }).click();
    const viewport = page.locator('.viewport');
    const before = await viewport.evaluate(element => element.scrollLeft);
    expect(before).toBeGreaterThan(0);
    await page.locator('[data-item="name:Flour"]').last().dragTo(page.locator('[data-item="name:Tool"]').last());
    await expectReadingStart('Continue');
    await page.getByRole('button', { name: 'Continue', exact: true }).click();
    expect(await viewport.evaluate(element => element.scrollLeft)).toBe(before);
  });

  test('live edits preserve wonder scroll and editor focus', async ({ page }) => {
    await page.setViewportSize({ width: 1280, height: 664 });
    const source = manuscript.replace('A **flour** explanation.', `Read this wonder. ${'The moving parts make a useful new toy. '.repeat(35)}`);
    await openFixture(page, false, source);
    await page.getByRole('button', { name: 'Begin', exact: true }).click();
    await page.getByRole('button', { name: 'Toggle debug panel' }).click();
    await page.locator('[data-item="name:Grain"]').dragTo(page.locator('[data-item="name:Stone"]'));
    const dialog = page.locator('dialog.wonder');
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
  await page.getByRole('button', { name: 'Continue', exact: true }).click();
  await page.locator('[data-item="name:Flour"]').dblclick();
  await expect(page.locator('dialog.encyclopedia')).toBeVisible();
  expect(await selectedByDoubleClick(page, page.locator('.encyclopedia-index h1'))).toBe('');
  expect(await selectedByDoubleClick(page, page.locator('.encyclopedia-detail strong'))).toBe('flour');
});

test('Safari gesture guards preserve reading selection and single touches, including the mobile picker', async ({ page }) => {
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
    await expect(page.locator('.recovery-action .popup-action-label')).toHaveCSS('text-decoration-line', 'underline');
    await page.getByRole('button', { name: 'Help', exact: true }).tap();
    await undecorated(page.getByRole('button', { name:'Index', exact:true }));
    await page.getByRole('button', { name:'Index', exact:true }).tap();
    const grain = page.getByRole('link', { name: 'Grain', exact: true });
    await expect(page.getByRole('link', {name:'How to play', exact:true})).toBeFocused();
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
