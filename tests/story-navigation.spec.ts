import {expect, test, type CDPSession, type Page} from '@playwright/test';

const fixture = `# Workshop
## First chapter
Make a kit.
**Items**
- Frame
- Tool
- Kit
**Goals**
- Build -- Kit
**Combinations**
- Frame [preserve] + Tool [preserve] -> Kit
`;

const twoChapters = fixture + `
## Outside
Try the kit.
**Items**
- Wood
- Shelf
**Goals**
- Fit a shelf -- Shelf
**Combinations**
- Kit + Wood -> Shelf
`;

const cookbookCatalogue = '/?slide=stories/cookbook/cookbook.md';
const storyURL = /index.html\?story=stories\/cookbook\/cookbook\.md$/;
const catalogue = (page: Page) => page.locator('.story-carousel');
const board = (page: Page) => page.locator('.game-surface');
const begin = (page: Page) => page.getByRole('button', {name:'Begin', exact:true});
const card = (page: Page) => page.locator('a[data-story="stories/cookbook/cookbook.md"]');
const spinner = (page: Page) => page.locator('.story-entry-loading');
const offset = (locator: ReturnType<Page['locator']>) => locator.evaluate(node => Math.round(node.getBoundingClientRect().y));

async function serveStory(page: Page, body = fixture) {
  await page.route('**/stories/cookbook/cookbook.md', route => route.fulfill({contentType:'text/markdown',body}));
}
async function touch(client: CDPSession, type: 'touchStart'|'touchMove'|'touchEnd', x = 0, y = 0, timestamp?: number) {
  await client.send('Input.dispatchTouchEvent', {type, touchPoints:type === 'touchEnd' ? [] : [{x,y}], timestamp});
}
async function verticalFlick(client: CDPSession, y: number, delta: number, x = 20) {
  const start = Date.now() / 1000;
  await touch(client, 'touchStart', x, y, start);
  await touch(client, 'touchMove', x, y + delta / 2, start + .016);
  await touch(client, 'touchMove', x, y + delta, start + .032);
  await touch(client, 'touchEnd', 0, 0, start + .036);
}

async function expectArrowCues(page: Page, browse: boolean, start: boolean) {
  await expect(page.locator('.collection-opening')).toHaveCount(0);
  const duration = browse && start ? '2.4s' : '1.2s';
  const slide = page.locator('.is-settled');
  await expect(slide.locator('.carousel-action svg')).toHaveCSS('animation-duration', start ? duration : '0s');
  for (const button of ['prev', 'next']) {
    await expect(slide.locator(`.carousel-${button} svg`)).toHaveCSS('animation-duration', browse ? duration : '0s');
  }
}

test('carousel arrows alternate until browsing, then Start alone survives a failed entry', async ({page}) => {
  await serveStory(page);
  await page.route('**/stories/creation/creation.md', route => route.fulfill({status:503, body:'Unavailable'}));
  await page.goto(cookbookCatalogue);
  const action = page.locator('.carousel-slide:visible .carousel-action');
  const arrows = page.locator('.is-settled .carousel-bar svg');
  await expectArrowCues(page, true, true);
  await expect(action).toHaveCSS('animation-name', 'none');
  const pulses = await arrows.evaluateAll(nodes => nodes.map(node => {
    const animation = node.getAnimations()[0];
    animation.pause();
    const sample = (ms: number) => {
      animation.currentTime = ms;
      return [Number(getComputedStyle(node).scale), parseFloat(getComputedStyle(node.querySelector('path')!).strokeWidth)];
    };
    return {start:!!node.closest('.carousel-action'), first:sample(600), second:sample(1800)};
  }));
  const peak = [1.55, 2.8], rest = [1, 1.5];
  for (const pulse of pulses) {
    expect(pulse.first).toEqual(pulse.start ? rest : peak);
    expect(pulse.second).toEqual(pulse.start ? peak : rest);
  }
  await page.getByRole('button', {name:'Cookbook', exact:true}).click();
  await expectArrowCues(page, true, true);
  await page.getByRole('button', {name:'Creation', exact:true}).click();
  await expect(action).toHaveText('Start');
  await expectArrowCues(page, false, true);
  await page.emulateMedia({reducedMotion:'reduce'});
  await expectArrowCues(page, false, false);
  await page.emulateMedia({reducedMotion:'no-preference'});
  await page.locator('.carousel-slide:visible a[data-story]').click();
  await expect(page.getByRole('button', {name:'Try again'})).toBeVisible();
  await page.goBack();
  await expectArrowCues(page, false, true);
  await page.goto('/index.html?story=stories/cookbook/cookbook.md');
  await page.getByRole('button', {name:'Start', exact:true}).focus();
  await page.keyboard.press('Enter');
  await expect(begin(page)).toBeVisible();
  await page.goto('/');
  await expect(action).toHaveText('Start');
  await expectArrowCues(page, false, false);
});

