import {test, expect, type Locator, type Page} from '@playwright/test';
import {jumpToChapter} from './debug-helpers.ts';

const story = `# Tutorial fixture
## First
background: ![room](data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='390' height='844'%3E%3Crect width='390' height='844' fill='%23eee2cb'/%3E%3C/svg%3E)
Try making things.
**Goals**
- Make C -- C
- Make E -- E
**Items**
- A
- B
- D
- C

  The first discovery.

  ---

- E

  Another discovery.

  ---

**Combinations**
- A [preserve] + B [preserve] -> C (tutorial)
- A [preserve] + D [preserve] -> E
## Second
Keep exploring.
**Goals**
- Make F -- F
**Items**
- Practice
**Combinations**
- C [preserve] + G [preserve] -> F
- G [preserve] + Practice -> Practice result
`;

async function open(page: Page, text = story) {
  await page.route('**/tutorial-*/story.md', route => route.fulfill({contentType: 'text/markdown', body: text}));
  await page.goto('/index.html?story=tutorial-one/story.md');
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
  await page.getByRole('button', {name: 'Start', exact: true}).click();
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
  await page.getByRole('button', {name: 'Begin', exact: true}).click();
}
const tile = (page: Page, name: string) => page.locator(`[data-item="name:${name}"]`);
const cue = (page: Page, kind: string) => page.locator(`.tutorial-overlay[data-tutorial="${kind}"]`);
async function drag(page: Page, from: Locator, to: Locator) {
  const source = (await from.boundingBox())!, target = (await to.boundingBox())!;
  await page.mouse.move(source.x + source.width / 2, source.y + source.height / 2); await page.mouse.down();
  await page.mouse.move(target.x + target.width / 2, target.y + target.height / 2, {steps: 5}); await page.mouse.up();
}
const combine = (page: Page, a: string, b: string) => drag(page, tile(page, a), tile(page, b));
async function firstCombinationInSecond(page: Page) {
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
  await tile(page, 'G').dragTo(tile(page, 'Practice'));
  await expect(tile(page, 'Practice result')).toBeVisible();
}
const creationSunPoint = {x: 197, y: 312.5};
const creationStarPoint = {x: 110.375, y: 203.75};
const creationAsteroidPoint = {x: 281.625, y: 203.75};

const alignmentCases = [
  {name: 'text card', item: 'Broken radio', declaration: '- Broken radio'},
  {name: 'wrapped compound', item: 'A particularly tall radio cabinet', declaration: '- A particularly tall radio cabinet (compound)\n  - unnamed slot: accepts Panel\n  - unnamed slot: accepts Shelf'},
  {name: 'fractional-size icon', item: 'Radio icon', declaration: `- Radio icon\n  - icon: ![radio](data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='173' height='119'%3E%3Crect width='173' height='119' fill='%23765'/%3E%3C/svg%3E)`},
];
for (const {name, item, declaration} of alignmentCases) test(`tutorial copy starts exactly over its ${name}, including after resizing`, async ({page}) => {
  // Control animation frames from startup, including those scheduled before the cue appears.
  await page.clock.install({time: new Date('2026-10-31T12:00:00Z')});
  await open(page, story.replace(/\bA\b/g, item).replace(`- ${item}\n`, `${declaration}\n`));
  await page.clock.pauseAt(new Date(await page.evaluate(() => Date.now()) + 1000));
  for (const width of [390, 320, 390]) {
    await page.setViewportSize({width, height: 844});
    await page.clock.runFor(32);
    // Resize events can arrive between frames. Observe the actual pickup pause instead
    // of assuming a fixed delay is still before travel begins.
    let pairs: {element: string; source: number[]; copy?: number[]}[] | undefined;
    for (let elapsed = 0; elapsed < 3600 && !pairs; elapsed += 100) {
      await page.clock.runFor(100);
      pairs = await tile(page, item).evaluate(source => {
        const gesture = document.querySelector<HTMLElement>('.tutorial-gesture')!;
        const start = source.getBoundingClientRect(), pointer = gesture.getBoundingClientRect();
        if (Number(gesture.style.opacity) < .1 || Math.abs(pointer.x - start.x - start.width / 2) > .1 || Math.abs(pointer.y - start.y - start.height / 2) > .1) return;
        const copy = document.querySelector('.tutorial-copy')!;
        const selector = '.item-label:not(.icon-name),.slot,.icon-stack,.icon-stack img';
        const originals = [source, ...source.querySelectorAll(selector)], copies = [copy, ...copy.querySelectorAll(selector)];
        return originals.map((original, index) => {
          const a = original.getBoundingClientRect(), b = copies[index]?.getBoundingClientRect();
          return {element: original.className, source: [a.x, a.y, a.width, a.height], copy: b && [b.x, b.y, b.width, b.height]};
        });
      });
    }
    await expect(page.locator('.tutorial-ghost')).toBeVisible();
    expect(pairs, `${name}: pickup pause at ${width}px`).toBeDefined();
    for (const pair of pairs!) {
      expect(pair.copy, `${name}: ${pair.element} at ${width}px`).toBeDefined();
      pair.source.forEach((value, index) => expect(Math.abs(pair.copy![index] - value), `${name}: ${pair.element}, dimension ${index} at ${width}px`).toBeLessThan(.1));
    }
  }
});

