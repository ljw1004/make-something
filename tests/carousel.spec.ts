import {test, expect} from '@playwright/test';

const cookbookCatalogue = '/?slide=stories/cookbook/cookbook.md';
const story = `# Workshop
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

## Ending
The kit is ready.
`;

for (const mode of ['tab', 'standalone', 'iphone', 'ipad-a16-portrait']) {
  test(`the opening zoom follows the remembered cover and fades controls in over the last 250 ms in ${mode} mode`, async ({page}) => {
    const deviceTiming = mode !== 'tab';
    if (mode === 'standalone') await page.addInitScript(() => Object.defineProperty(navigator, 'standalone', {value:true}));
    else if (deviceTiming) await page.addInitScript(id => localStorage.setItem('make-something-device-preview-v1', id), mode);
    await page.setViewportSize({width:820, height:1180});
    await page.addInitScript(() => localStorage.setItem('make-something-carousel-v1:/', 'stories/mars/mars.md'));
    await page.goto('/', {waitUntil:'domcontentloaded'});
    const opening = page.locator('.collection-opening');
    await page.waitForFunction(() => {
      if (!document.querySelector('.collection-opening.zooming')) return false;
      for (const animation of document.getAnimations()) {
        if (!(animation instanceof CSSAnimation)) animation.pause();
      }
      return true;
    });
    const check = await opening.evaluate((collection, total) => {
      const slides = [...document.querySelectorAll<HTMLElement>('.carousel-slide')];
      const selected = slides.findIndex(slide => !slide.hidden);
      const covers = [...collection.querySelectorAll<HTMLImageElement>('.collection-covers img')];
      const frame = document.querySelector<HTMLElement>('.carousel-frame')!;
      const panel = slides[selected].querySelector<HTMLElement>('.carousel-panel')!;
      const sample = (ms: number) => {
        for (const animation of document.getAnimations()) if (animation.playState === 'paused') animation.currentTime = ms;
        const tile = covers[selected].getBoundingClientRect(), card = frame.getBoundingClientRect();
        const error = Math.max(Math.abs(tile.x - card.x), Math.abs(tile.y - card.y), Math.abs(tile.width - card.width), Math.abs(tile.height - card.height));
        return {error, opacity:Number(getComputedStyle(panel).opacity), width:card.width};
      };
      sample(750);
      const titleOpacity = Number(getComputedStyle(collection).opacity) * Number(getComputedStyle(collection.querySelector('.collection-title')!).opacity);
      const start = sample(0);
      const rowTop = covers[0].getBoundingClientRect().top;
      const fits = covers.every(cover => {
        const box = cover.getBoundingClientRect();
        return box.top === rowTop && box.left >= 0 && box.top >= 0 && box.bottom <= innerHeight && box.right <= innerWidth &&
          Math.abs(box.width / box.height - frame.clientWidth / frame.clientHeight) < .001;
      });
      return {fits, titleOpacity, complete:covers.length === slides.length && covers.every(cover => cover.naturalWidth > 0),
        start, early:sample(100), middle:sample(total / 2), landing:sample(total - 125),
        slowing:sample(total - 100), nearEnd:sample(total - 50), end:sample(total), width:frame.clientWidth};
    }, deviceTiming ? 1000 : 500);
    expect(check.complete && check.fits).toBe(true);
    expect(check.start.error).toBeLessThan(1);
    expect(check.middle.error).toBeLessThan(1);
    if (deviceTiming) {
      expect(check.early.width).toBeGreaterThan(check.start.width);
      expect(check.titleOpacity).toBe(1);
      expect(check.middle.width).toBeLessThan(check.end.width / 4);
      expect(check.slowing.width).toBeGreaterThan(check.end.width * .9);
      expect(check.end.width - check.nearEnd.width).toBeLessThan(check.nearEnd.width - check.slowing.width);
    } else {
      expect(check.early.width).toBeGreaterThan(check.start.width);
      expect(check.early.width - check.start.width).toBeLessThan((check.middle.width - check.start.width) / 4);
    }
    expect(check.end.width).toBeCloseTo(check.width, 0);
    expect(check.middle.opacity).toBe(0);
    expect(check.landing.opacity).toBeCloseTo(.5);
    await page.evaluate(() => document.getAnimations().forEach(animation => animation.play()));
    await expect(opening).toHaveCount(0);
    await expect(page.locator('.is-settled h2')).toHaveText('Mission to Mars');
  });
}

test('the opening image zooms while Pagella is pending and live text waits', async ({page}) => {
  let release!: () => void;
  const pending = new Promise<void>(resolve => { release = resolve; });
  await page.addInitScript(() => Object.defineProperty(navigator, 'standalone', {value:true}));
  await page.route('**/pagella/regular.woff2', async route => { await pending; await route.continue(); });
  const card = page.locator('.carousel-slide.is-settled .carousel-panel');
  try {
    await page.goto('/', {waitUntil:'domcontentloaded'});
    const title = page.locator('.collection-opening.zooming img.collection-title');
    await expect(title).toBeVisible();
    expect(await title.evaluate((img: HTMLImageElement) => img.naturalWidth)).toBeGreaterThan(0);
    await expect(card).toHaveCSS('visibility', 'hidden');
    await expect(page.locator('.collection-opening')).toHaveCount(0);
    await expect(card).toHaveCSS('visibility', 'hidden');
  } finally { release(); }
  await expect(card).toBeVisible();
  expect(await page.evaluate(() => document.fonts.check('16px "MSW Pagella"'))).toBe(true);
});