test('Breakfast carries one visible checklist from the introduction to the board before teaching pickup', async ({page}) => {
  await page.goto(cookbookCatalogue);
  await card(page).click();
  const goals = ['Cook flatbread.', 'Press apple juice.', 'Cook porridge.'];
  const visible = page.locator('.objective-line:visible .goal-text');
  const panel = page.locator('.objective-overlay');
  await expect(page.locator('dialog .goal-text')).toHaveText(goals);
  await expect(page.locator('.opening-band + .reading-action')).toBeVisible();
  const pieces = page.locator('.chapter-panel .thing:visible');
  await expect(pieces).toHaveCount(0);
  await expect(visible).toHaveText(goals);
  await expect(panel).toBeHidden();
  const ink = await visible.first().evaluate(el => getComputedStyle(el).color);
  const start = await offset(visible.first());
  await begin(page).evaluate(button => {
    (button as HTMLElement).click();
    const flight = document.querySelector('#app > .intro-goals')!.getAnimations()[0];
    flight.pause();
    flight.currentTime = 200;
  });
  await expect(page.getByRole('dialog')).toHaveCount(0);
  await expect(visible).toHaveText(goals);
  await expect(visible.first()).toHaveCSS('color', ink);
  await expect(panel).toBeHidden();
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
  await expect(pieces).toHaveCount(4);
  const halfway = await offset(visible.first());
  expect(halfway).toBeGreaterThan(start);
  await page.locator('#app > .intro-goals').evaluate(el => el.getAnimations()[0].play());
  await expect(panel).toBeVisible();
  await expect(visible).toHaveText(goals);
  await expect(visible.first()).toHaveCSS('color', ink);
  expect(await offset(visible.first())).toBeGreaterThan(halfway);
  await expect(page.locator('.tutorial-overlay')).toBeVisible();
  const boardTop = await offset(visible.first());
  await panel.evaluate(button => {
    (button as HTMLElement).click();
    const flight = document.querySelector('#app > .intro-goals')!.getAnimations()[0];
    flight.pause();
    flight.currentTime = 200;
  });
  await expect(visible).toHaveText(goals);
  const rising = await offset(visible.first());
  expect(rising).toBeLessThan(boardTop);
  await page.locator('#app > .intro-goals').evaluate(el => el.getAnimations()[0].play());
  await expect(page.locator('dialog .intro-goals')).toBeVisible();
  expect(await offset(visible.first())).toBeLessThan(rising);
  await expect(page.locator('.opening-band')).toHaveCount(0);
  await expect(pieces).toHaveCount(4);
  await expect(page.locator('dialog .intro-task .goal-text')).toHaveText(goals);
  await expect(visible).toHaveText(goals);
  await expect(visible.first()).toHaveCSS('color', ink);
  await expect(panel).toBeHidden();
  await page.getByRole('button', {name:'Close', exact:true}).click();
  await expect(panel).toBeVisible();
});

test('Continue shows checked goals and current stages, then omits a finished checklist', async ({page}) => {
  await page.emulateMedia({reducedMotion:'reduce'});
  await page.setViewportSize({width:320,height:568});
  await serveStory(page, fixture.replace('Build -- Kit', 'Build -- Kit\n- Prepare -- Kit\n- next: Polish -- Polished kit')
    .replace('-> Kit', '-> Kit\n- Kit + Tool -> Polished kit') + '\n## Next chapter\nUse it.\n**Goals**\n- Finish -- Result\n**Combinations**\n- Polished kit + Frame -> Result\n');
  const enter = async () => {
    await page.goto(cookbookCatalogue);
    await card(page).click();
    await expect(begin(page)).toBeVisible();
  };
  const task = page.locator('dialog .intro-task');
  const tool = page.locator('[data-item="name:Tool"]');
  await enter();
  await expect(task.locator('.goal-text')).toHaveText(['Build','Prepare']);
  await begin(page).click();
  await page.locator('[data-item="name:Frame"]').dragTo(tool);
  await enter();
  await expect(task.locator('.goal-text')).toHaveText(['Build','Polish']);
  await expect(task.locator('.done .goal-checkbox')).toHaveText('✓');
  await expect(page.locator('.objective-overlay')).toBeHidden();
  await expect(tool).toBeHidden();
  await begin(page).click();
  await expect(tool).toBeVisible();
  await expect(page.locator('#app > .intro-goals')).toHaveCount(0);
  await expect(page.locator('.objective-overlay .done .goal-text')).toHaveText('Build');
  await page.locator('[data-item="name:Kit"]').dragTo(tool);
  await enter();
  await expect(task).toHaveCount(0);
  await begin(page).click();
  await page.getByRole('button',{name:'Continue story'}).click();
  await expect(task.locator('.goal-text')).toHaveText('Finish');
  await expect(page.locator('.scene-page[data-active] .objective-overlay')).toBeHidden();
});