test('drag demonstration follows both operands and yields to any real drag, cancellation and resize', async ({page}) => {
  const errors: string[] = []; page.on('pageerror', error => errors.push(error.message));
  await open(page); await expect(cue(page, 'drag')).toBeVisible();
  await expect(cue(page, 'drag')).toHaveAttribute('data-modality', 'mouse');
  const label = cue(page, 'drag').locator('.tutorial-label');
  await expect(label).toHaveText('Drag and drop. It highlights what you can combine.');
  await expect(label).toBeVisible();
  await expect(tile(page, 'B')).toHaveAttribute('aria-describedby', 'tutorial-instruction');
  const initialLabel = (await label.boundingBox())!, target = (await tile(page, 'B').boundingBox())!;
  const scene = (await page.locator('.chapter-panel').boundingBox())!;
  expect(initialLabel.x + initialLabel.width / 2).toBeCloseTo(target.x + target.width / 2, 0);
  if (target.y - 9 - initialLabel.height >= Math.max(0, scene.y) + 8) {
    expect(initialLabel.y + initialLabel.height).toBeCloseTo(target.y - 9, 0);
  } else {
    expect(initialLabel.y).toBeCloseTo(target.y + target.height + 9, 0);
  }
  const gesture = page.locator('.tutorial-gesture');
  const start = await gesture.evaluate(element => element.style.transform);
  await expect.poll(() => gesture.evaluate(element => element.style.transform)).not.toBe(start);
  expect(await label.boundingBox()).toEqual(initialLabel);
  expect(await page.locator('.tutorial-overlay [data-item],.tutorial-overlay button').count()).toBe(0);
  for (const item of ['A', 'B', 'D']) {
    const before = await page.locator('.tutorial-path').getAttribute('d'), box = (await tile(page, item).boundingBox())!;
    await page.mouse.move(box.x + 15, box.y + 15); await page.mouse.down();
    await expect(label).toBeHidden();
    await expect(page.locator('.tutorial-ghost')).toBeHidden();
    await page.mouse.move(box.x + 15, box.y + 120, {steps: 4});
    await expect(page.locator('.tutorial-path')).toBeHidden();
    await expect(page.locator('.tutorial-arrow')).toBeHidden();
    await expect(page.locator('.tutorial-target')).toBeHidden();
    if (item !== 'D') await expect(page.locator('.tutorial-path')).not.toHaveAttribute('d', before!);
    await page.mouse.up(); await expect(cue(page, 'drag')).toBeVisible();
    await expect(label).toBeVisible();
    await expect(page.locator('.tutorial-ghost')).toBeVisible();
    await expect(page.locator('.tutorial-path')).toBeVisible();
  }
  const box = (await tile(page, 'A').boundingBox())!;
  await page.mouse.move(box.x + 15, box.y + 15); await page.mouse.down();
  await page.mouse.move(box.x + 15, box.y + 55);
  await page.evaluate(() => window.dispatchEvent(new Event('blur'))); await page.mouse.up();
  await expect(page.locator('.tutorial-ghost')).toBeVisible();
  expect((await tile(page, 'A').boundingBox())!.y).toBeCloseTo(box.y);
  await page.setViewportSize({width: 320, height: 740}); await expect(cue(page, 'drag')).toBeVisible();
  await expect(label).toBeVisible();
  const goalFontSize = await page.locator('.objective-line').first().evaluate(line => getComputedStyle(line).fontSize);
  await expect(label).toHaveCSS('font-size', goalFontSize);
  await expect.poll(async () => {
    const box = await label.boundingBox();
    return !!box && box.x >= 0 && box.x + box.width <= 320 && box.y >= 0 && box.y + box.height <= 740;
  }).toBe(true);
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true);
  expect(errors).toEqual([]);
});

test('the opening drag jiggles from the first outline through the gold drop cue', async ({page}) => {
  await page.goto('/index.html?story=stories/creation/creation.md');
  await page.getByRole('button', {name: 'Start', exact: true}).click();
  await page.locator('.tutorial-overlay').evaluate(root => {
    const outline = root.querySelector('.tutorial-target')!;
    const observer = new MutationObserver(() => {
      if (root.hasAttribute('hidden') || root.dataset.tutorial !== 'drag') return;
      root.dataset.firstTargetAnimation ??= getComputedStyle(outline).animationName;
      if (outline.classList.contains('tutorial-target-gold') && !outline.classList.contains('tutorial-target-jiggling')) {
        root.dataset.goldWithoutJiggle = 'true';
      }
    });
    observer.observe(root, {subtree: true, attributes: true, attributeFilter: ['hidden', 'class']});
  });
  await page.getByRole('button', {name: 'Begin', exact: true}).click();

  const opening = cue(page, 'drag');
  const outline = opening.locator('.tutorial-target');
  await expect(opening).toHaveAttribute('data-first-target-animation', 'tutorial-target-jiggle');
  await expect(outline).toHaveCSS('animation-name', 'tutorial-target-jiggle');
  await expect(outline).toHaveCSS('animation-duration', '0.22s');
  await expect(outline).toHaveCSS('stroke', 'rgb(48, 91, 89)');
  await expect(outline).toHaveCSS('stroke', 'rgb(255, 241, 181)');
  const waters = (await page.locator('[data-hotspot="name:Waters of the deep"]').boundingBox())!;
  const contact = (await cue(page, 'drag').locator('.tutorial-gesture').boundingBox())!;
  expect(contact.y).toBeGreaterThanOrEqual(waters.y);
  expect(contact.y).toBeLessThanOrEqual(waters.y + waters.height);
  await expect(outline).toHaveCSS('animation-name', 'none');
  await expect(outline).toHaveCSS('stroke', 'rgb(48, 91, 89)');
  await expect(opening).not.toHaveAttribute('data-gold-without-jiggle', 'true');
  await expect(page.locator('[data-hotspot="name:Void"]')).toHaveCount(0);

  await page.emulateMedia({reducedMotion: 'reduce'});
  await expect(outline).toBeVisible();
  await expect(outline).toHaveCSS('animation-name', 'none');
  await expect(cue(page, 'drag').locator('.tutorial-ghost')).toBeHidden();
});