test('a font arriving after the deadline cannot replace visible text', async ({page}) => {
  let release!: () => void;
  const pending = new Promise<void>(resolve => { release = resolve; });
  await page.route('**/pagella/regular.woff2', async route => { await pending; await route.continue(); });
  try {
    await page.goto('/index.html?story=stories/cookbook/cookbook.md', {waitUntil:'domcontentloaded'});
    const start = page.getByRole('button', {name:'Start', exact:true});
    await expect(start).toBeVisible();
    await expect(page.locator('style#pagella-regular')).toHaveCount(0);
    const before = await start.boundingBox();
    release();
    await page.waitForLoadState('load');
    expect(await start.boundingBox()).toEqual(before);
    expect(await page.evaluate(() => [...document.fonts].some(f => f.family.includes('MSW Pagella')))).toBe(false);
  } finally { release(); }
});

test('the opening panel has its final contrast even when the cover loads after the zoom', async ({page}) => {
  await page.addInitScript(() => Object.defineProperty(navigator, 'standalone', {value:true}));
  let release!: () => void;
  const pending = new Promise<void>(resolve => { release = resolve; });
  await page.route('**/cookbook/assets/cover.webp', async route => { await pending; await route.continue(); });
  const slide = page.locator('.carousel-slide.is-settled');
  try {
    await page.goto(cookbookCatalogue, {waitUntil:'domcontentloaded'});
    await page.waitForSelector('.collection-opening.zooming');
    expect(await slide.getAttribute('data-ink')).toBe('dark');
    await expect(page.locator('.collection-opening')).toHaveCount(0);
    expect(await slide.getAttribute('data-ink')).toBe('dark');
  } finally { release(); }
  await slide.locator('.carousel-art').evaluate((image: HTMLImageElement) => image.decode());
  await expect(slide).toHaveAttribute('data-ink', 'dark');
});

test('the automatic chapter popup previews live edits on reentry from the carousel', async ({page}) => {
  await page.setViewportSize({width:1100, height:800});
  await page.emulateMedia({reducedMotion:'reduce'});
  await page.route('**/stories/cookbook/cookbook.md', route => route.fulfill({contentType:'text/markdown', body:story}));
  await page.goto('/');
  await page.getByRole('button', {name:'Cookbook', exact:true}).click();
  const launch = page.locator('.carousel-slide:visible a[data-story]');
  await launch.click();
  await page.getByRole('button', {name:'Begin', exact:true}).click();
  await page.getByRole('button', {name:'Toggle debug panel'}).click();
  await page.getByRole('button', {name:'Read this chapter'}).click();
  await page.getByRole('link', {name:'Stories', exact:true}).click();
  await expect(page).toHaveURL(/index\.html$/);
  await launch.click();
  const popup = page.getByRole('dialog', {name:'Story reading'});
  await expect(popup).toContainText('Make a kit.');
  const editor = page.getByRole('textbox', {name:'Story Markdown'});
  await editor.focus();
  await page.keyboard.press('ControlOrMeta+A');
  await page.keyboard.insertText(story.replace('Make a kit.', 'Assemble a kit.'));
  await expect(popup).toContainText('Assemble a kit.');
  await expect(editor).toBeFocused();
  await popup.getByRole('button', {name:'Begin', exact:true}).click();
  await expect(popup).toHaveCount(0);
});

test('Start skips the cover, returning to Stories preserves progress, and Restart keeps shared tutorial flags', async ({page}) => {
  await page.emulateMedia({reducedMotion:'reduce'});
  await page.route('**/stories/cookbook/cookbook.md', route => route.fulfill({contentType:'text/markdown', body:story}));
  const withBook = story.replace('- Frame\n', '- Frame\n\n  A frame reading.\n\n');
  await page.route('**/stories/mars/mars.md', route => route.fulfill({contentType:'text/markdown', body:withBook}));
  const active = page.locator('.carousel-slide:visible');
  const launch = active.locator('a[data-story]');
  await page.goto('/');
  await page.getByRole('button', {name:'Mission to Mars', exact:true}).click();
  await expect(launch).toContainText('Start');
  await launch.click();
  await expect(page.getByRole('button', {name:'Begin'})).toBeVisible();
  await page.getByRole('button', {name:'Begin'}).click();
  await page.locator('[data-item="name:Frame"]').dragTo(page.locator('[data-item="name:Tool"]'));
  await page.getByRole('button', {name:'Continue story'}).click();
  await expect(page.getByText('The kit is ready.', {exact:true})).toBeVisible();
  await expect(page.getByRole('button', {name:'Begin'})).toHaveCount(0);
  const popup = page.locator('dialog.chapter-popup');
  const footer = popup.locator('.chapter-actions');
  const close = popup.getByRole('button',{name:'Close',exact:true});
  await expect(close).toBeFocused();
  await expect(footer.locator('.popup-action-label')).toHaveText(['Restart','Stories','Encyclopedia']);
  await footer.getByRole('button', {name:'Restart', exact:true}).click();
  await page.getByRole('button', {name:'Restart story...', exact:true}).click();
  await page.getByRole('button', {name:'Cancel', exact:true}).click();
  await expect(popup).toContainText('The kit is ready.');
  await page.evaluate(() => localStorage.setItem('make-something-carousel-v1:/', 'stories/cookbook/cookbook.md'));
  await page.getByRole('link', {name:'Stories', exact:true}).click();
  await expect(page).toHaveURL(/\/index.html$/);
  await expect(active.getByRole('heading')).toHaveText('Mission to Mars');
  await expect(launch).toContainText('Continue');
  await launch.click();
  await expect(page.getByRole('dialog')).toContainText('The kit is ready.');
  await close.click();
  await expect(page.getByText('The End', {exact:true})).toBeVisible();
  await page.getByRole('button', {name:'Read this chapter'}).click();
  const home = page.getByRole('link', {name:'Stories', exact:true});
  const restart = page.getByRole('button', {name:'Restart', exact:true});
  await expect(home).toBeVisible();
  await expect(footer.locator('.popup-action-label')).toHaveText(['Restart','Stories','Encyclopedia']);
  await restart.click();
  await expect(page.getByRole('button', {name:'Restart chapter', exact:true})).toBeEnabled();
  await expect(page.getByRole('button', {name:'Restart story...', exact:true})).toBeEnabled();
  expect((await restart.boundingBox())!.x).toBeLessThan((await home.boundingBox())!.x);
  await page.evaluate(() => localStorage.setItem('make-something-carousel-v1:/', 'stories/cookbook/cookbook.md'));
  await home.click();
  await expect(page).toHaveURL(/\/index.html$/);
  await expect(active.getByRole('heading')).toHaveText('Mission to Mars');
  await expect(launch).toContainText('Continue');
  const openingCount = () => page.evaluate(() => localStorage.getItem(
    'combination-tutorial-opening-v1:' + encodeURIComponent(new URL('index.html', location.href).href)));
  expect(await openingCount()).toBe('1');
  await page.getByRole('button', {name:'Cookbook', exact:true}).click();
  await launch.click();
  await page.getByRole('button', {name:'Begin'}).click();
  await page.getByRole('button', {name:'Read this chapter'}).click();
  await page.getByRole('button', {name: 'Restart', exact: true}).click();
  await page.getByRole('button', {name: 'Restart story...', exact: true}).click();
  await page.getByRole('button', {name:'Restart story', exact:true}).click();
  await expect(page.getByRole('button', {name:'Begin', exact:true})).toBeVisible();
  expect(await openingCount()).toBe('1');
  await page.reload();
  await expect(page.getByRole('button', {name:'Begin', exact:true})).toBeVisible();
  await page.goto('/');
  await page.getByRole('button', {name:'Mission to Mars', exact:true}).click();
  await expect(launch).toContainText('Continue');
});