test('playing Cookbook leaves browsing hints on the next launch until a cover change', async ({page}) => {
  await serveStory(page);
  await page.goto(cookbookCatalogue);
  await card(page).click();
  await begin(page).click();
  await page.locator('[data-item="name:Frame"]').dragTo(page.locator('[data-item="name:Tool"]'));
  await expect(page.locator('[data-item="name:Kit"]')).toBeVisible();

  await page.goto('/');
  await expect(card(page)).toContainText('Continue');
  await expectArrowCues(page, true, false);
  await page.getByRole('button', {name:'Next story'}).click();
  await expect(page.locator('.is-settled h2')).toHaveText('Creation');
  await expectArrowCues(page, false, false);
  await page.reload();
  await expectArrowCues(page, false, false);
});

test('returning after a real entry retires Start for the session when storage is full', async ({page}) => {
  await page.addInitScript(() => {
    Storage.prototype.setItem = () => { throw new DOMException('Storage is full', 'QuotaExceededError'); };
  });
  await page.setViewportSize({width:1100, height:800});
  await serveStory(page);
  await page.goto(cookbookCatalogue);
  const action = card(page).locator('.carousel-action');
  await expect(action.locator('svg')).toHaveCSS('animation-name', 'tutorial-alternating-pulse');
  await page.getByRole('button', {name:'Toggle carousel debug panel'}).click();
  await expect(page.getByRole('status')).toHaveText('2/8 tutorials shown');
  await card(page).click();
  await expect(begin(page)).toBeVisible();
  await page.goBack();
  await expect(action).toBeVisible();
  await expect(action.locator('svg')).toHaveCSS('animation-name', 'none');
});

test('a pre-release save leaves the catalogue at Start', async ({page}) => {
  await page.addInitScript(() => {
    const url = new URL('stories/cookbook/cookbook.md', location.href).href;
    localStorage.setItem('combination-progress-v2:' + encodeURIComponent(url), JSON.stringify({hash:'old',state:{version:1,chapter:0, actions:[]}}));
  });
  await page.goto(cookbookCatalogue);
  await expect(card(page).locator('.carousel-action')).toHaveText('Start');
  await expect(card(page).locator('.carousel-action svg')).toHaveCSS('animation-name', 'tutorial-alternating-pulse');
});