test('Creation cues the compact Waters and expands it to receive Stars and Asteroids after Void', async ({page}) => {
  await page.emulateMedia({reducedMotion: 'reduce'});
  await page.goto('/index.html?story=stories/creation/creation.md');
  for (const name of ['Start', 'Begin']) await page.getByRole('button', {name, exact: true}).click();

  const label = cue(page, 'drag').locator('.tutorial-label');
  await expect(label).toBeVisible();
  const bounds = (await label.boundingBox())!;
  const source = (await tile(page, 'Air').boundingBox())!;
  const waters = page.locator('[data-hotspot="name:Waters of the deep"]');
  const opening = (await waters.boundingBox())!;
  const endpoint = await cue(page, 'drag').locator('.tutorial-path').evaluate((path: SVGPathElement) => {
    const point = path.getPointAtLength(path.getTotalLength()).matrixTransform(path.getScreenCTM()!);
    return {x: point.x, y: point.y};
  });
  expect(bounds.x + bounds.width / 2).toBeCloseTo(endpoint.x, 0);
  expect(endpoint.y - bounds.y - bounds.height).toBeCloseTo((source.height / 2 + 9) / 2, 0);
  expect(opening.width).toBeCloseTo(91.5, 1);

  await tile(page, 'Air').dragTo(waters);
  await page.getByRole('button', {name: 'Continue', exact: true}).click();
  const expanded = (await waters.boundingBox())!;
  const board = (await page.locator('.chapter-panel').boundingBox())!;
  expect(expanded.x - board.x).toBeCloseTo(board.x + board.width - expanded.x - expanded.width, 1);
  expect(expanded.x + expanded.width - board.x).toBeCloseTo(366.25, 1);
  expect(expanded.y - board.y).toBeCloseTo(117, 1);
  expect(expanded.height).toBeCloseTo(363, 1);
  const voidReceiver = page.locator('[data-hotspot="name:Void"]');
  const voidBounds = (await voidReceiver.boundingBox())!;
  const voidArt = (await voidReceiver.locator('.item-icon').boundingBox())!;
  expect(voidArt.x).toBeGreaterThan(expanded.x);
  expect(voidArt.x + voidArt.width).toBeLessThan(expanded.x + expanded.width);
  expect(voidArt.y).toBeGreaterThan(expanded.y);
  expect(voidArt.y + voidArt.height).toBeLessThan(expanded.y + expanded.height);
  expect(voidBounds.width).toBeCloseTo(228, 1);
  expect(voidBounds.height).toBeCloseTo(128, 1);
  expect(voidBounds.x + voidBounds.width / 2 - board.x).toBeCloseTo(215, 1);
  expect(voidBounds.y + voidBounds.height / 2 - board.y).toBeCloseTo(312.5, 1);
  await expect(page.locator('.objective-line').first()).toContainText('Let there be light');

  for (const {input, result, x, y} of [
    {input: 'Fire', result: 'Stars', ...creationStarPoint},
    {input: 'Earth', result: 'Asteroids', ...creationAsteroidPoint},
  ]) {
    await tile(page, input).dragTo(waters, {targetPosition: {x: x - expanded.x, y: y - expanded.y}});
    const placed = tile(page, result);
    await expect(placed).toBeVisible();
    const box = (await placed.boundingBox())!;
    expect(box.x + box.width / 2).toBeCloseTo(x, 0);
    expect(box.y + box.height / 2).toBeCloseTo(y, 0);
  }

  await drag(page, tile(page, 'Fire'), voidReceiver);
  const sun = tile(page, 'Sun');
  await expect(sun).toBeVisible();
  const sunBounds = (await sun.boundingBox())!;
  expect(sunBounds.width).toBeCloseTo(96, 1);
  expect(sunBounds.height).toBeCloseTo(96, 1);
  expect(sunBounds.x + sunBounds.width / 2 - board.x).toBeCloseTo(creationSunPoint.x, 1);
  expect(sunBounds.y + sunBounds.height / 2 - board.y).toBeCloseTo(creationSunPoint.y, 1);
  await page.getByRole('button', {name: 'Continue', exact: true}).click();
  await expect(page.locator('.objective-line').first()).toContainText('Let the dry ground appear');

  await tile(page, 'Earth').dragTo(voidReceiver, {
    targetPosition: {x: voidBounds.width - 10, y: voidBounds.height / 2},
  });
  const world = page.locator('[data-item="id:primordial-world"]');
  await expect(world).toBeVisible();
  await expect(world).toHaveAccessibleName('Proto-Earth');
  const worldBounds = (await world.boundingBox())!;
  expect(worldBounds.x + worldBounds.width / 2).toBeCloseTo(283, 1);
  expect(worldBounds.y + worldBounds.height / 2).toBeCloseTo(339.5, 1);
  expect(worldBounds.width).toBeCloseTo(64, 1);
  expect(worldBounds.height).toBeCloseTo(64, 1);
  await page.getByRole('button', {name: 'Continue', exact: true}).click();

  await drag(page, tile(page, 'Asteroids'), world);
  await expect(world).toHaveAccessibleName('Shattered Earth');
  await expect(world.locator('img')).toHaveAttribute('src', /\/shattered-earth\.webp$/);
  expect(await world.boundingBox()).toEqual(worldBounds);
  await page.getByRole('button', {name: 'Continue', exact: true}).click();
  await page.reload();
  await expect(world).toHaveAccessibleName('Shattered Earth');
  await expect(world.locator('img')).toHaveAttribute('src', /\/shattered-earth\.webp$/);
  await page.mouse.move(worldBounds.x + worldBounds.width / 2, worldBounds.y + worldBounds.height / 2);
  await page.mouse.down(); await page.mouse.move(283, 465, {steps: 5}); await page.mouse.up();
  const moved = (await world.boundingBox())!;
  expect(moved.y).toBeGreaterThan(worldBounds.y + 80);
  await drag(page, tile(page, 'Moon'), world);
  const steadied = page.locator('[data-item="id:steadied-world"]');
  await expect(steadied).toBeVisible();
  await expect(steadied).toHaveAccessibleName('Steady tilted world');
  expect(await steadied.boundingBox()).toEqual(moved);
  await page.getByRole('button', {name: 'Continue', exact: true}).click();

  await page.reload();
  await expect(waters).toBeVisible();
  expect((await waters.boundingBox())!.width).toBeCloseTo(expanded.width, 1);

  await drag(page, sun, steadied);
  await page.getByRole('button', {name: 'Continue story', exact: true}).click();
  await expect(page.getByText('The Earth is a fiery ball of magma.', {exact: false})).toBeVisible();
  await page.getByRole('button', {name: 'Begin', exact: true}).click();
  const secondScene = page.locator('.chapter-panel[data-chapter="1"]');
  const protoEarth = secondScene.locator('[data-item="id:steadied-world"]');
  await expect(protoEarth).toHaveAccessibleName('Proto-Earth');
  await expect(protoEarth.locator('img')).toHaveAttribute('src', /\/large-rocky-world\.webp$/);
  await expect(steadied).toHaveCount(1);
  expect((await protoEarth.boundingBox())!.width).toBeCloseTo(96, 1);
  await drag(page, tile(page, 'Water'), protoEarth);
  await expect(secondScene.locator('[data-item="name:Stone crust"]')).toBeVisible();
});