test('carousel wraps, swipes across the artwork, and launches a touch tutorial', async ({browser}) => {
  const context = await browser.newContext({isMobile:true, hasTouch:true, viewport:{width:390,height:844}});
  try {
    const page = await context.newPage();
    await page.emulateMedia({reducedMotion:'reduce'});
    await page.goto('/?utm_source=example&slide=stories/cookbook/cookbook.md');
    const address = page.url();
    const active = page.locator('.carousel-slide:visible');
    const title = active.getByRole('heading');
    const first = await title.textContent();
    await page.getByRole('button', {name:first!, exact:true}).focus();
    await page.keyboard.press('ArrowRight');
    await expect(page.getByRole('button', {name:'Creation', exact:true})).toBeFocused();
    await page.keyboard.press('ArrowLeft');
    await expect(page.getByRole('button', {name:first!, exact:true})).toBeFocused();
    await page.getByRole('button', {name:'Previous story'}).click();
    await expect(title).not.toHaveText(first!);
    await page.getByRole('button', {name:'Next story'}).click();
    await expect(title).toHaveText(first!);
    await expect(page).toHaveURL(address);
    const client = await context.newCDPSession(page);
    for (const dx of [-60,60]) {
      await client.send('Input.dispatchTouchEvent', {type:'touchStart', touchPoints:[{x:170,y:220}]});
      await client.send('Input.dispatchTouchEvent', {type:'touchMove', touchPoints:[{x:170+dx,y:220}]});
      await expect(page.locator('.carousel-slide:visible')).toHaveCount(2);
      await page.waitForTimeout(80);
      await client.send('Input.dispatchTouchEvent', {type:'touchEnd', touchPoints:[]});
      await expect(active).toHaveCount(1);
      await expect(title).toHaveText(first!);
    }
    for (const {positions, destination} of [
      {positions:[140,110], destination:'Creation'},
      {positions:[110,150], destination:first!},
    ]) {
      const start = Date.now() / 1000;
      await client.send('Input.dispatchTouchEvent', {type:'touchStart', touchPoints:[{x:170,y:220}], timestamp:start});
      for (const [index,x] of positions.entries()) {
        await client.send('Input.dispatchTouchEvent', {type:'touchMove', touchPoints:[{x,y:220}], timestamp:start + (index + 1) * .016});
      }
      await client.send('Input.dispatchTouchEvent', {type:'touchEnd', touchPoints:[], timestamp:start + .036});
      await expect(active).toHaveCount(1);
      await expect(title).toHaveText(destination);
    }
    const privacy = (await active.getByRole('link', {name:'Privacy', exact:true}).boundingBox())!;
    const x = Math.round(privacy.x + privacy.width / 2);
    const y = Math.round(privacy.y + privacy.height / 2);
    await client.send('Input.dispatchTouchEvent', {type:'touchStart', touchPoints:[{x,y}]});
    await client.send('Input.dispatchTouchEvent', {type:'touchMove', touchPoints:[{x:x-60,y}]});
    const translated = () => page.locator('.carousel-slide:not([hidden])').evaluateAll(slides => slides.map(slide =>
      ['.carousel-art','.carousel-bar','.carousel-dots','.carousel-description','.carousel-footer'].map(selector => {
        const node = slide.querySelector<HTMLElement>(selector)!;
        const bounds = node.getBoundingClientRect();
        if (selector === '.carousel-footer') return Math.round(bounds.x + (bounds.width - slide.clientWidth) / 2);
        return bounds.x - (selector === '.carousel-bar' ? parseFloat(getComputedStyle(node).marginLeft) : 0);
      })));
    await expect.poll(translated).toEqual([Array(5).fill(-60), Array(5).fill(330)]);
    expect(await page.locator('.carousel-slide:not([hidden]) .carousel-dots [aria-current="true"]').evaluateAll(dots =>
      dots.map(dot => dot.getAttribute('aria-label')))).toEqual([first, 'Creation']);
    await client.send('Input.dispatchTouchEvent', {type:'touchMove', touchPoints:[{x:x-200,y}]});
    await expect.poll(translated).toEqual([Array(5).fill(-200), Array(5).fill(190)]);
    await client.send('Input.dispatchTouchEvent', {type:'touchEnd', touchPoints:[]});
    await expect(active).toHaveCount(1);
    await expect(title).not.toHaveText(first!);
    await expect.poll(translated).toEqual([Array(5).fill(0)]);
    expect(context.pages()).toEqual([page]);
    await expect(page).toHaveURL(address);
    await page.reload();
    await expect(title).toHaveText('Creation');
    const second = await title.textContent();
    await client.send('Input.dispatchTouchEvent', {type:'touchStart', touchPoints:[{x:160,y:380}]});
    await client.send('Input.dispatchTouchEvent', {type:'touchMove', touchPoints:[{x:186,y:380}]});
    await expect.poll(translated).toEqual([Array(5).fill(-364), Array(5).fill(26)]);
    await page.waitForTimeout(80);
    await client.send('Input.dispatchTouchEvent', {type:'touchEnd', touchPoints:[]});
    await expect(active).toHaveCount(1);
    await expect(title).toHaveText(second!);
    await client.send('Input.dispatchTouchEvent', {type:'touchStart', touchPoints:[{x:100,y:220}]});
    await client.send('Input.dispatchTouchEvent', {type:'touchMove', touchPoints:[{x:250,y:220}]});
    await expect.poll(translated).toEqual([Array(5).fill(-240), Array(5).fill(150)]);
    await client.send('Input.dispatchTouchEvent', {type:'touchEnd', touchPoints:[]});
    await expect(active).toHaveCount(1);
    await expect(title).toHaveText(first!);
    await page.getByRole('button', {name:'Cookbook', exact:true}).tap();
    await expect(title).toHaveText('Cookbook');
    await expect(page).toHaveURL(address);
    await active.locator('a[data-story]').tap();
    await expect(page).toHaveURL(/\/index.html\?story=stories\/cookbook\/cookbook\.md$/);
    await expect(page.locator('.tutorial-overlay')).toHaveAttribute('data-modality', 'touch');
    await expect(page.getByRole('button', {name:'Begin'})).toBeVisible();
  } finally { await context.close(); }
});