test('a Start swipe previews the introduction and a Continue swipe opens the board directly', async ({browser}) => {
  const context = await browser.newContext({viewport:{width:390,height:844}, isMobile:true, hasTouch:true});
  try {
    const page = await context.newPage();
    await serveStory(page);
    await page.goto(cookbookCatalogue);
    const client = await context.newCDPSession(page);
    await touch(client,'touchStart',300,220);
    await touch(client,'touchMove',140,220);
    await expect(page.locator('.carousel-slide:visible')).toHaveCount(2);
    await client.send('Input.dispatchTouchEvent', {type:'touchCancel',touchPoints:[]});
    await expectArrowCues(page, true, true);
    await touch(client,'touchStart',20,690);
    await touch(client,'touchMove',20,390);
    await expect.poll(() => offset(catalogue(page))).toBe(-300);
    const reading = page.locator('dialog[open]');
    await expect.poll(() => offset(reading)).toBe(544);
    await expect(page.locator('[data-item="name:Frame"]')).toHaveCount(1);
    await expect.poll(() => offset(board(page))).toBe(544);
    await touch(client,'touchMove',20,225);
    await expect.poll(() => offset(reading)).toBe(379);
    await touch(client,'touchMove',20,140);
    await expect.poll(() => offset(board(page))).toBe(294);
    expect(await offset(reading)).toBe(294);
    await touch(client,'touchMove',20,640);
    await expect.poll(() => offset(reading)).toBe(794);
    await touch(client,'touchMove',20,676);
    await touch(client,'touchEnd');
    await expect(board(page)).toHaveCount(0);
    expect(await page.evaluate(() => Object.keys(localStorage).some(key => key.startsWith('combination-progress-v2:')))).toBe(false);
    await expect(page).toHaveURL(cookbookCatalogue);
    await expect(card(page).locator('.carousel-action svg')).toHaveCSS('animation-name', 'tutorial-alternating-pulse');

    await verticalFlick(client, 690, -40);
    await expect(page).toHaveURL(storyURL);
    await expect(begin(page)).toBeFocused();
    await begin(page).tap();
    await expect.poll(() => offset(board(page))).toBe(0);
    await page.locator('[data-item="name:Frame"]').dragTo(page.locator('[data-item="name:Tool"]'));
    await expect(page.locator('[data-item="name:Kit"]')).toBeVisible();
    await verticalFlick(client, 110, 40);
    await expect(page).toHaveURL(/\/index.html$/);
    await expect(board(page)).toHaveCount(0);
    await expect(card(page)).toBeFocused();
    await expect(card(page)).toContainText('Continue');
    await expect(card(page).locator('.carousel-action svg')).toHaveCSS('animation-name', 'none');
    await touch(client,'touchStart',20,690);
    await touch(client,'touchMove',20,225);
    await expect(page.locator('dialog')).toHaveCount(0);
    await touch(client,'touchEnd');
    await expect(page).toHaveURL(storyURL);
    await expect.poll(() => offset(board(page))).toBe(0);
    await expect(page.locator('[data-item="name:Kit"]')).toBeVisible();
    await expect(page.locator('dialog')).toHaveCount(0);
  } finally { await context.close(); }
});

test('pulling down on the introduction or backdrop moves the whole story and preserves reading position', async ({browser}) => {
  const context = await browser.newContext({viewport:{width:390,height:844}, isMobile:true, hasTouch:true});
  try {
    const page = await context.newPage();
    const prose = Array.from({length:20}, (_, i) => `Workshop instruction ${i + 1}. Read the plans carefully.`).join('\n\n');
    await serveStory(page, fixture.replace('Make a kit.', prose));
    await page.goto(cookbookCatalogue);
    await card(page).tap();
    const reading = page.getByRole('dialog');
    await expect(begin(page)).toBeFocused();
    await expect(page.locator('.catalogue-player')).toHaveClass(/entry-settled/);
    const client = await context.newCDPSession(page);

    const readingTop = await offset(reading);
    await touch(client, 'touchStart', 190, 220);
    await touch(client, 'touchMove', 190, 340);
    await expect.poll(() => offset(reading)).toBe(readingTop + 120);
    await expect.poll(() => offset(board(page))).toBe(120);
    await client.send('Input.dispatchTouchEvent', {type:'touchCancel',touchPoints:[]});
    await expect.poll(() => offset(reading)).toBe(readingTop);
    await expect(page).toHaveURL(storyURL);

    await verticalFlick(client, 220, 110, 7);
    await expect(card(page)).toBeFocused();
    await verticalFlick(client, 690, -110);
    await expect(begin(page)).toBeFocused();
    await begin(page).tap();
    await expect(page.locator('.catalogue-player')).toHaveClass(/entry-settled/);
    await page.getByRole('button', {name:'Read this chapter'}).tap();
    const close = reading.getByRole('button', {name:'Close',exact:true});
    await expect(close).toBeFocused();
    const proseScroll = reading.locator('.reading-text');
    await verticalFlick(client, 520, -170, 160);
    await expect.poll(() => proseScroll.evaluate(node => node.scrollTop)).toBeGreaterThan(0);
    const scrollTop = await proseScroll.evaluate(node => node.scrollTop);
    await touch(client, 'touchStart', 7, 110);
    await touch(client, 'touchMove', 127, 110);
    await touch(client, 'touchEnd');
    await expect(close).toBeFocused();
    await expect.poll(() => offset(board(page))).toBe(0);

    await verticalFlick(client, 220, 110, 7);
    await expect(card(page)).toBeFocused();
    await verticalFlick(client, 690, -110);
    await expect(close).toBeFocused();
    await expect.poll(() => proseScroll.evaluate(node => node.scrollTop)).toBeGreaterThanOrEqual(scrollTop);
    await expect(page.locator('.catalogue-player')).toHaveClass(/entry-settled/);
    await page.touchscreen.tap(7, 220);
    await expect(reading).toHaveCount(0);
    await verticalFlick(client, 110, 110, 7);
    await expect(card(page)).toBeFocused();
    await verticalFlick(client, 690, -110);
    await expect(page).toHaveURL(storyURL);
    await expect.poll(() => offset(board(page))).toBe(0);
    // The card still says Start because no combination has been made.
    await expect(reading).toHaveCount(0);
  } finally { await context.close(); }
});