test('Creation uses the authored points outside compact Waters before Void', async ({page}) => {
  await page.emulateMedia({reducedMotion: 'reduce'});
  await page.goto('/index.html?story=stories/creation/creation.md');
  for (const name of ['Start', 'Begin']) await page.getByRole('button', {name, exact: true}).click();
  const waters = page.locator('[data-hotspot="name:Waters of the deep"]');
  const hotspot = (await waters.boundingBox())!;
  for (const {input, result, x, y} of [
    {input: 'Earth', result: 'Asteroids', ...creationAsteroidPoint},
    {input: 'Fire', result: 'Stars', ...creationStarPoint},
  ]) {
    await drag(page, tile(page, input), waters);
    const output = tile(page, result);
    await expect(output).toBeVisible();
    const box = (await output.boundingBox())!;
    expect(box.x + box.width / 2).toBeCloseTo(x, 0);
    expect(box.y + box.height / 2).toBeCloseTo(y, 0);
  }
  expect(await waters.boundingBox()).toEqual(hotspot);
  const stars = await tile(page, 'Stars').boundingBox();
  await page.reload();
  await expect(tile(page, 'Stars')).toBeVisible();
  expect(await tile(page, 'Stars').boundingBox()).toEqual(stars);
});

test('Creation places both early Waters results near their occupied creation points', async ({page}) => {
  await page.emulateMedia({reducedMotion: 'reduce'});
  await page.goto('/index.html?story=stories/creation/creation.md');
  const button = (name: string) => page.getByRole('button', {name, exact: true});
  for (const name of ['Start', 'Begin']) await button(name).click();
  const waters = page.locator('[data-hotspot="name:Waters of the deep"]');
  await drag(page, tile(page, 'Air'), waters);
  for (const name of ['Continue', 'Read this chapter', 'Restart', 'Restart chapter', 'Begin']) await button(name).click();

  const moveTo = async (name: string, x: number, y: number) => {
    const from = (await tile(page, name).boundingBox())!;
    await page.mouse.move(from.x + from.width / 2, from.y + from.height / 2);
    await page.mouse.down();
    await page.mouse.move(x, y, {steps: 5});
    await page.mouse.up();
  };
  await moveTo('Air', creationAsteroidPoint.x, creationAsteroidPoint.y);
  await drag(page, tile(page, 'Earth'), waters);
  const asteroids = tile(page, 'Asteroids');
  await expect(asteroids).toBeVisible();
  const first = (await asteroids.boundingBox())!;
  expect(Math.hypot(first.x + first.width / 2 - creationAsteroidPoint.x, first.y + first.height / 2 - creationAsteroidPoint.y)).toBeCloseTo(64, 0);

  await moveTo('Earth', creationStarPoint.x, creationStarPoint.y);
  await drag(page, tile(page, 'Fire'), waters);
  const stars = tile(page, 'Stars');
  await expect(stars).toBeVisible();
  const second = (await stars.boundingBox())!;
  expect(Math.hypot(second.x + second.width / 2 - creationStarPoint.x, second.y + second.height / 2 - creationStarPoint.y)).toBeCloseTo(64, 0);
  const xOverlap = Math.min(first.x + first.width, second.x + second.width) - Math.max(first.x, second.x);
  const yOverlap = Math.min(first.y + first.height, second.y + second.height) - Math.max(first.y, second.y);
  expect(Math.min(xOverlap, yOverlap)).toBeLessThanOrEqual(.1);
  expect(await asteroids.boundingBox()).toEqual(first);

  await page.reload();
  await expect(stars).toBeVisible();
  expect(await stars.boundingBox()).toEqual(second);
});

test('in iPad portrait, Sun lands beside the item blocking its authored point', async ({page}) => {
  await page.setViewportSize({width:1024, height:1366});
  await page.emulateMedia({reducedMotion:'reduce'});
  await page.goto('/index.html?story=stories/creation/creation.md');
  const button = (name: string) => page.getByRole('button', {name, exact: true});
  for (const name of ['Start','Begin']) await button(name).click();

  await drag(page, tile(page, 'Air'), page.locator('[data-hotspot="name:Waters of the deep"]'));
  await button('Continue').click();
  const voidReceiver = page.locator('[data-hotspot="name:Void"]');
  await drag(page, tile(page, 'Earth'), voidReceiver);
  await button('Continue').click();
  const cavity = (await voidReceiver.boundingBox())!;
  const scene = (await page.locator('.scene-art').boundingBox())!;
  const authoredX = scene.x + creationSunPoint.x * scene.width / 390;
  const authoredY = scene.y + creationSunPoint.y * scene.height / 844;
  await tile(page, 'Air').dragTo(voidReceiver, {
    targetPosition: {x: authoredX - cavity.x, y: authoredY - cavity.y},
  });
  const air = (await tile(page, 'Air').boundingBox())!;
  expect(air.x + air.width / 2).toBeCloseTo(authoredX, 0);
  expect(air.y + air.height / 2).toBeCloseTo(authoredY, 0);

  await drag(page, tile(page, 'Fire'), voidReceiver);
  const sun = tile(page, 'Sun');
  await expect(sun).toBeVisible();
  const landing = (await sun.boundingBox())!;
  const dx = Math.abs(landing.x + landing.width / 2 - authoredX);
  const dy = Math.abs(landing.y + landing.height / 2 - authoredY);
  expect(Math.hypot(dx, dy)).toBeCloseTo((air.width + landing.width) / 2, 0);
  expect(await tile(page, 'Air').boundingBox()).toEqual(air);
});