test('all carousel covers are 780 × 1688 pixels and keep the same frame in a wide pane', async ({page}) => {
  await page.setViewportSize({width:1440, height:900});
  await page.goto('/');
  const art = page.locator('.carousel-slide:visible .carousel-art');
  const dots = page.locator('.carousel-slide:visible .carousel-dots button');
  const count = await dots.count();
  expect(count).toBeGreaterThan(0);
  for (let i = 0; i < count; i++) {
    await dots.nth(i).click();
    const {src, width, height} = await art.evaluate(async (img: HTMLImageElement) => {
      await img.decode();
      return {src: img.src, width: img.naturalWidth, height: img.naturalHeight};
    });
    expect({width, height}, src).toEqual({width:780, height:1688});
    await expect.poll(async () => (await art.boundingBox())?.width).toBeCloseTo(900 * 390 / 844, 0);
  }
  await page.setViewportSize({width:1032, height:1376});
  await expect(art).toHaveCSS('object-position', '50% 0%');
  await expect.poll(async () => (await art.boundingBox())?.y).toBe(0);
});

test('the cover, story, controls and board share the bundled Pagella family', async ({page}) => {
  await page.emulateMedia({reducedMotion:'reduce'});
  await page.goto(cookbookCatalogue);
  const cover = page.locator('.carousel-slide:not([inert]) a[data-story]');
  await expect(cover.locator('h2')).toHaveCSS('font-family', /MSW Pagella/);
  await cover.click();
  const begin = page.getByRole('button', {name:'Begin', exact:true});
  await expect(begin).toHaveCSS('font-family', /MSW Pagella/);
  const italic = page.locator('dialog .reading-text em').first();
  await expect(italic).toHaveCSS('font-family', /MSW Pagella/);
  expect(await italic.evaluate(el => {
    const css = getComputedStyle(el);
    return parseFloat(css.letterSpacing) / parseFloat(css.fontSize);
  })).toBeCloseTo(.02, 3);
  const loaded = await page.evaluate(async () => {
    const faces = [...document.fonts].filter(face => face.family.includes('MSW Pagella'));
    await Promise.all(faces.map(face => face.load()));
    return faces.map(face => face.weight + ' ' + face.style).sort();
  });
  expect(loaded).toEqual(['400 italic','400 normal','700 italic','700 normal']);
  await begin.click();
  await expect(page.locator('.objective-overlay')).toHaveCSS('font-family', /MSW Pagella/);
});

test('long carousel titles fit on one line between the arrows and regain their size on wider covers', async ({page}) => {
  await page.emulateMedia({reducedMotion:'reduce'});
  await page.goto('/');
  await page.getByRole('button', {name:'Royal Enfield Bullet', exact:true}).click();
  const slide = page.locator('.carousel-slide:visible');
  const fit = () => slide.evaluate(el => {
    const title = el.querySelector('h2')!;
    const box = title.getBoundingClientRect();
    const left = el.querySelector('.carousel-prev')!.getBoundingClientRect().right;
    const right = el.querySelector('.carousel-next')!.getBoundingClientRect().left;
    return {
      oneLine: title.offsetHeight <= parseFloat(getComputedStyle(title).lineHeight) + 1,
      fits: box.left >= left - 1 && box.right <= right + 1,
      shrunk: box.width < title.offsetWidth - 1,
    };
  });
  await expect.poll(fit).toEqual({oneLine:true, fits:true, shrunk:true});
  await page.setViewportSize({width:820, height:1180});
  await expect.poll(fit).toEqual({oneLine:true, fits:true, shrunk:false});
});