test('Returning to Stories preserves an earlier reading on swipe entry and restart protects later work in redo', async ({page}) => {
  await page.addInitScript(() => Object.defineProperty(navigator,'platform',{value:'Win32'}));
  await page.emulateMedia({reducedMotion:'reduce'});
  const source = twoChapters.replace('Make a kit.', 'Make a kit.\n--\n' + 'Check the finished kit.\n\n'.repeat(30));
  await serveStory(page, source);
  const button = (name: string) => page.getByRole('button', {name, exact:true});
  const first = page.locator('.scene-page[data-chapter="0"]');
  const prose = page.locator('.chapter-popup .reading-text');
  await page.goto(cookbookCatalogue);
  await card(page).click();
  await begin(page).click();
  await button('Frame').dragTo(button('Tool'));
  await button('Continue story').click();
  await begin(page).click();
  await page.keyboard.press('ArrowLeft');
  await first.getByRole('button').click();
  await prose.evaluate(el => { el.scrollTop = 120; });
  await page.getByRole('link', {name:'Stories'}).click();
  await expect(card(page)).toBeVisible();
  await page.mouse.move(20,650);
  await page.mouse.down();
  await page.mouse.move(20,450,{steps:4});
  await page.mouse.up();
  await expect(prose).toContainText('Check the finished kit.');
  expect(await prose.evaluate(el => el.scrollTop)).toBe(120);
  await button('Restart').click();
  await button('Restart story...').click();
  await page.keyboard.press('Escape');
  await expect(prose).toContainText('Check the finished kit.');
  expect(await prose.evaluate(el => el.scrollTop)).toBe(120);
  await button('Close').click();
  await expect(first).toBeInViewport();
  await page.keyboard.press('Control+z');
  await button('Read this chapter').click();
  await button('Restart').click();
  await button('Restart chapter').click();
  await expect(page.getByRole('heading', {name:'Restart from this chapter?'})).toBeVisible();
  await button('Cancel').click();
  await expect(prose).toContainText('Make a kit.');
  await button('Close').click();
  await page.keyboard.press('Control+y');
  await expect(first).toBeInViewport();
  await expect(page.locator('[data-item="name:Wood"]')).toHaveCount(1);
});

test('swiping away from a restart question never resets progress or reopens the question', async ({page}) => {
  await page.emulateMedia({reducedMotion:'reduce'});
  await serveStory(page, twoChapters);
  const button = (name: string) => page.getByRole('button', {name, exact:true});
  const drag = async (x: number, y: number, dx: number, dy: number) => {
    await page.mouse.move(x,y);
    await page.mouse.down();
    await page.mouse.move(x+dx,y+dy,{steps:4});
    await page.mouse.up();
  };
  const ask = async () => {
    await button('Restart').click();
    await button('Restart story...').click();
    return (await page.locator('.restart-confirm .reading-band').boundingBox())!;
  };
  await page.goto(cookbookCatalogue);
  await card(page).click();
  await begin(page).click();
  await button('Frame').dragTo(button('Tool'));
  await button('Continue story').click();
  await begin(page).click();
  await button('Read this chapter').click();
  const first = await ask();
  await drag(60,first.y+12,0,130);
  await expect(card(page)).toBeFocused();
  await drag(60,650,0,-150);
  await expect(page.locator('.chapter-popup')).toContainText('Try the kit.');
  const second = await ask();
  await drag(60,second.y+12,130,0);
  await expect(page.locator('dialog')).toHaveCount(0);
  await expect(page.locator('.scene-page[data-chapter="0"]')).toBeInViewport();
  await page.keyboard.press('ArrowRight');
  await expect(button('Wood')).toBeInViewport();
});