test('any combination completes dragging; lessons survive chapter restart and reload but a new story has its own opening drag', async ({page}) => {
  await open(page); await combine(page, 'A', 'D');
  await expect(tile(page, 'E')).toHaveCount(1); await expect(page.locator('.tutorial-overlay')).toBeHidden();
  await page.reload(); await expect(page.locator('.tutorial-overlay')).toBeHidden();
  await page.getByRole('button', {name: 'Continue', exact: true}).click();
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
  await page.getByRole('button', {name: 'Read this chapter'}).click();
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
  await page.getByRole('button', {name: 'Restart', exact: true}).click();
  await page.getByRole('button', {name: 'Restart chapter'}).click();
  await page.getByRole('button', {name: 'Begin', exact: true}).click();
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
  await page.reload(); await expect(page.locator('.tutorial-overlay')).toBeHidden();
  await page.goto('/index.html?story=tutorial-two/story.md');
  await page.getByRole('button', {name: 'Start', exact: true}).click();
  await page.getByRole('button', {name: 'Begin', exact: true}).click();
  await expect(cue(page, 'drag')).toBeVisible();
});

for (const reducedMotion of ['no-preference','reduce'] as const) test(`goals retain their backing and contrast during pickup and dragging (${reducedMotion})`, async ({page}) => {
  await page.emulateMedia({reducedMotion});
  await open(page, story.replace('- Make E -- E\n', '').replace('Keep exploring.', 'Keep exploring.\n**Items**\n- Plain tool')); await combine(page, 'A', 'B');
  await page.getByRole('button', {name: 'Continue', exact: true}).click();
  await page.getByRole('button', {name:'Continue story'}).click();
  await page.getByRole('button', {name:'Begin', exact:true}).click();
  await firstCombinationInSecond(page);
  await expect(cue(page, 'goals')).toBeVisible();
  const goal = page.locator('.objective-line').first();
  await expect.poll(() => goal.evaluate(element => element.getAnimations().some(a => a.id === 'goal-pulse'))).toBe(false);
  // Hold the tutorial's bright phase so time alone cannot change the comparison.
  const freezeBacking = () => goal.evaluate(element => element.getAnimations().forEach(animation => {
    animation.pause(); animation.currentTime = 312;
  }));
  await freezeBacking();
  const appearance = () => goal.evaluate(element => {
    const style = getComputedStyle(element);
    return {background: style.backgroundColor, color: style.color, shadow: style.boxShadow,
      opacity: style.opacity, dockOpacity: getComputedStyle(element.closest('.hud-stack')!).opacity};
  });
  const before = await appearance(), box = (await tile(page, 'Plain tool').boundingBox())!;
  await page.mouse.move(box.x + 15, box.y + 15); await page.mouse.down();
  await expect(page.locator('.tutorial-gesture')).toBeHidden();
  expect(await appearance()).toEqual(before);
  await page.mouse.move(50, 140, {steps: 4});
  await expect(tile(page, 'Plain tool')).toHaveClass(/dragging/);
  expect(await appearance()).toEqual(before);
  await page.mouse.up();
  // A release redraw can restart the tutorial cycle; compare the same phase.
  await freezeBacking();
  expect(await appearance()).toEqual(before);
  await expect(cue(page, 'goals')).toBeVisible();
});

test('early goals clicks count, and confirmed story restart from chapter one clears both tutorials', async ({page}) => {
  await open(page);
  await page.getByRole('button', {name: 'Read this chapter'}).click();
  await page.getByRole('button', {name: 'Close', exact: true}).click();
  await expect(cue(page, 'drag')).toBeVisible();
  await combine(page, 'A', 'B'); await page.getByRole('button', {name: 'Continue', exact: true}).click();
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
  await page.getByRole('button', {name: 'Read this chapter'}).click();
  await page.getByRole('button', {name: 'Restart', exact: true}).click();
  await page.getByRole('button', {name: 'Restart chapter'}).click();
  await page.getByRole('button', {name: 'Begin', exact: true}).click();
  await page.getByRole('button', {name: 'Read this chapter'}).click();
  await page.getByRole('button', {name: 'Restart', exact: true}).click();
  await page.getByRole('button', {name: 'Restart story...', exact: true}).click();
  await expect(page.getByText(/resets the tutorial progress for this story/)).toBeVisible();
  await page.getByRole('button', {name: 'Cancel', exact: true}).click();
  await page.getByRole('button', {name: 'Close', exact: true}).click();
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
  await page.getByRole('button', {name: 'Read this chapter'}).click();
  await page.getByRole('button', {name: 'Restart', exact: true}).click();
  await page.getByRole('button', {name: 'Restart story...', exact: true}).click();
  await page.getByRole('button', {name: 'Restart story', exact: true}).click();
  await expect(page.getByRole('button', {name: 'Begin', exact: true})).toBeVisible();
  await page.reload();
  await page.getByRole('button', {name: 'Begin', exact: true}).click();
  await expect(cue(page, 'drag')).toBeVisible();
  await combine(page, 'A', 'B'); await page.getByRole('button', {name: 'Continue', exact: true}).click();
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
});

