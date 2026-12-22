import {test, expect, type Page} from '@playwright/test';
import {openDebugPanel} from './debug-helpers.ts';

async function pixelDifference(page: Page, before: Buffer, after: Buffer) {
  return page.evaluate(async images => {
    const pixels = await Promise.all(images.map(async data => {
      const image = new Image(); image.src = `data:image/png;base64,${data}`; await image.decode();
      const canvas = document.createElement('canvas'); canvas.width = image.width; canvas.height = image.height;
      const context = canvas.getContext('2d')!; context.drawImage(image, 0, 0);
      return context.getImageData(0, 0, image.width, image.height).data;
    }));
    return pixels[0].reduce((max, value, i) => Math.max(max, Math.abs(value - pixels[1][i])), 0);
  }, [before.toString('base64'), after.toString('base64')]);
}

async function openFixture(page: Page, icons = false, obstructDebug = false) {
  await page.emulateMedia({reducedMotion: 'reduce'});
  const manuscript = `# Goal layers
## Workshop
background: ![room](room.svg)

Arrange the pieces.
**Goals**
- Put the finished piece on the workbench -- D @ Bench
**Items**
${['A', 'B', 'D', ...(obstructDebug ? ['Antenna'] : [])].map(id => `- ${id}${icons ? `\n  - icon: ![${id}](tile.svg)` : ''}`).join('\n')}
**Hotspots**
- Bench (center 331.5px, 801.8px)
${obstructDebug ? '- Antenna (center 331.5px, 25.32px)' : ''}
**Combinations**
- A [preserve] + B [preserve] -> D
`;
  await page.route('**/goal-layers/story.md', route => route.fulfill({contentType: 'text/markdown', body: manuscript}));
  await page.route('**/goal-layers/room.svg', route => route.fulfill({contentType: 'image/svg+xml', body: '<svg xmlns="http://www.w3.org/2000/svg" width="390" height="844"><rect width="390" height="844" fill="#507a83"/></svg>'}));
  await page.route('**/goal-layers/tile.svg', route => route.fulfill({contentType: 'image/svg+xml', body: '<svg xmlns="http://www.w3.org/2000/svg" width="224" height="224"><rect width="224" height="224" fill="#b8ad80"/></svg>'}));
  await page.goto('/index.html?story=goal-layers/story.md');
  await page.getByRole('button', {name: 'Start', exact: true}).click();
  await page.getByRole('button', {name: 'Begin', exact: true}).click();
  await page.locator('.scene-art').evaluate((image: HTMLImageElement) => image.decode());
  return manuscript;
}

for (const icons of [false, true]) test(`${icons ? 'icons' : 'cards'} stay above goals during pickup, movement and release without leaving cutouts`, async ({page}) => {
  await page.setViewportSize(icons ? {width: 320, height: 740} : {width: 390, height: 844});
  await openFixture(page, icons);
  const goals = page.getByRole('button', {name: 'Read this chapter'}), tile = page.locator('[data-item="name:A"]');
  const dock = (await goals.boundingBox())!, source = (await tile.boundingBox())!;
  const line = (await page.locator('.objective-line').boundingBox())!;
  // The tutorial label deliberately hides its own shadow during a drag.
  const goalsScreenshot = () => page.screenshot({clip: line, style: '.tutorial-overlay {visibility:hidden}'});
  const clearGoals = await goalsScreenshot();
  const pickup = {x: source.x + source.width / 2, y: source.y + source.height / 2};
  const destination = {x: dock.x + dock.width / 2, y: dock.y + dock.height / 2};
  await page.mouse.move(pickup.x, pickup.y); await page.mouse.down();
  await page.mouse.move(destination.x, destination.y, {steps: 4});
  await expect(tile).toHaveClass(/dragging/);
  const overlap = (await tile.boundingBox())!;
  const x = Math.max(overlap.x + 4, line.x), y = Math.max(overlap.y + 4, line.y);
  const clip = {x, y, width: Math.min(overlap.x + overlap.width - 4, line.x + line.width) - x, height: Math.min(overlap.y + overlap.height - 4, line.y + line.height) - y};
  expect(clip.width).toBeGreaterThan(0); expect(clip.height).toBeGreaterThan(0);
  const dragged = await page.screenshot({clip});
  const unobscuredTile = await page.screenshot({clip, style: '.hud-stack {visibility:hidden!important}'});
  expect(await pixelDifference(page, dragged, unobscuredTile)).toBeLessThanOrEqual(1);
  await page.mouse.up();
  expect(await pixelDifference(page, dragged, await page.screenshot({clip}))).toBeLessThanOrEqual(1);
  expect(await page.evaluate(({x,y}) => document.elementFromPoint(x,y)?.closest<HTMLElement>('[data-item]')?.dataset.item, destination)).toBe('name:A');

  // Move away but keep holding: goals must repaint immediately, before release.
  await page.mouse.move(destination.x, destination.y); await page.mouse.down();
  await page.mouse.move(pickup.x, pickup.y, {steps: 4});
  await expect(tile).toHaveClass(/dragging/);
  expect(await pixelDifference(page, clearGoals, await goalsScreenshot())).toBeLessThanOrEqual(1);
  await page.mouse.up();
  expect(await pixelDifference(page, clearGoals, await goalsScreenshot())).toBeLessThanOrEqual(1);

  // The fixed workbench also sits over the goals and owns the overlapping input.
  const station = (await page.locator('[data-hotspot="name:Bench"]').boundingBox())!;
  const point = {x: Math.min(dock.x + dock.width - 8, station.x + station.width / 2), y: dock.y + dock.height / 2};
  expect(await page.evaluate(({x,y}) => document.elementFromPoint(x,y)?.closest<HTMLElement>('[data-hotspot]')?.dataset.hotspot, point)).toBe('name:Bench');
  await goals.click({position: {x: 12, y: dock.height / 2}});
  await expect(page.getByRole('button', {name: 'Close', exact: true})).toBeVisible();
});