test('long readings scroll and only a fresh downward swipe at the top returns to the carousel', async ({browser}) => {
  const context = await browser.newContext({viewport:{width:390,height:844}, isMobile:true, hasTouch:true, reducedMotion:'reduce'});
  try {
    const page = await context.newPage();
    await serveStory(page, fixture.replace('Make a kit.', 'Read the workshop instructions.\n\n'.repeat(60)));
    await page.goto(cookbookCatalogue);
    await card(page).tap();
    const client = await context.newCDPSession(page);
    const reading = page.getByRole('dialog');
    await expect(begin(page)).toBeVisible();
    await verticalFlick(client, 360, 140, 190);
    await expect(card(page)).toBeFocused();
    await card(page).tap();
    await begin(page).tap();
    await page.getByRole('button', {name:'Read this chapter'}).tap();
    const prose = reading.locator('.reading-text');
    // Reach the end of the prose during the first drag. Only the next drag
    // starts at the bottom. Neither gesture should dismiss the reading.
    await prose.evaluate(el => { el.scrollTop = el.scrollHeight - el.clientHeight - 50; });
    await touch(client, 'touchStart', 190, 550);
    await touch(client, 'touchMove', 190, 470);
    await touch(client, 'touchMove', 190, 390);
    await expect.poll(() => prose.evaluate(el => el.scrollHeight - el.clientHeight - el.scrollTop)).toBeLessThanOrEqual(1);
    await prose.evaluate(el => el.addEventListener('scrollend', () => el.setAttribute('data-scroll-ended', ''), {once:true}));
    await touch(client, 'touchEnd');
    await expect(prose).toHaveAttribute('data-scroll-ended', '');
    await expect(reading).toBeVisible();
    await verticalFlick(client, 550, -160, 190);
    await expect(reading).toBeVisible();
    await expect(page).toHaveURL(storyURL);
    // Reopen at the top, away from the previous gesture's native momentum.
    await reading.getByRole('button', {name:'Close', exact:true}).tap();
    await page.getByRole('button', {name:'Read this chapter'}).tap();
    await verticalFlick(client, 350, 150, 190);
    await expect(card(page)).toBeFocused();
  } finally { await context.close(); }
});

test('tap slides in both directions and Back and Forward restore the corresponding view', async ({page}) => {
  // Slow rAF so both halves can be observed without depending on machine load.
  await page.addInitScript(() => {
    const frame = window.requestAnimationFrame;
    window.requestAnimationFrame = callback => frame(time => callback(time - 120));
  });
  await serveStory(page);
  await page.goto(cookbookCatalogue);
  await card(page).focus();
  await page.keyboard.press('Enter');
  await expect(page).toHaveURL(storyURL);
  await expect(begin(page)).toBeFocused();
  const reading = page.getByRole('dialog');
  const moving = await reading.evaluate(el => ({
    popup:el.getBoundingClientRect().top, board:document.querySelector('.game-surface')!.getBoundingClientRect().top,
  }));
  expect(moving.board).toBeGreaterThan(0);
  expect(moving.popup).toBeCloseTo(moving.board, 1);
  await expect.poll(() => offset(board(page))).toBe(0);
  expect(await offset(reading)).toBe(0);
  await begin(page).click();
  await page.getByRole('button',{name:'Read this chapter'}).click();
  await page.getByRole('link',{name:'Stories',exact:true}).click();
  await expect.poll(() => offset(board(page))).toBeGreaterThan(0);
  await expect(page).toHaveURL(/\/index.html$/);
  await expect(card(page)).toBeFocused();
  await page.goBack();
  await expect(page.locator('[data-item="name:Frame"]')).toBeVisible();
  await expect(page.locator('dialog')).toHaveCount(0);
  expect(await offset(board(page))).toBe(0);
  await page.goForward();
  await expect(board(page)).toHaveCount(0);
  await expect(card(page)).toBeVisible();
});