test('goals lesson waits for a later chapter when the first combination completes the opening chapter', async ({page}) => {
  await open(page, story.replace('- Make E -- E\n', '').replace('- Practice\n', '- Practice\n- Practice result\n\n  ---\n\n  An encyclopedia entry.\n\n'));
  await combine(page, 'A', 'B'); await page.getByRole('button', {name: 'Continue', exact: true}).click();
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
  await page.getByRole('button', {name: 'Continue story'}).click();
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
  await page.getByRole('button', {name: 'Begin', exact: true}).click();
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
  await page.reload();
  await firstCombinationInSecond(page);
  await expect(tile(page, 'Practice result').locator('.reading-indicator')).toHaveCount(1);
  await expect(cue(page, 'goals')).toBeVisible();
});

test('touch Start selects a contact ring and a real touch drag remains unobstructed; reduced motion stays static', async ({browser}) => {
  const context = await browser.newContext({viewport: {width: 390, height: 844}, isMobile: true, hasTouch: true});
  const page = await context.newPage();
  await page.route('**/tutorial-one/story.md', route => route.fulfill({contentType: 'text/markdown', body: story.replace('- Make E -- E\n', '')}));
  await page.goto('/index.html?story=tutorial-one/story.md');
  await page.getByRole('button', {name: 'Start', exact: true}).tap();
  await page.getByRole('button', {name: 'Begin', exact: true}).tap();
  await expect(cue(page, 'drag')).toHaveAttribute('data-modality', 'touch');
  await expect(page.locator('.tutorial-cursor')).toBeHidden();
  const dragLabel = cue(page, 'drag').locator('.tutorial-label');
  await expect(dragLabel).toBeVisible();
  const session = await context.newCDPSession(page), a = (await tile(page, 'A').boundingBox())!, b = (await tile(page, 'B').boundingBox())!;
  await session.send('Input.dispatchTouchEvent', {type: 'touchStart', touchPoints: [{x: a.x + 20, y: a.y + 20}]});
  await expect(dragLabel).toBeHidden();
  await expect(tile(page, 'B')).toHaveClass(/\bpossible\b/);
  await expect(tile(page, 'D')).toHaveClass(/\bpossible\b/);
  await expect(page.locator('.tutorial-ghost')).toBeHidden();
  await session.send('Input.dispatchTouchEvent', {type: 'touchMove', touchPoints: [{x: b.x + 20, y: b.y + 20}]});
  await expect(page.locator('.tutorial-path')).toBeHidden();
  await session.send('Input.dispatchTouchEvent', {type: 'touchEnd', touchPoints: []});
  await expect(tile(page, 'C')).toHaveCount(1);
  await page.getByRole('button', {name: 'Continue', exact: true}).tap();
  await page.getByRole('button', {name:'Continue story'}).tap();
  await expect(page.locator('.game-surface')).not.toHaveClass(/chapter-sliding/);
  await page.getByRole('button', {name:'Begin',exact:true}).tap();
  await firstCombinationInSecond(page);
  await page.touchscreen.tap(2, 2);
  const label = cue(page, 'goals').locator('.tutorial-label');
  await expect(label).toHaveText('Tap to re-read chapter introduction');
  await expect(label).toBeVisible();
  const gesture = (await page.locator('.tutorial-gesture').boundingBox())!, bounds = (await label.boundingBox())!;
  expect(bounds.y + bounds.height).toBeCloseTo(gesture.y - 26, 0);
  await page.mouse.click(2, 2);
  await expect(label).toHaveText('Click to re-read chapter introduction');
  await page.touchscreen.tap(2, 2);
  await expect(label).toHaveText('Tap to re-read chapter introduction');
  await page.emulateMedia({reducedMotion: 'reduce'});
  await expect(page.locator('.tutorial-gesture')).toBeHidden();
  await expect(page.locator('.tutorial-arrow')).toBeHidden();
  await expect(page.locator('.tutorial-target')).toBeVisible();
  await page.getByRole('button', {name: 'Read this chapter'}).tap();
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
  await context.close();
});

test('keyboard Start, old saves and changed manuscripts preserve evidence without counting checkpoint actions', async ({page}) => {
  let text = story;
  await page.route('**/tutorial-one/story.md', route => route.fulfill({contentType: 'text/markdown', body: text}));
  await page.goto('/index.html?story=tutorial-one/story.md');
  await page.getByRole('button', {name: 'Start', exact: true}).focus(); await page.keyboard.press('Enter');
  await page.getByRole('button', {name: 'Begin', exact: true}).focus(); await page.keyboard.press('Enter');
  await page.emulateMedia({reducedMotion: 'reduce'});
  await expect(cue(page, 'drag')).toBeVisible(); await expect(page.locator('.tutorial-ghost')).toBeHidden();
  await expect(cue(page, 'drag').locator('.tutorial-label')).toBeVisible();
  await combine(page, 'A', 'B'); await page.getByRole('button', {name: 'Continue', exact: true}).click();
  // Emulate a pre-tutorial save: only the actual game actions remain.
  await page.evaluate(() => { for (const key of Object.keys(localStorage)) if (key.startsWith('combination-tutorial-')) localStorage.removeItem(key); });
  await page.reload(); await expect(page.locator('.tutorial-overlay')).toBeHidden();
  text = story.replace('Try making things.', 'Try combining the things here.');
  await page.reload(); await expect(page.locator('.tutorial-overlay')).toBeHidden();
  await jumpToChapter(page, 'Second', true); await page.getByRole('button', {name: 'Begin', exact: true}).click();
  await page.evaluate(() => { for (const key of Object.keys(localStorage)) if (key.startsWith('combination-tutorial-')) localStorage.removeItem(key); });
  await page.reload(); await firstCombinationInSecond(page);
  await expect(cue(page, 'goals')).toBeVisible();
  expect(await page.evaluate(() => Object.keys(localStorage).some(key => key.startsWith('combination-tutorial-v1:') || key.startsWith('combination-tutorial-drag-v2:')))).toBe(false);
});