test('the carousel banner follows the cover scale and leaves room for the Theology description', async ({page}) => {
  await page.goto('/');
  await page.getByRole('button', {name:'Theology', exact:true}).click();
  const carousel = page.locator('.carousel-slide:not([hidden])');
  await expect(carousel.getByRole('heading')).toHaveText('Theology');
  for (const [width, height, expectedTop] of [
    [390, 844, 397], [417, 911, 428], [820, 1180, 834], [1032, 1376, 1050],
    [320, 568, 288], [1440, 900, 423],
  ]) {
    await page.setViewportSize({width, height});
    await expect.poll(() => carousel.evaluate(el => {
      const bar = el.querySelector('.carousel-bar')!.getBoundingClientRect();
      const abstract = el.querySelector<HTMLElement>('.carousel-description')!;
      return {
        top: Math.round(bar.y),
        clearOfFooter: abstract.getBoundingClientRect().bottom <= el.querySelector('.carousel-footer')!.getBoundingClientRect().top,
        fitsOrScrolls: abstract.scrollHeight <= abstract.clientHeight || (innerHeight === 568 && getComputedStyle(abstract).overflowY === 'auto'),
        inset: bar.x > el.getBoundingClientRect().x && bar.right < el.getBoundingClientRect().right,
        matchesArtworkWidth: Math.abs(parseFloat(getComputedStyle(abstract).fontSize) - Math.max(16, Math.min(18, el.clientWidth * .039))) < .03,
      };
    })).toEqual({top:expectedTop,clearOfFooter:true,fitsOrScrolls:true,inset:true,matchesArtworkWidth:true});
    const subtitle = carousel.locator('.carousel-description');
    expect(await subtitle.evaluate(el => {
      el.scrollTop = el.scrollHeight;
      return el.scrollHeight - el.clientHeight - el.scrollTop;
    })).toBeLessThanOrEqual(1);
  }
});

for (const [draw, title] of [[0.49999, 'Creation'], [0.5, 'Settlement']] as const) {
  test(`first launch picks ${title} and remembers it without a swipe`, async ({page}) => {
    await page.addInitScript(value => {
      Math.random = () => sessionStorage.getItem('relaunch') ? (value < 0.5 ? 0.9 : 0.1) : value;
    }, draw);
    await page.goto('/');
    const heading = page.locator('.carousel-slide.is-settled h2');
    await expect(heading).toHaveText(title);
    await page.evaluate(() => sessionStorage.setItem('relaunch', 'true'));
    await page.reload();
    await expect(heading).toHaveText(title);
  });
}

test('carousel selections preserve the address and history and persist by manuscript path', async ({page}) => {
  await page.emulateMedia({reducedMotion:'reduce'});
  await page.goto('/index.html?utm_source=example&slide=stories/cookbook/cookbook.md');
  const address = page.url();
  const active = page.locator('.carousel-slide:visible');
  expect(await active.locator('.carousel-dots button').evaluateAll(dots =>
    dots.map(dot => dot.getAttribute('aria-label')))).toEqual([
    'Cookbook', 'Creation', 'Settlement', 'Citroën 2CV', 'Mission to Mars', 'Dictionary Game', 'Theology',
    'Anatomy', 'History of ideas', 'Royal Enfield Bullet', 'MGB Roadster',
  ]);
  const mark = await page.evaluate(() => {
    history.replaceState({testMarker:true}, '');
    return history.length;
  });
  await page.getByRole('button', {name:'Previous story'}).click();
  await expect(active.getByRole('heading')).toHaveText('MGB Roadster');
  await expect(page).toHaveURL(address);
  await page.getByRole('button', {name:'Theology', exact:true}).click();
  await expect(active.getByRole('heading')).toHaveText('Theology');
  expect(await page.evaluate(() => [history.length, history.state])).toEqual([mark,{testMarker:true}]);
  await expect(page).toHaveURL(address);
  await page.reload();
  await expect(active.getByRole('heading')).toHaveText('Theology');
  await expect(page).toHaveURL(address);
  await page.evaluate(() => localStorage.setItem('make-something-carousel-v1:/', 'stories/removed/removed.md'));
  await page.reload();
  await expect(active.getByRole('heading')).toHaveText('Cookbook');
});

test('carousel continues navigating when storage is blocked', async ({page}) => {
  await page.addInitScript(() => Object.defineProperty(window, 'localStorage', {get: () => { throw new Error('storage blocked'); }}));
  await page.emulateMedia({reducedMotion:'reduce'});
  await page.goto('/');
  const active = page.locator('.carousel-slide:visible');
  await expect(active.getByRole('heading')).toHaveText('Cookbook');
  await page.getByRole('button', {name:'Next story'}).click();
  await expect(active.getByRole('heading')).toHaveText('Creation');
  await expect(page).toHaveURL(/\/$/);
});

test('the direct ending uses Goals without Stories and stays dismissed on reload', async ({page}) => {
  await page.emulateMedia({reducedMotion:'reduce'});
  await page.route('**/stories/mars/mars.md', route => route.fulfill({contentType:'text/markdown', body:story}));
  await page.goto('/index.html?story=stories/mars/mars.md');
  const address = page.url();
  await page.getByRole('button', {name:'Start', exact:true}).click();
  await page.getByRole('button', {name:'Begin', exact:true}).click();
  await page.locator('[data-item="name:Frame"]').dragTo(page.locator('[data-item="name:Tool"]'));
  await page.getByRole('button', {name:'Continue story'}).click();
  await expect(page.getByRole('link', {name:'Stories', exact:true})).toHaveCount(0);
  const popup = page.locator('dialog.chapter-popup');
  await expect(popup.locator('.popup-action-label')).toHaveText(['Restart']);
  await expect(popup.getByRole('button', {name:'End', exact:true})).toHaveCount(0);
  await popup.getByRole('button', {name:'Close', exact:true}).click();
  await expect(page.locator('dialog')).toHaveCount(0);
  await page.reload();
  await expect(page.getByText('The End', {exact:true})).toBeVisible();
  await expect(page.locator('dialog')).toHaveCount(0);
  await expect(page.getByText('The End', {exact:true})).toBeVisible();
  await expect(page).toHaveURL(address);
  await page.getByRole('button', {name:'Read this chapter'}).click();
  await expect(page.getByRole('link', {name:'Stories', exact:true})).toHaveCount(0);
  await expect(page.getByRole('button', {name:'Restart', exact:true})).toBeVisible();
});