test('entering with slow artwork reaches the black loading view before revealing the board and popup', async ({page}) => {
  let release!: () => void;
  const pending = new Promise<void>(resolve => {release = resolve;});
  await serveStory(page, fixture.replace('Make a kit.', 'background: ![Room](room-fixture.svg)\nMake a kit.'));
  await page.route('**/stories/cookbook/room-fixture.svg', async route => {
    await pending;
    await route.fulfill({contentType:'image/svg+xml',body:'<svg xmlns="http://www.w3.org/2000/svg" width="390" height="844"/>'});
  });
  try {
    await page.goto(cookbookCatalogue);
    await card(page).click();
    await expect(page).toHaveURL(storyURL);
    await expect.poll(() => offset(board(page))).toBe(0);
    await expect(spinner(page)).toBeVisible();
    await expect(board(page)).toHaveCSS('background-color','rgb(0, 0, 0)');
    await expect(page.locator('.story-loading, dialog')).toHaveCount(0);
  } finally {release();}
  await expect(begin(page)).toBeFocused();
  await expect(spinner(page)).toHaveCount(0);
  await expect(page.locator('.chapter-panel [data-item="name:Frame"]')).toHaveCount(1);
});

for (const resource of ['bundle', 'manuscript'] as const) {
  test(`swipe down can leave a story while its ${resource} is loading`, async ({browser}) => {
    const context = await browser.newContext({viewport:{width:390,height:844}, isMobile:true, hasTouch:true});
    let release!: () => void;
    const pending = new Promise<void>(resolve => {release = resolve;});
    try {
      const page = await context.newPage();
      if (resource === 'bundle') {
        await serveStory(page);
        await page.route('**/src/web/main.ts*', async route => {await pending; await route.continue();});
      } else {
        await page.route('**/stories/cookbook/cookbook.md', async route => {
          await pending;
          await route.fulfill({contentType:'text/markdown',body:fixture}).catch(() => {});
        });
      }
      await page.goto(cookbookCatalogue);
      const client = await context.newCDPSession(page);
      await touch(client,'touchStart',20,690);
      await touch(client,'touchMove',20,440);
      await expect.poll(() => offset(catalogue(page))).toBe(-250);
      await touch(client,'touchEnd');
      await expect(page).toHaveURL(storyURL);
      await expect(spinner(page)).toBeVisible();
      await expect.poll(() => offset(board(page))).toBe(0);
      await touch(client,'touchStart',20,200);
      await touch(client,'touchMove',20,264);
      await expect.poll(() => offset(board(page))).toBe(64);
      await page.waitForTimeout(80);
      await touch(client,'touchEnd');
      await expect.poll(() => offset(board(page))).toBe(0);
      await expect(page).toHaveURL(storyURL);

      await verticalFlick(client, 200, 40);
      await expect(page).toHaveURL(/\/index.html$/);
      await expect(board(page)).toHaveCount(0);
      expect(await page.evaluate(() => Object.keys(localStorage).some(key => key.startsWith('combination-progress-v2:')))).toBe(false);
    } finally {release(); await context.close();}
  });
}

test('reduced motion enters and returns immediately, and a direct story still starts on its cover', async ({page}) => {
  await page.emulateMedia({reducedMotion:'reduce'});
  await serveStory(page);
  await page.goto('/index.html?story=stories/cookbook/cookbook.md');
  await expect(page.getByRole('button',{name:'Start',exact:true})).toBeVisible();
  await page.goto(cookbookCatalogue);
  await card(page).click();
  await expect(begin(page)).toBeVisible();
  expect(await offset(board(page))).toBe(0);
  await begin(page).click();
  await page.getByRole('button',{name:'Read this chapter'}).click();
  await page.getByRole('link',{name:'Stories',exact:true}).click();
  await expect(page).toHaveURL(/\/index.html$/);
  await expect(board(page)).toHaveCount(0);
});

test('Choosing Stories after a reload restores the same card without showing the default card first', async ({page}) => {
  await page.route('**/stories/mars/mars.md', route => route.fulfill({contentType:'text/markdown', body:fixture}));
  await page.goto('/');
  await page.getByRole('button',{name:'Mission to Mars',exact:true}).click();
  const mars = page.locator('a[data-story="stories/mars/mars.md"]');
  await mars.click();
  await begin(page).click();
  await page.reload();
  await page.getByRole('button',{name:'Read this chapter'}).click();

  let release!: () => void;
  const pending = new Promise<void>(resolve => {release = resolve;});
  await page.route('**/src/web/catalogue.ts', async route => {await pending; await route.continue();});
  try {
    await page.getByRole('link',{name:'Stories',exact:true}).click();
    await page.waitForURL(/\/index.html$/, {waitUntil:'commit'});
    await expect(page.locator('html')).toHaveClass(/carousel-home-bootstrap/);
    await expect(card(page)).toBeHidden();
  } finally {release();}
  await expect(mars).toBeVisible();
  await expect(page.locator('html')).not.toHaveClass(/carousel-home-bootstrap/);
});