test('a tutorial-only storage failure remains visible after a successful game save', async ({page}) => {
  await page.addInitScript(() => {
    const write = Storage.prototype.setItem;
    Storage.prototype.setItem = function(key, value) {
      if (key.startsWith('combination-tutorial-')) throw new DOMException('Full', 'QuotaExceededError');
      write.call(this, key, value);
    };
  });
  await open(page); await combine(page, 'A', 'B');
  await page.getByRole('button', {name: 'Continue', exact: true}).click();
  await expect(page.locator('.save-alert')).toContainText('Tutorial progress could not be saved');
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
});

test('carousel arrivals share advanced tutorials; direct entry and restart stay story-scoped', async ({page}) => {
  await page.emulateMedia({reducedMotion:'reduce'});
  for (const path of ['cookbook/cookbook', 'mars/mars'])
    await page.route(`**/stories/${path}.md`, route => route.fulfill({contentType:'text/markdown',body:story}));
  const button = (name: string) => page.getByRole('button', {name, exact:true});
  const openCarousel = async (name: string) => {
    await page.goto('/');
    await button(name).click();
    await page.locator('.carousel-slide:not([inert]) a[data-story]').click();
    await button('Begin').click();
  };
  const combineOpening = async () => {
    await expect(cue(page, 'drag')).toBeVisible();
    await combine(page, 'A', 'B');
    await button('Continue').click();
  };
  await openCarousel('Cookbook');
  await combineOpening();
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
  await button('Read this chapter').click();
  await page.getByRole('link', {name:'Home',exact:true}).click();

  await openCarousel('Mission to Mars');
  await combineOpening();
  await expect(cue(page, 'goals')).toBeHidden();
  await page.reload();
  await expect(tile(page, 'C')).toBeVisible();
  await expect(cue(page, 'goals')).toBeHidden();

  await page.goto('/');
  await page.goto('/index.html?story=stories/mars/mars.md');
  await expect(tile(page, 'C')).toBeVisible();
  await expect(cue(page, 'drag')).toBeHidden();
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
  await button('Read this chapter').click();
  await page.getByRole('button', {name: 'Restart', exact: true}).click();
  await button('Restart chapter').click();
  await button('Begin').click();
  await button('Read this chapter').click();
  await page.getByRole('button', {name: 'Restart', exact: true}).click();
  await page.getByRole('button', {name: 'Restart story...', exact: true}).click();
  await button('Restart story').click();
  await expect(button('Begin')).toBeVisible();
  await page.reload();
  await expect(button('Begin')).toBeVisible();

  const flags = await page.evaluate(() => {
    const key = (path: string) => encodeURIComponent(new URL(path, location.href).href);
    return {
      sharedGoals: JSON.parse(localStorage.getItem('combination-tutorial-v1:' + key('index.html'))!).goalsDone,
      direct: localStorage.getItem('combination-tutorial-v1:' + key('stories/mars/mars.md')),
      firstMars: localStorage.getItem('combination-tutorial-drag-v2:' + key('stories/mars/mars.md')),
      firstCookbook: localStorage.getItem('combination-tutorial-drag-v2:' + key('stories/cookbook/cookbook.md')),
      cookbookSave: !!localStorage.getItem('combination-progress-v2:' + key('stories/cookbook/cookbook.md')),
    };
  });
  expect(flags).toEqual({sharedGoals:true, direct:null, firstMars:null, firstCookbook:'true', cookbookSave:true});
  await openCarousel('Mission to Mars');
  await combineOpening();
  await expect(cue(page, 'goals')).toBeHidden();
});

test('a successful later-chapter combination does not mark the opening drag complete', async ({page}) => {
  const first = story.split('## Second')[0];
  await open(page, first + `## Second
Keep exploring.
**Goals**
- Make F -- F
**Items**
- X
- Y
- F
**Combinations**
- X [preserve] + Y [preserve] -> F
`);
  await expect(cue(page, 'drag')).toBeVisible();
  await jumpToChapter(page, 'Second', true);
  await page.getByRole('button', {name:'Begin',exact:true}).click();
  await combine(page, 'X', 'Y');
  await expect(tile(page, 'F')).toBeVisible();
  expect(await page.evaluate(() => Object.keys(localStorage)
    .some(key => key.startsWith('combination-tutorial-drag-v2:')))).toBe(false);
});

test('each five unfinished gestures offer help, waiting for an open reading and continuing across reloads', async ({page}) => {
  await open(page);
  const help = page.getByRole('dialog', {name:'How to play'});
  for (let n = 0; n < 4; n++) await page.mouse.click(12, 80);
  await expect(help).toHaveCount(0);
  await page.getByRole('button', {name:'Read this chapter'}).click();
  await expect(help).toHaveCount(0);
  await page.getByRole('button', {name:'Close', exact:true}).click();
  await expect(help).toBeVisible();
  await expect(help.getByText(/double-click/)).toBeVisible();
  await page.mouse.click(12, 80);
  await expect(help).toHaveCount(0);
  await tile(page, 'A').click();
  await page.reload();
  await expect(tile(page, 'A')).toBeVisible();
  for (let n = 0; n < 3; n++) await page.mouse.click(12, 80);
  await expect(help).toHaveCount(0);
  await page.mouse.click(12, 80);
  await expect(help).toBeVisible();
});

test('a successful fifth gesture resets the count and the second window can still offer help', async ({page}) => {
  await open(page);
  const help = page.getByRole('dialog', {name:'How to play'});
  for (let n = 0; n < 4; n++) await page.mouse.click(12, 80);
  await combine(page, 'A', 'B');
  await page.getByRole('button', {name:'Continue', exact:true}).click();
  for (let n = 0; n < 4; n++) await page.mouse.click(12, 80);
  await expect(help).toHaveCount(0);
  await page.mouse.click(12, 80);
  await expect(help).toBeVisible();
  await help.getByRole('button', {name:'Close'}).click();
  for (let n = 0; n < 5; n++) await tile(page, 'A').click();
  await expect(help).toBeVisible();
  await help.getByRole('button', {name:'Close'}).click();
  await combine(page, 'A', 'D');
  await page.getByRole('button', {name:'Continue', exact:true}).click();
  for (let n = 0; n < 6; n++) await page.mouse.click(12, 80);
  await expect(help).toHaveCount(0);
});