test('the ending can open Encyclopedia without requeuing the reading on close', async ({page}) => {
  const withBook = story.replace('- Frame\n', '- Frame\n\n  A frame reading.\n\n');
  await page.route('**/ending/story.md', route => route.fulfill({contentType:'text/markdown',body:withBook}));
  await page.goto('/index.html?story=ending/story.md');
  const button = (name:string) => page.getByRole('button',{name,exact:true});
  await button('Start').click();
  await button('Begin').click();
  await page.locator('[data-item="name:Frame"]').dragTo(page.locator('[data-item="name:Tool"]'));
  await button('Continue story').click();
  await button('Encyclopedia').click();
  await expect(page.getByRole('dialog',{name:'Encyclopedia'})).toBeVisible();
  await button('Close').click();
  await expect(page.locator('dialog')).toHaveCount(0);
  await button('Read this chapter').click();
  await button('Restart').click();
  await button('Restart chapter').click();
  await expect(page.locator('.chapter-popup')).toContainText('The kit is ready.');
  await page.keyboard.press('Escape');
  await expect(page.locator('dialog')).toHaveCount(0);
  await page.reload();
  await expect(page.getByText('The End',{exact:true})).toBeVisible();
  await expect(page.locator('dialog')).toHaveCount(0);
});

test('arrow buttons slide in both directions quickly, retain focus and accept repeat clicks', async ({page}) => {
  await page.addInitScript(() => localStorage.setItem('make-something-carousel-v1:/', 'stories/cookbook/cookbook.md'));
  await page.goto('/');
  const visible = page.locator('.carousel-slide:not([hidden])');
  const active = page.locator('.carousel-slide:not([inert]) h2');
  const next = page.getByRole('button', {name:'Next story'});
  await next.focus();
  const hit = (await next.boundingBox())!;
  // Sample a real interpolation during the CSS transform, not just its ends.
  const sample = (direction: number) => page.evaluate(direction => new Promise<boolean>(resolve => {
    const first = document.querySelector<HTMLElement>('.carousel-slide:not([inert])')!;
    let remaining = 30;
    function frame() {
      const value = getComputedStyle(first).transform;
      const x = value === 'none' ? 0 : new DOMMatrix(value).m41;
      if (direction * x > 2 && Math.abs(x) < first.clientWidth - 2) resolve(getComputedStyle(first).transitionDuration === '0.5s');
      else if (remaining-- > 0) requestAnimationFrame(frame);
      else resolve(false);
    }
    requestAnimationFrame(frame);
  }), direction);
  const first = sample(-1);
  await page.keyboard.press('Enter');
  expect(await first).toBe(true);
  await page.mouse.click(hit.x + hit.width / 2, hit.y + hit.height / 2);
  await expect(active).toHaveText('Settlement');
  await expect(visible).toHaveCount(1);
  await expect(next).toBeFocused();

  const previous = page.getByRole('button', {name:'Previous story'});
  await previous.focus();
  const reverse = sample(1);
  await page.keyboard.press('Enter');
  expect(await reverse).toBe(true);
  await expect(active).toHaveText('Creation');
  await expect(visible).toHaveCount(1);
  await expect(previous).toBeFocused();
  await expect(page.locator('.carousel-slide.is-settling')).toHaveCount(0);
  await expect(page).toHaveURL(/\/$/);
});

test('the development carousel keeps its footer above the edge and opens links separately on touch', async ({browser}) => {
  const context = await browser.newContext({isMobile:true, hasTouch:true, viewport:{width:390,height:844}});
  try {
    const page = await context.newPage();
    await context.route('https://unto.me/make-something/*.html', route => route.fulfill({body:'App information'}));
    await page.goto('/index-dev.html');
    const address = page.url();
    const footer = page.getByRole('navigation', {name:'App information'});
    const position = await footer.boundingBox();
    expect(position).not.toBeNull();
    expect(position!.y + position!.height).toBeLessThan(844);

    await page.getByRole('button', {name:'Theology', exact:true}).tap();
    await expect(page.locator('.carousel-slide:visible h2')).toHaveText('Theology');
    expect(await footer.boundingBox()).toEqual(position);
    const active = page.locator('.carousel-slide:not([hidden])');
    await expect(active).toHaveAttribute('data-ink', /dark|light/);
    const {color, fontSize} = await active.locator('.carousel-description').evaluate(el => {
      const {color, fontSize} = getComputedStyle(el);
      return {color, fontSize};
    });
    await expect(footer.getByRole('button', {name:'Instructions'})).toHaveCount(0);
    const row = (await footer.getByRole('link', {name:'Support'}).boundingBox())!;
    for (const name of ['Support', 'Privacy']) {
      const link = footer.getByRole('link', {name});
      await expect(link).toHaveCSS('color', color);
      expect((await link.boundingBox())!.y).toBe(row.y);
      await expect(link).toHaveCSS('font-size', fontSize);
      await expect(link).toHaveCSS('text-decoration-line', 'underline');
      const [popup] = await Promise.all([page.waitForEvent('popup'), link.tap()]);
      await expect(popup).toHaveURL(`https://unto.me/make-something/${name.toLowerCase()}.html`);
      await popup.close();
      await expect(link).toHaveCSS('color', color);
    }
    await expect(page).toHaveURL(address);
  } finally { await context.close(); }
});