test('vertical mouse drags snap back at 64 CSS pixels and complete at 65', async ({page}) => {
  await serveStory(page);
  await page.goto(cookbookCatalogue);
  await page.mouse.move(20,650);
  await page.mouse.down();
  await page.mouse.move(20,586,{steps:4});
  await expect.poll(() => offset(catalogue(page))).toBe(-64);
  await page.waitForTimeout(80);
  await page.mouse.up();
  await expect.poll(() => offset(catalogue(page))).toBe(0);
  await expect(board(page)).toHaveCount(0);
  await expect(page).toHaveURL(cookbookCatalogue);

  await page.mouse.move(20,650);
  await page.mouse.down();
  await page.mouse.move(20,585,{steps:4});
  await expect.poll(() => offset(catalogue(page))).toBe(-65);
  await page.waitForTimeout(80);
  await page.mouse.up();
  await expect(page).toHaveURL(storyURL);
  await begin(page).click();
  await expect.poll(() => offset(board(page))).toBe(0);
  await expect(page.locator('[data-item="name:Frame"]')).toBeVisible();
  await expect(page.locator('dialog')).toHaveCount(0);

  await page.mouse.move(20,120);
  await page.mouse.down();
  await page.mouse.move(20,184,{steps:4});
  await expect.poll(() => offset(board(page))).toBe(64);
  await page.waitForTimeout(80);
  await page.mouse.up();
  await expect.poll(() => offset(board(page))).toBe(0);
  await expect(page).toHaveURL(storyURL);

  await page.mouse.move(20,120);
  await page.mouse.down();
  await page.mouse.move(20,185,{steps:4});
  await expect.poll(() => offset(board(page))).toBe(65);
  await page.waitForTimeout(80);
  await page.mouse.up();
  await expect(page).toHaveURL(/\/index.html$/);
  await expect(board(page)).toHaveCount(0);
  await expect(card(page)).toBeFocused();
});

test('wheel input scrolls a cover description and leaves the current page in place', async ({page}) => {
  await page.emulateMedia({reducedMotion:'reduce'});
  await serveStory(page);
  await page.goto(cookbookCatalogue);
  const description = page.locator('.carousel-slide:not([hidden]) .carousel-description');
  await description.evaluate(node => { node.textContent = 'The description continues. '.repeat(300); });
  await description.hover();
  await page.mouse.wheel(0,140);
  await expect.poll(() => description.evaluate(node => node.scrollTop)).toBeGreaterThan(0);
  await expect(page).toHaveURL(cookbookCatalogue);

  await page.mouse.move(20,160);
  await page.mouse.wheel(0,120);
  await page.evaluate(() => new Promise(resolve => requestAnimationFrame(resolve)));
  await expect(page).toHaveURL(cookbookCatalogue);
  await expect(board(page)).toHaveCount(0);
  await card(page).click();
  await begin(page).click();
  await page.mouse.move(20,160);
  await page.mouse.wheel(0,-120);
  await page.evaluate(() => new Promise(resolve => requestAnimationFrame(resolve)));
  await expect(page).toHaveURL(storyURL);
  await expect(page.locator('[data-item="name:Frame"]')).toBeVisible();
});

test('advancing after a Continue swipe still opens the next chapter introduction on reload', async ({page}) => {
  await page.emulateMedia({reducedMotion:'reduce'});
  await serveStory(page, fixture + '\n## Next chapter\nA new introduction.\n');
  await page.goto(cookbookCatalogue);
  await card(page).click();
  await begin(page).click();
  await page.locator('[data-item="name:Frame"]').dragTo(page.locator('[data-item="name:Tool"]'));
  await page.mouse.move(20,150);
  await page.mouse.down();
  await page.mouse.move(20,410,{steps:4});
  await page.mouse.up();
  await expect(page).toHaveURL(/\/index.html$/);
  await expect(card(page)).toContainText('Continue');
  await page.mouse.move(20,420);
  await page.mouse.down();
  await page.mouse.move(20,150,{steps:4});
  await page.mouse.up();
  await expect(page.locator('[data-item="name:Kit"]')).toBeVisible();
  await expect(page.locator('dialog')).toHaveCount(0);
  await page.getByRole('button',{name:'Continue story'}).click();
  await expect(page.getByRole('dialog')).toContainText('A new introduction.');
  await page.reload();
  await expect(page.getByRole('dialog')).toContainText('A new introduction.');
});