test('a full-scene hotspot changes the scenery behind the goal and advance arrow', async ({page}) => {
  await page.emulateMedia({reducedMotion:'reduce'});
  await page.route('**/ice/story.md', route => route.fulfill({contentType:'text/markdown',body:`# Changing scenery
## Ice
background: ![Valley](dark.svg)
Freeze the valley.
**Goals**
- Melt the ice -- Thaw
**Hotspots**
- Glacier (center 390px, 844px)
  - icon: ![Ice](ice.svg)
  - hitbox: (center 520px, 620px) (size 200px, 160px)
**Items**
- Snow
- Sun
- Glacier
- Thaw
**Combinations**
- Snow [consume] + Sun [preserve] -> Glacier
- Sun [consume] @ Glacier [preserve] -> Thaw
## The End
Spring returns.`}));
  await page.route('**/ice/*.svg', route => {
    const ice = route.request().url().endsWith('/ice.svg');
    return route.fulfill({contentType:'image/svg+xml', body:`<svg xmlns="http://www.w3.org/2000/svg" width="${ice ? 1560 : 780}" height="${ice ? 3376 : 1688}">
      <rect width="100%" height="100%" fill="${ice ? '#f6faff' : '#15202a'}"/></svg>`});
  });
  await page.goto('/index.html?story=ice/story.md');
  await page.getByRole('button', {name:'Start', exact:true}).click();
  await page.getByRole('button', {name:'Begin', exact:true}).click();
  const scene = page.locator('.scene-page[data-active]');
  await expect(scene).toHaveAttribute('data-goal-ink', 'light');
  const sun = page.locator('[data-item="name:Sun"]');
  await page.locator('[data-item="name:Snow"]').dragTo(sun);
  const glacier = page.locator('[data-hotspot="name:Glacier"]');
  await expect(glacier).toBeVisible();
  expect(await glacier.boundingBox()).toEqual({x:210, y:270, width:100, height:80});

  // An opaque image can obscure a control that still passes visibility and hit tests.
  async function checkPaint(selector: string, clip?: {x:number; y:number; width:number; height:number}) {
    clip ??= (await scene.locator(selector).boundingBox())!;
    const style = '.tutorial-overlay {visibility:hidden}';
    const shown = await page.screenshot({clip, style});
    const hidden = await page.screenshot({clip, style: `${style} ${selector} {visibility:hidden!important}`});
    expect(await pixelDifference(page, shown, hidden), selector).toBeGreaterThan(100);
  }
  await checkPaint('.goal-text');
  await expect(scene).toHaveAttribute('data-goal-ink', 'dark');
  await checkPaint('.scene-overlay', {x:10, y:700, width:20, height:20});
  await sun.dragTo(glacier);
  await expect(scene.locator('.chapter-next')).toBeVisible();
  await checkPaint('.chapter-next span');
  await scene.locator('.chapter-next').click();
  await expect(page.locator('dialog')).toContainText('Spring returns.');
});