test('the carousel blur follows visible text and keeps long descriptions scrollable', async ({page}) => {
  // Give the whole Theology abstract room before checking the clipped version.
  await page.setViewportSize({width:320,height:740});
  await page.goto(cookbookCatalogue);
  const active = page.locator('.carousel-slide:not([inert])');
  const backdrop = active.locator('.carousel-description-backdrop');
  const layer = async () => {
    await expect(backdrop).toBeVisible();
    return backdrop.evaluate(el => {
      const canvas = el as HTMLCanvasElement;
      const clip = canvas.parentElement!.getBoundingClientRect();
      const rect = canvas.getBoundingClientRect();
      const data = canvas.getContext('2d')!.getImageData(0, 0, canvas.width, canvas.height).data;
      const range = document.createRange();
      const walker = document.createTreeWalker(canvas.nextElementSibling!, NodeFilter.SHOW_TEXT);
      let lastLine = clip.top;
      for (let text = walker.nextNode(); text; text = walker.nextNode()) {
        if (!text.textContent?.trim()) continue;
        range.selectNodeContents(text);
        for (const box of range.getClientRects()) {
          if (box.top < clip.bottom) lastLine = Math.max(lastLine, Math.min(box.bottom, clip.bottom));
        }
      }
      // Read the painted footprint, including the partially transparent feather.
      let lastPainted = 0;
      for (let i = 3; i < data.length; i += 4) {
        if (data[i]) lastPainted = Math.floor((i / 4) / canvas.width) + 1;
      }
      const end = Math.min(clip.bottom, rect.top + lastPainted * rect.height / canvas.height);
      return {height:end - clip.top, margin:end - lastLine, pointer:getComputedStyle(canvas).pointerEvents};
    });
  };
  // The painted backdrop now scales with the cover during the opening.
  await expect(page.locator('.collection-opening')).toHaveCount(0);
  const short = await layer();
  expect(short.pointer).toBe('none');
  expect(short.margin).toBeGreaterThanOrEqual(7);
  expect(short.margin).toBeLessThanOrEqual(9);
  await page.getByRole('button', {name:'Theology',exact:true}).click();
  await expect(active.getByRole('heading')).toHaveText('Theology');
  const long = await layer();
  expect(long.height).toBeGreaterThan(short.height + 45);
  expect(long.margin).toBeGreaterThanOrEqual(7);
  expect(long.margin).toBeLessThanOrEqual(9);
  // A constrained window still scrolls the abstract and bounds the backdrop
  // by the visible panel, not by the full scrollable document.
  await page.setViewportSize({width:320,height:300});
  const prose = active.locator('.carousel-description');
  await expect.poll(() => prose.evaluate(el => el.scrollHeight - el.clientHeight)).toBeGreaterThan(0);
  await prose.hover();
  await page.mouse.wheel(0, 120);
  await expect.poll(() => prose.evaluate(el => el.scrollTop)).toBeGreaterThan(0);
  const constrained = await layer();
  expect(constrained.height).toBeLessThan(long.height);
  expect(constrained.margin).toBeGreaterThanOrEqual(0);
  expect(constrained.margin).toBeLessThanOrEqual(9);
});

test('the subtitle chooses ink for the card and the footer links have separate blurs', async ({page}) => {
  await page.emulateMedia({reducedMotion:'reduce'});
  const cover = (art: string) => `<svg xmlns="http://www.w3.org/2000/svg" width="390" height="844">${art}</svg>`;
  await page.route('**/cookbook/assets/cover.webp', route => route.fulfill({contentType:'image/svg+xml', body:cover(`
    <rect width="390" height="844" fill="white"/>
    <rect x="185" width="20" height="650" fill="black"/>
    <rect x="195" y="740" width="195" height="104" fill="black"/>`)}));
  await page.route('**/settlement/assets/cover.webp', route => route.fulfill({contentType:'image/svg+xml', body:cover(`
    <rect width="390" height="844" fill="black"/>
    <rect x="185" width="20" height="650" fill="white"/>`)}));
  await page.goto(cookbookCatalogue);
  const active = page.locator('.carousel-slide:not([hidden])');
  const description = active.locator('.carousel-description');
  const support = active.getByRole('link', {name:'Support'});
  const privacy = active.getByRole('link', {name:'Privacy'});
  await expect(description).toHaveCSS('color', 'rgb(0, 0, 0)');
  await expect(description).toHaveCSS('font-weight', '500');
  await expect(support).toHaveCSS('color', 'rgb(0, 0, 0)');
  await expect(privacy).toHaveCSS('color', 'rgb(0, 0, 0)');
  const sampleLine = () => active.evaluate(slide => {
    const canvas = slide.querySelector('canvas')!;
    const rect = canvas.getBoundingClientRect();
    const range = document.createRange();
    range.selectNodeContents(slide.querySelector('.carousel-description p')!.firstChild!);
    const line = range.getClientRects()[0];
    const y = Math.floor((line.top + line.height / 2 - rect.top) * canvas.height / rect.height);
    const center = slide.getBoundingClientRect().left + slide.clientWidth / 2;
    const pixel = (x: number) => Array.from(canvas.getContext('2d')!.getImageData(
      Math.floor((x - rect.left) * canvas.width / rect.width), y, 1, 1).data);
    return [pixel(center), pixel(center - 40)];
  });
  // At 4.5:1 the first passing sRGB grey for black type is 117.
  expect(await sampleLine()).toEqual([[117,117,117,255],[255,255,255,255]]);
  for (const link of [support, privacy]) {
    await expect(link).toHaveCSS('text-shadow', 'none');
    expect(await link.evaluate(el => getComputedStyle(el, '::before').backdropFilter)).toBe('blur(2px)');
  }
  expect(await active.locator('.carousel-footer').evaluate(el => getComputedStyle(el, '::before').backdropFilter)).toBe('none');
  await active.getByRole('button', {name:'Settlement', exact:true}).click();
  await expect(active).toHaveAttribute('data-ink', 'light');
  // With white type the last passing grey is 118. The surrounding black survives.
  expect(await sampleLine()).toEqual([[118,118,118,255],[0,0,0,255]]);
  await expect(description).toHaveCSS('color', 'rgb(255, 255, 255)');
  await expect(description).toHaveCSS('font-weight', '400');
  await expect(support).toHaveCSS('color', 'rgb(255, 255, 255)');
  await expect(privacy).toHaveCSS('color', 'rgb(255, 255, 255)');
});