test('the next chapter reevaluates its lesson even when the previous lesson was ignored', async ({page}) => {
  const text = story.replace('- Make E -- E\n', '') + `
## Third
Keep exploring.
**Goals**
- Make H -- H
**Items**
- Extra
- Bookmarked item

  ---

  Its encyclopedia entry.

**Combinations**
- F [preserve] + Extra -> Bookmarked item
- F + Bookmarked item -> H
`;
  await open(page, text);
  await combine(page, 'A', 'B');
  await page.getByRole('button', {name:'Continue', exact:true}).click();
  const advance = async () => {
    await page.getByRole('button', {name:'Continue story'}).click();
    await page.getByRole('button', {name:'Begin', exact:true}).click();
  };
  await advance();
  await firstCombinationInSecond(page);
  await expect(cue(page, 'goals')).toBeVisible();
  await combine(page, 'C', 'G');
  await advance();
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
  await tile(page, 'F').dragTo(tile(page, 'Extra'));
  await expect(cue(page, 'encyclopedia')).toBeVisible();
  await tile(page, 'Bookmarked item').dblclick();
  const helpLink = page.locator('.encyclopedia-list').getByRole('link', {name:'How to play'});
  // Expose the index on a single-page display.
  await page.getByRole('button', {name:'Index', exact:true}).click();
  await helpLink.click();
  const detail = page.locator('.encyclopedia-detail');
  await expect(detail.getByText('How to play', {exact:true})).toBeVisible();
  await expect(detail.locator('.help-demo img')).toHaveCount(3);
  await detail.getByRole('button', {name:'Index', exact:true}).click();
  await expect(helpLink).toBeFocused();

  await page.setViewportSize({width:1100, height:700});
  await expect(detail).toHaveAttribute('aria-hidden', 'false');
  const chapter = page.locator('.encyclopedia-chapter h2').first();
  expect((await helpLink.boundingBox())!.x).toBeCloseTo((await chapter.boundingBox())!.x);
  const other = page.getByRole('link', {name:'Bookmarked item', exact:true});
  await expect(helpLink).toHaveCSS('font-family', await other.evaluate(el => getComputedStyle(el).fontFamily));
  await other.click();
  await helpLink.click();
  await expect(helpLink).toHaveAttribute('aria-current', 'true');
  await expect(detail.getByText('How to play', {exact:true})).toBeVisible();
  expect((await detail.boundingBox())!.x).toBeGreaterThan((await helpLink.boundingBox())!.x);
  await detail.locator('.help-demo img').evaluateAll(images => Promise.all(images.map(img => (img as HTMLImageElement).decode())));
  await page.getByRole('button', {name:'Close', exact:true}).click();
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
});

test('the encyclopedia reminder waits a played chapter, survives reload and teaches on a different creation', async ({page}) => {
  await page.emulateMedia({reducedMotion:'reduce'});
  const chapters = ['First', 'Second', 'Third', 'Fourth'].map((title, i) => `
## ${title}
Explore.
**Goals**
- Finish -- Result ${i}
**Items**
- Reading ${i}

  ---

  An entry for chapter ${i}.

**Combinations**
- Ingredient ${i} + Tool ${i} [preserve] -> Reading ${i}${i === 0 ? ' (tutorial)' : ''}
- Reading ${i} + Tool ${i} -> Result ${i}
`);
  await open(page, '# Four chapters\n' + chapters.join('\n'));
  const button = (name: string) => page.getByRole('button', {name, exact:true});
  const makeReading = (i: number) => tile(page, 'Ingredient ' + i).dragTo(tile(page, 'Tool ' + i));
  const finish = async (i: number) => {
    await tile(page, 'Reading ' + i).dragTo(tile(page, 'Tool ' + i));
    await button('Continue story').click();
    await button('Begin').click();
  };
  await button('Read this chapter').click();
  await button('Close').click();
  await makeReading(0);
  await finish(0);
  await makeReading(1);
  await expect(cue(page, 'encyclopedia')).toBeVisible();
  await tile(page, 'Reading 1').dblclick();
  await button('Close').click();
  await tile(page, 'Reading 1').dblclick();
  await button('Close').click();
  await finish(1);
  await makeReading(2);
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
  await finish(2);
  await page.reload();
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
  await makeReading(3);
  const reminder = cue(page, 'encyclopedia-reminder');
  await expect(reminder).toBeVisible();
  await expect(reminder.locator('.tutorial-label')).toHaveText('Remember: double-click for encyclopedia');
  await page.reload();
  await expect(reminder).toBeVisible();
  await tile(page, 'Reading 3').dblclick();
  await button('Close').click();
  await page.reload();
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
});

test('Creation keeps the opening prompt until any successful combination and restores it on restart', async ({page}) => {
  await page.goto('/index.html?story=stories/creation/creation.md');
  const button = (name: string) => page.getByRole('button', {name, exact: true});
  const reading = page.locator('dialog');
  const hint = reading.getByText('Let there be a vault in the heavens', {exact: true});
  await button('Start').click();
  await expect(hint).toBeVisible();
  await button('Begin').click();
  await button('Read this chapter').click();
  await expect(hint).toBeVisible();
  await button('Close').click();
  await drag(page, tile(page, 'Earth'), page.locator('[data-hotspot="name:Waters of the deep"]'));
  await expect(tile(page, 'Asteroids')).toBeVisible();
  await page.reload();
  await button('Read this chapter').click();
  await expect(reading).toContainText('In the beginning, the Earth was without form, and void.');
  await expect(hint).toHaveCount(0);
  await page.getByRole('button', {name: 'Restart', exact: true}).click();
  await button('Restart chapter').click();
  await expect(hint).toBeVisible();
});