test('unfinished and checked goals keep contrast across opposing artwork and chapter scrollback', async ({page}) => {
  await page.emulateMedia({reducedMotion: 'reduce'});
  await page.route('**/goal-contrast/story.md', route => route.fulfill({contentType: 'text/markdown', body: `# Goal contrast
## Workshop
background: ![Dark room](dark.svg)

Make a kit.
**Goals**
- Make the spacer -- Part
- Assemble the finished kit -- Kit
**Items**
- A
- B
**Combinations**
- A [preserve] + B [preserve] -> Part
- Part [preserve] + B [preserve] -> Kit
## Outside
background: ![Bright yard](light.svg)

Make a housing.
**Goals**
- Fit the inner panel -- Cover
- Finish the housing -- Case
**Items**
- Tool
**Combinations**
- Kit [preserve] + Tool [preserve] -> Cover
- Cover [preserve] + Tool [preserve] -> Case
`}));
  await page.route('**/goal-contrast/*.svg', route => {
    const dark = route.request().url().endsWith('dark.svg');
    return route.fulfill({contentType: 'image/svg+xml', body: `<svg xmlns="http://www.w3.org/2000/svg" width="390" height="844">
      <rect width="390" height="844" fill="${dark ? '#161a24' : '#fff6da'}"/>
      <rect x="160" width="35" height="844" fill="${dark ? 'white' : 'black'}"/>
    </svg>`});
  });
  const tile = (name: string) => page.getByRole('button', {name, exact: true});
  const active = page.locator('.scene-page[data-active]');
  const earlier = page.locator('.scene-page:not([data-active])');
  const checkContrast = async (ink: 'light' | 'dark', scene = active) => {
    await expect(scene).toHaveAttribute('data-goal-ink', ink);
    const canvas = scene.locator('.objective-backdrop');
    await expect(scene.locator('.objective-line.done .goal-checkbox')).toHaveText(scene === active ? ['✓'] : ['✓','✓']);
    await expect.poll(() => scene.locator('.objective-line.done').evaluateAll(rows =>
      rows.some(row => row.getAnimations().some(animation => animation.id === 'goal-pulse')))).toBe(false);
    const {ratios, font, weight} = await canvas.evaluate((backdrop: HTMLCanvasElement, ink) => {
      const luminance = (r: number, g: number, b: number) => {
        const [red, green, blue] = [r,g,b].map(byte => {
          const srgb = byte / 255;
          return srgb <= .04045 ? srgb / 12.92 : ((srgb + .055) / 1.055) ** 2.4;
        });
        return .2126*red + .7152*green + .0722*blue;
      };
      const {width,height} = backdrop;
      const pixels = backdrop.getContext('2d')!.getImageData(0,0,width,height).data;
      const bounds = backdrop.getBoundingClientRect();
      const dock = backdrop.closest('button')!;
      const range = document.createRange();
      const ratios = [...dock.querySelectorAll('.objective-line')].map(row => {
        range.selectNodeContents(row.querySelector('.goal-text')!);
        const boxes = [...range.getClientRects(), row.querySelector('.goal-checkbox')!.getBoundingClientRect()];
        let limit = ink === 'light' ? 0 : 1;
        for (const box of boxes) {
          const left = Math.floor((box.left - bounds.left) * width / bounds.width);
          const right = Math.ceil((box.right - bounds.left) * width / bounds.width);
          const top = Math.floor((box.top - bounds.top) * height / bounds.height);
          const bottom = Math.ceil((box.bottom - bounds.top) * height / bounds.height);
          for (let y = top; y < bottom; y++) for (let x = left; x < right; x++) {
            const i = (y * width + x) * 4;
            const value = luminance(pixels[i], pixels[i+1], pixels[i+2]);
            limit = ink === 'light' ? Math.max(value, limit) : Math.min(value, limit);
          }
        }
        const [r,g,b] = getComputedStyle(row).color.match(/\d+/g)!.map(Number);
        const foreground = luminance(r,g,b);
        return ink === 'light' ? (foreground+.05)/(limit+.05) : (limit+.05)/(foreground+.05);
      });
      return {ratios, font:parseFloat(getComputedStyle(dock).fontSize), weight:getComputedStyle(dock).fontWeight};
    }, ink);
    expect(ratios).toHaveLength(2);
    expect(Math.min(...ratios)).toBeGreaterThanOrEqual(4.5);
    expect(font).toBeGreaterThanOrEqual(16);
    expect(weight).toBe('400');
  };

  await page.goto('/index.html?story=goal-contrast/story.md');
  await tile('Start').click();
  await tile('Begin').click();
  await tile('A').dragTo(tile('B'));
  await checkContrast('light');
  await tile('Part').dragTo(tile('B'));
  await tile('Continue story').click();
  await tile('Begin').click();
  await tile('Kit').dragTo(tile('Tool'));
  await checkContrast('dark');
  await page.locator('.viewport').evaluate(viewport => { viewport.scrollLeft = viewport.clientWidth / 2; });
  await checkContrast('light', earlier);
  await checkContrast('dark');
  await page.locator('.viewport').evaluate(viewport => { viewport.scrollLeft = 0; });
  await expect(active).not.toBeInViewport();
  await expect(earlier).toBeInViewport();
  await page.keyboard.press('ArrowRight');
  await expect(active).toBeInViewport();
  await checkContrast('dark');
});