test('a move-only first chapter says Start but keeps saved positions; combining changes it to Continue', async ({page}) => {
  await page.emulateMedia({reducedMotion:'reduce'});
  const unfinished = story.replace('- Kit\n','- Kit\n- Spare\n')
    .replace('- Build -- Kit','- Build -- Kit\n- Find -- Spare')
    .replace('-> Kit','-> Kit\n- Kit [preserve] + Tool [preserve] -> Spare');
  await page.route('**/stories/cookbook/cookbook.md', route => route.fulfill({contentType:'text/markdown',body:unfinished}));
  await page.goto(cookbookCatalogue);
  const card = page.locator('a[data-story="stories/cookbook/cookbook.md"]');
  await expect(card).toContainText('Start');
  await card.click();
  await page.getByRole('button',{name:'Begin',exact:true}).click();

  const item = page.locator('[data-item="name:Frame"]'), starting = (await item.boundingBox())!;
  await page.mouse.move(starting.x + starting.width / 2, starting.y + starting.height / 2);
  await page.mouse.down();
  await page.mouse.move(85, 450, {steps:5});
  await page.mouse.up();
  const moved = (await item.boundingBox())!;
  expect(Math.abs(moved.y - starting.y)).toBeGreaterThan(30);
  const goals = page.getByRole('button',{name:'Read this chapter'});
  const home = page.getByRole('link',{name:'Stories',exact:true});
  await goals.click();
  await expect(page.getByRole('button',{name:'Restart',exact:true})).toBeVisible();
  await home.click();
  await expect(card).toContainText('Start');
  await card.click();
  await expect(page.getByRole('dialog')).toContainText('Make a kit.');
  await page.getByRole('button',{name:'Begin',exact:true}).click();
  await expect(item).toBeVisible();
  expect((await item.boundingBox())!.x).toBeCloseTo(moved.x, 0);
  expect((await item.boundingBox())!.y).toBeCloseTo(moved.y, 0);

  await item.dragTo(page.locator('[data-item="name:Tool"]'));
  await expect(page.locator('[data-item="name:Kit"]')).toBeVisible();
  await goals.click();
  await expect(page.getByRole('button',{name:'Restart',exact:true})).toBeVisible();
  await home.click();
  await expect(card).toContainText('Continue');
});

test('wonder backdrop swipes dismiss the discovery when returning home or browsing the previous chapter', async ({page}) => {
  const twoChapters = story.replace('## Ending\nThe kit is ready.', `## Field
The workshop is behind you.

**Items**
- Probe
- Sample

  You found a sample.

- Spare

  You made a spare.

- Spare

  A second discovery.

**Goals**
- Make the spare -- Spare

**Combinations**
- Kit [preserve] + Probe [preserve] -> Sample
- Sample [preserve] + Probe [preserve] -> Spare
`);
  await page.emulateMedia({reducedMotion:'reduce'});
  await page.route('**/stories/mars/mars.md', route => route.fulfill({contentType:'text/markdown', body:twoChapters}));
  const launch = async () => {
    await page.goto('/');
    await page.getByRole('button', {name:'Mission to Mars', exact:true}).click();
    await page.locator('.carousel-slide:visible a[data-story]').click();
  };
  const begin = page.getByRole('button', {name:'Begin', exact:true});
  const reading = page.getByRole('dialog');
  await launch();
  await begin.click();
  await page.locator('[data-item="name:Frame"]').dragTo(page.locator('[data-item="name:Tool"]'));
  await page.getByRole('button', {name:'Continue story'}).click();
  await expect(reading).toContainText('The workshop is behind you.');
  await begin.click();
  await page.locator('[data-item="name:Kit"]').dragTo(page.locator('[data-item="name:Probe"]'));
  await expect(reading).toContainText('You found a sample.');

  const drag = async (x: number, from: number, to: number) => {
    await page.mouse.move(x, from);
    await page.mouse.down();
    await page.mouse.move(x, to, {steps:5});
    await page.mouse.up();
  };
  const card = page.locator('.carousel-slide:visible a[data-story="stories/mars/mars.md"]');
  await drag(7, 190, 390);
  await expect(card).toBeFocused();
  await drag(20, 690, 390);
  await expect(page.locator('[data-item="name:Sample"]')).toBeInViewport();
  await expect(reading).toHaveCount(0);
  await page.reload();
  await expect(page.locator('[data-item="name:Sample"]')).toBeInViewport();
  await expect(reading).toHaveCount(0);
  await page.locator('[data-item="name:Sample"]').dragTo(page.locator('[data-item="name:Probe"]'));
  await expect(reading).toContainText('You made a spare.');
  await drag(7, 190, 390);
  await expect(page).toHaveURL(/\/index\.html$/);
  await expect(card).toBeVisible();
  await drag(20, 690, 390);
  await expect(reading).toContainText('A second discovery.');
  await page.mouse.move(20, 180);
  await page.mouse.down();
  await page.mouse.move(190, 180, {steps:5});
  await page.mouse.up();
  await expect(reading).toHaveCount(0);
  await expect.poll(() => page.locator('.viewport').evaluate(el => el.scrollLeft)).toBe(0);
  await drag(7, 190, 390);
  await expect(page).toHaveURL(/\/index.html$/);
  await expect(card).toBeVisible();
  await card.click();
  await expect(reading).toContainText('The workshop is behind you.');
  await begin.click();
  await expect(reading).toHaveCount(0);
  await expect(page.locator('[data-item="name:Sample"]')).toBeVisible();
  await page.locator('[data-item="name:Sample"]').dblclick();
  await expect(reading).toHaveAccessibleName('Encyclopedia');
  await expect(reading).toContainText('You found a sample.');
  await drag(7, 190, 390);
  await expect(reading).toHaveAccessibleName('Encyclopedia');
  await page.reload();
  await expect(page.locator('[data-item="name:Sample"]')).toBeVisible();
  await expect(reading).toHaveCount(0);
});