test('bug and red pencil remain visible during dragging and usable above overlapping items', async ({page}) => {
  await page.setViewportSize({width: 1100, height: 844});
  const manuscript = await openFixture(page);
  const debug = page.locator('.debug-toggle'), tile = page.locator('[data-item="name:A"]');
  for (const edited of [false, true]) {
    if (edited) {
      await openDebugPanel(page);
      const editor = page.getByRole('textbox', {name: 'Story Markdown'});
      await editor.focus(); await page.keyboard.press('ControlOrMeta+A');
      await page.keyboard.insertText(manuscript.replace('Put the finished piece', 'Place the finished piece'));
      await expect(debug).toHaveClass(/edit-indicator/);
      await expect(page.locator('.objective-line')).toContainText('Place the finished piece');
      await page.getByRole('button', {name: 'Close debug panel'}).click();
    } else await expect(debug).not.toHaveClass(/edit-indicator/);
    const source = (await tile.boundingBox())!, control = (await debug.boundingBox())!;
    const pickup = {x: source.x + source.width / 2, y: source.y + source.height / 2};
    const destination = {x: control.x + control.width / 2, y: control.y + control.height / 2};
    await page.mouse.move(pickup.x, pickup.y);
    const visible = await page.screenshot({clip: control});
    await page.mouse.down();
    await page.mouse.move(pickup.x, pickup.y - 80, {steps: 4});
    await expect(tile).toHaveClass(/dragging/);
    await expect(debug).toHaveCSS('opacity', '1');
    expect(await pixelDifference(page, visible, await page.screenshot({clip: control}))).toBeLessThanOrEqual(1);
    await page.mouse.move(destination.x, destination.y, {steps: 4});
    await expect(debug).toHaveCSS('pointer-events', 'none');
    await page.mouse.up();
    expect(await page.evaluate(({x,y}) => document.elementFromPoint(x,y)?.closest('.debug-toggle') !== null, destination)).toBe(true);
    await debug.click();
    await expect(page.getByRole('textbox', {name: 'Story Markdown'})).toBeVisible();
    await page.getByRole('button', {name: 'Close debug panel'}).click();
    // Pick up the part of the tile outside the control, then move it away.
    const covered = (await tile.boundingBox())!;
    await page.mouse.move(covered.x + 4, covered.y + covered.height / 2);
    await page.mouse.down(); await page.mouse.move(source.x + 4, pickup.y, {steps: 4});
    await expect(debug).toHaveCSS('opacity', '1');
    expect(await pixelDifference(page, visible, await page.screenshot({clip: control}))).toBeLessThanOrEqual(1);
    await page.mouse.up();
  }
});

for (const width of [320, 390]) test(`debug opens above a fixed hotspot at ${width}px, including after reload`, async ({page}) => {
  await page.setViewportSize({width, height: 844});
  await openFixture(page, false, true);
  const debug = page.getByRole('button', {name: 'Toggle debug panel'});
  const station = page.locator('[data-hotspot="name:Antenna"]');
  for (const reload of [false, true]) {
    if (reload) await page.reload();
    await expect(station).toBeVisible();
    const control = (await debug.boundingBox())!, obstacle = (await station.boundingBox())!;
    const point = {x: control.x + control.width / 2, y: control.y + control.height / 2};
    expect(point.x).toBeGreaterThan(obstacle.x); expect(point.x).toBeLessThan(obstacle.x + obstacle.width);
    expect(point.y).toBeGreaterThan(obstacle.y); expect(point.y).toBeLessThan(obstacle.y + obstacle.height);
    expect(await page.evaluate(({x,y}) => document.elementFromPoint(x,y)?.closest('.debug-toggle') !== null, point)).toBe(true);
    await debug.click();
    await expect(page.getByRole('dialog', {name: 'Jump to chapter'})).toBeVisible();
    await page.getByRole('button', {name: 'Close debug panel'}).click();
  }
});
