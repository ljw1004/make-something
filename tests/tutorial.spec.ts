import {test, expect, type Locator, type Page} from '@playwright/test';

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
  // The checklist uses a native animation. Let it land before freezing requestAnimationFrame.
  await expect(cue(page, 'drag').locator('.tutorial-ghost')).toBeVisible();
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
  await expect(label).toHaveText('Pick up an item, and combine it with another');
  await expect(label).toBeVisible();
  await expect(tile(page, 'A')).toHaveAttribute('aria-describedby', 'tutorial-instruction');
  const initialLabel = (await label.boundingBox())!, source = (await tile(page, 'A').boundingBox())!;
  const scene = (await page.locator('.chapter-panel').boundingBox())!;
  expect(initialLabel.x).toBeCloseTo(Math.max(scene.x + 8, source.x + (source.width - initialLabel.width) / 2), 0);
  if (source.y - initialLabel.height >= Math.max(0, scene.y) + 8) {
    expect(initialLabel.y + initialLabel.height).toBeCloseTo(source.y, 0);
  } else {
    expect(initialLabel.y).toBeCloseTo(source.y + source.height, 0);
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
  await expect(outline).toHaveCSS('stroke', 'rgb(255, 226, 156)');
  await expect(outline).toHaveCSS('stroke-dasharray', '1px, 5px');
  await expect(outline).toHaveCSS('stroke', 'rgb(255, 241, 181)');
  await expect(outline).toHaveCSS('stroke-dasharray', 'none');
  const waters = (await page.locator('[data-hotspot="name:Waters of the deep"]').boundingBox())!;
  const contact = (await cue(page, 'drag').locator('.tutorial-gesture').boundingBox())!;
  expect(contact.y).toBeGreaterThanOrEqual(waters.y);
  expect(contact.y).toBeLessThanOrEqual(waters.y + waters.height);
  await expect(outline).toHaveCSS('animation-name', 'none');
  await expect(outline).toHaveCSS('stroke', 'rgb(255, 226, 156)');
  await expect(opening).not.toHaveAttribute('data-gold-without-jiggle', 'true');
  await expect(page.locator('[data-hotspot="name:Void"]')).toHaveCount(0);

  await page.emulateMedia({reducedMotion: 'reduce'});
  await expect(outline).toBeVisible();
  await expect(outline).toHaveCSS('animation-name', 'none');
  await expect(cue(page, 'drag').locator('.tutorial-ghost')).toBeHidden();
});

test('the nameplate joins only the source and keeps gameplay lettering on both pieces', async ({page}) => {
  await page.goto('/index.html?story=stories/cookbook/cookbook.md');
  for (const name of ['Start','Begin']) await page.getByRole('button', {name, exact:true}).click();
  const label = cue(page, 'drag').locator('.tutorial-label');
  await expect(label).toBeVisible();
  const grain = tile(page, 'Grain'), source = grain.locator('.icon-name');
  const destination = tile(page, 'Millstone').locator('.icon-name');
  const instruction = (await label.boundingBox())!, tab = (await source.boundingBox())!;
  expect(instruction.y + instruction.height).toBeCloseTo(tab.y, 1);
  expect(instruction.y + instruction.height).toBeLessThan((await destination.boundingBox())!.y);
  const lettering = (badge: Locator) => badge.evaluate(el => {
    const {fontFamily, fontWeight, fontSize, color} = getComputedStyle(el);
    return {fontFamily, fontWeight, fontSize, color};
  });
  const original = await Promise.all([lettering(source), lettering(destination)]);
  await grain.hover(); await page.mouse.down();
  await expect(label).toBeHidden();
  await expect(source).toBeVisible();
  await expect(destination).toBeVisible();
  expect(await Promise.all([lettering(source), lettering(destination)])).toEqual(original);
  await page.mouse.up();
  await expect(label).toBeVisible();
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
  await expect(tile(page, 'Air').locator('.icon-name')).toBeVisible();
  await expect(waters.locator('.icon-name')).toBeVisible();
  const opening = (await waters.boundingBox())!;
  const badge = (await tile(page, 'Air').locator('.icon-name').boundingBox())!;
  // An upward route leaves the source name and its instruction together below Air.
  expect(badge.y).toBeGreaterThanOrEqual(source.y + source.height);
  expect(bounds.y).toBeCloseTo(badge.y + badge.height, 1);
  expect(bounds.x).toBeCloseTo(Math.max(8, badge.x + (badge.width - bounds.width) / 2), 0);
  expect(opening.width).toBeCloseTo(91.5, 1);

  await tile(page, 'Air').dragTo(waters);
  await page.getByRole('button', {name: 'Close', exact: true}).click();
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

  await tile(page, 'Earth').hover();
  await page.mouse.down();
  const tooltips = cue(page, 'explore').locator('.tutorial-label');
  await expect(tooltips).toHaveCount(2);
  for (const [index, receiver] of [waters, voidReceiver].entries()) {
    const badge = receiver.locator('.icon-name');
    await expect(badge).toBeVisible();
    await expect.poll(async () => {
      const name = (await badge.boundingBox())!, tip = (await tooltips.nth(index).boundingBox())!;
      return name.y - tip.y - tip.height;
    }).toBeCloseTo(0, 1);
  }
  await page.mouse.up();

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
  await expect(sun).toBeHidden();
  await page.getByRole('button', {name: 'Close', exact: true}).click();
  await expect(sun).toBeVisible();
  const sunBounds = (await sun.boundingBox())!;
  expect(sunBounds.width).toBeCloseTo(96, 1);
  expect(sunBounds.height).toBeCloseTo(96, 1);
  expect(sunBounds.x + sunBounds.width / 2 - board.x).toBeCloseTo(creationSunPoint.x, 1);
  expect(sunBounds.y + sunBounds.height / 2 - board.y).toBeCloseTo(creationSunPoint.y, 1);
  await expect(page.locator('.objective-line').first()).toContainText('Let the dry ground appear');

  await tile(page, 'Earth').dragTo(voidReceiver, {
    targetPosition: {x: voidBounds.width - 10, y: voidBounds.height / 2},
  });
  const world = page.locator('[data-item="id:primordial-world"]');
  await expect(world).toBeHidden();
  await page.getByRole('button', {name: 'Close', exact: true}).click();
  await expect(world).toBeVisible();
  await expect(world).toHaveAccessibleName('Proto-Earth');
  const worldBounds = (await world.boundingBox())!;
  expect(worldBounds.x + worldBounds.width / 2).toBeCloseTo(283, 1);
  expect(worldBounds.y + worldBounds.height / 2).toBeCloseTo(339.5, 1);
  expect(worldBounds.width).toBeCloseTo(64, 1);
  expect(worldBounds.height).toBeCloseTo(64, 1);

  await drag(page, tile(page, 'Asteroids'), world);
  await expect(world).toHaveAccessibleName('Shattered Earth');
  await expect(world.locator('img')).toHaveAttribute('src', /\/shattered-earth\.webp$/);
  expect(await world.boundingBox()).toEqual(worldBounds);
  await page.getByRole('button', {name: 'Close', exact: true}).click();
  await page.reload();
  await expect(world).toHaveAccessibleName('Shattered Earth');
  await expect(world.locator('img')).toHaveAttribute('src', /\/shattered-earth\.webp$/);
  await page.mouse.move(worldBounds.x + worldBounds.width / 2, worldBounds.y + worldBounds.height / 2);
  await page.mouse.down(); await page.mouse.move(283, 465, {steps: 5}); await page.mouse.up();
  const moved = (await world.boundingBox())!;
  expect(moved.y).toBeGreaterThan(worldBounds.y + 80);
  await drag(page, tile(page, 'Moon'), world);
  const steadied = page.locator('[data-item="id:steadied-world"]');
  await expect(steadied).toBeHidden();
  await page.getByRole('button', {name: 'Close', exact: true}).click();
  await expect(steadied).toBeVisible();
  await expect(steadied).toHaveAccessibleName('Steady tilted world');
  expect(await steadied.boundingBox()).toEqual(moved);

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
  for (const name of ['Close', 'Read this chapter', 'Restart', 'Restart chapter', 'Begin']) await button(name).click();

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

test('Goals options waits for the second combination in its chapter and retires across stories when Goals opens', async ({page}) => {
  const text = story.replace('- Practice\n', '- Practice\n- Practice result\n\n  ---\n\n  Optional reading.\n')
    + '- G [preserve] + Practice result -> More practice\n';
  await open(page, text);
  const button = (name: string) => page.getByRole('button', {name, exact:true});
  const options = cue(page, 'options'), label = options.locator('.tutorial-label');
  const goals = button('Read this chapter');
  const reachSecondChapter = async () => {
    await combine(page, 'A', 'B');
    await button('Close').click();
    await combine(page, 'A', 'D');
    await button('Close').click();
    await button('Continue story').click();
    await button('Begin').click();
  };
  await reachSecondChapter();
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
  await firstCombinationInSecond(page);
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
  // Keep the next result clear of the Goals button and check that moving an item does not count.
  await tile(page, 'Practice result').hover();
  await page.mouse.down();
  await page.mouse.move(195, 400, {steps:5});
  await page.mouse.up();
  await expect(options).toBeHidden();
  await page.reload();
  await expect(options).toBeHidden();
  await combine(page, 'G', 'Practice result');
  await expect(label).toHaveText('Click here for options');
  await goals.dispatchEvent('pointerdown', {pointerType:'touch'});
  await goals.dispatchEvent('pointerup', {pointerType:'touch'});
  await expect(label).toHaveText('Tap here for options');
  await expect(label).toBeVisible();
  await expect(options.locator('.tutorial-gesture')).toBeHidden();
  expect(await options.evaluate(el => el.getAnimations({subtree:true}).length)).toBe(0);
  const box = (await label.boundingBox())!, panel = (await goals.boundingBox())!;
  expect(panel.y - box.y - box.height).toBeCloseTo(4, 0);
  await page.reload();
  await expect(label).toBeVisible();
  await goals.click();
  await expect(options).toBeHidden();
  await expect(page.locator('.chapter-popup')).toBeVisible();
  await page.goto('/index.html?story=tutorial-two/story.md');
  for (const name of ['Start', 'Begin']) await page.getByRole('button', {name, exact:true}).click();
  await reachSecondChapter();
  await firstCombinationInSecond(page);
  await combine(page, 'G', 'Practice result');
  await expect(goals).toBeVisible();
  await expect(options).toBeHidden();
});

test('Creation keeps the Sun name flush beneath its encyclopedia cue', async ({page}) => {
  await page.addInitScript(() => {
    const catalogue = new URL('/index.html', location.href);
    localStorage.setItem('combination-tutorial-options-v1:' + encodeURIComponent(catalogue.href), 'true');
    localStorage.setItem('combination-tutorial-opening-v1:' + encodeURIComponent(catalogue.href), '2');
  });
  await page.goto('/index.html?story=stories/creation/creation.md');
  const button = (name: string) => page.getByRole('button', {name, exact: true});
  for (const name of ['Start', 'Begin']) await button(name).click();
  await drag(page, tile(page, 'Air'), page.locator('[data-hotspot="name:Waters of the deep"]'));
  await button('Close').click();
  await drag(page, tile(page, 'Fire'), page.locator('[data-hotspot="name:Void"]'));
  await button('Close').click();
  const sun = tile(page, 'Sun');
  const label = cue(page, 'encyclopedia').locator('.tutorial-label');
  const name = sun.locator('.icon-name');
  await expect(label).toHaveText('Double-click for Encyclopedia');
  await page.mouse.move(0, 0);
  await expect(sun).not.toHaveClass(/newly-created/);
  await expect(name).toBeVisible();
  await expect(name).toHaveCSS('opacity', '1');
  await expect(label.locator('.open-book')).toBeVisible();
  await expect(sun.locator('.reading-indicator .open-book')).toBeVisible();
  const badge = (await name.boundingBox())!, tip = (await label.boundingBox())!;
  expect(tip.y + tip.height).toBeCloseTo(badge.y, 0);
  expect(tip.x + tip.width / 2).toBeCloseTo(badge.x + badge.width / 2, 0);
  expect(await sun.getAttribute('title')).toBeNull();
  await sun.dblclick();
  await expect(page.locator('.encyclopedia-reading')).toContainText('The Sun supplies');
  await expect(sun).not.toHaveClass(/tutorial-named/);
});

test('in iPad portrait, Sun lands beside the item blocking its authored point', async ({page}) => {
  await page.setViewportSize({width:1024, height:1366});
  await page.emulateMedia({reducedMotion:'reduce'});
  await page.goto('/index.html?story=stories/creation/creation.md');
  const button = (name: string) => page.getByRole('button', {name, exact: true});
  for (const name of ['Start','Begin']) await button(name).click();

  await drag(page, tile(page, 'Air'), page.locator('[data-hotspot="name:Waters of the deep"]'));
  await button('Close').click();
  const voidReceiver = page.locator('[data-hotspot="name:Void"]');
  await drag(page, tile(page, 'Earth'), voidReceiver);
  await button('Close').click();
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
  await expect(sun).toBeHidden();
  await button('Close').click();
  await expect(sun).toBeVisible();
  const landing = (await sun.boundingBox())!;
  const dx = Math.abs(landing.x + landing.width / 2 - authoredX);
  const dy = Math.abs(landing.y + landing.height / 2 - authoredY);
  expect(Math.hypot(dx, dy)).toBeCloseTo((air.width + landing.width) / 2, 0);
  expect(await tile(page, 'Air').boundingBox()).toEqual(air);
});

test('an unmarked first combination carries exploration into another story, and a second retires it across both stories', async ({page}) => {
  await open(page);
  const button = (name: string) => page.getByRole('button', {name, exact:true});
  const idle = cue(page, 'explore').getByText('Choose a goal. Pick up something that might help.', {exact:true});
  await combine(page, 'A', 'D');
  await expect(tile(page, 'E')).toBeVisible();
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
  await page.reload();
  await button('Close').click();
  await expect(idle).toBeVisible();
  await button('Read this chapter').click();
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
  await button('Restart').click();
  await button('Restart chapter').click();
  await button('Begin').click();
  await expect(idle).toBeVisible();
  await page.goto('/index.html?story=tutorial-two/story.md');
  await button('Start').click();
  await button('Begin').click();
  await expect(idle).toBeVisible();
  await combine(page, 'A', 'B');
  await expect(cue(page, 'remaining-goals')).toBeHidden();
  await button('Close').click();
  await expect(cue(page, 'remaining-goals').getByText('Complete remaining goals', {exact:true})).toBeVisible();
  await page.goto('/index.html?story=tutorial-one/story.md');
  await expect(tile(page, 'A')).toBeVisible();
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
});

test('the chapter arrow takes over when the second combination finishes chapter one', async ({page}) => {
  await open(page);
  for (const partner of ['B','D']) {
    await combine(page, 'A', partner);
    await page.getByRole('button', {name:'Close', exact:true}).click();
  }
  await expect(page.getByRole('button', {name:'Continue story'})).toBeVisible();
  await expect(cue(page,'remaining-goals')).toBeHidden();
});

test('remaining goals survives ordinary play, opening Goals and reload until a goal is earned', async ({page}) => {
  const fixture = story.replace('- Make E -- E', '- Make H -- H\n- Make J -- J')
    .replace('## Second', '- E + B [preserve] -> Filler\n- Filler + C [preserve] -> H\n- H + D -> J\n## Second');
  await open(page, fixture);
  const next = page.getByRole('button', {name:'Close', exact:true});
  const reminder = cue(page, 'remaining-goals');
  await combine(page, 'A', 'D'); await next.click();
  await combine(page, 'A', 'B'); // The milestone itself earns the C goal.
  await expect(reminder).toBeHidden();
  await next.click();
  await expect(reminder.locator('.tutorial-label')).toHaveText('Complete remaining goals');
  await page.reload();
  await expect(reminder).toBeVisible();
  await tile(page,'E').hover(); await page.mouse.down();
  await expect(reminder.locator('.tutorial-label')).toBeVisible();
  await page.mouse.up();
  await combine(page, 'E', 'B');
  await expect(tile(page,'Filler')).toBeVisible();
  await expect(reminder).toBeVisible();
  await page.getByRole('button', {name:'Read this chapter'}).click();
  await page.getByRole('button', {name:'Close', exact:true}).click();
  await expect(reminder).toBeVisible();
  expect(await reminder.locator('svg').first().evaluate(el => el.getAnimations().length)).toBe(0);
  await combine(page, 'Filler', 'C');
  await expect(tile(page,'H')).toBeVisible();
  await expect(reminder).toBeHidden();
  await page.reload();
  await expect(reminder).toBeHidden();
});

test('a near-level Settlement pair puts the main banner above Earth and the other below Clay', async ({page}) => {
  await page.goto('/index.html?story=stories/settlement/settlement.md');
  for (const name of ['Start','Begin']) await page.getByRole('button', {name,exact:true}).click();
  await combine(page, 'Water', 'Earth');
  await expect(cue(page,'explore')).toBeVisible();

  // Reproduce the side-by-side arrangement, with Clay very slightly higher.
  const layout = await page.addStyleTag({content:`
    [data-item="name:Earth"] {left:65px!important;top:354px!important}
    [data-item="name:Clay"] {left:150px!important;top:350px!important}
    [data-item="name:Fire"] {left:80px!important;top:200px!important}`});
  await tile(page,'Fire').hover(); await page.mouse.down();
  const labels = cue(page,'explore').locator('.tutorial-label');
  const earth = tile(page,'Earth'), clay = tile(page,'Clay');
  await expect(labels).toHaveCount(2);
  const earthName = (await earth.locator('.icon-name').boundingBox())!;
  await expect.poll(async () => {
    const main = (await labels.first().boundingBox())!;
    return main.y + main.height - earthName.y;
  }).toBeCloseTo(0, 0);
  const clayBox = (await clay.boundingBox())!, secondary = (await labels.nth(1).boundingBox())!;
  expect(secondary.y).toBeCloseTo(clayBox.y + clayBox.height + 4, 0);
  expect(secondary.x + secondary.width / 2).toBeCloseTo(clayBox.x + clayBox.width / 2, 0);

  // Give Clay room on the right. With no collision, its tooltip returns above its name.
  await layout.evaluate(style => { style.textContent += '[data-item="name:Clay"] {left:275px!important}'; });
  await expect.poll(async () => {
    const name = (await clay.locator('.icon-name').boundingBox())!, tip = (await labels.nth(1).boundingBox())!;
    return tip.y + tip.height - name.y;
  }).toBeCloseTo(0, 0);
  await page.mouse.up();
});

test('exploration shows every immediate partner together and lets the player inspect a placement-only item', async ({page}) => {
  const fixture = `# Exploring
## Workshop
Make something.
**Goals**
- Make X -- X
- Make Y -- Y
**Hotspots**
- Bench (center 195px, 230px)
**Items**
- Bench
- A
- B
- C
- Tool
- Wheel
- Spoke
- Rim
**Combinations**
- A + B -> C (tutorial)
- C [preserve] + Tool -> X
- C [preserve] + Wheel -> Y
- Spoke + Rim @ Bench -> Z
`;
  await open(page, fixture);
  await combine(page, 'A', 'B');
  const explore = cue(page, 'explore');
  const idle = explore.getByText('Choose a goal. Pick up something that might help.', {exact:true});
  const targets = explore.locator('.tutorial-partner-target');
  await expect(idle).toBeVisible();
  const pickUp = async (name: string) => {
    const box = (await tile(page, name).boundingBox())!;
    await page.mouse.move(box.x + box.width / 2, box.y + box.height / 2);
    await page.mouse.down();
  };
  await pickUp('Spoke');
  await expect(page.locator('[data-hotspot="name:Bench"]')).toHaveClass(/\bpossible\b/);
  await expect(explore.getByText("This one can't combine yet: try another", {exact:true})).toBeVisible();
  await expect(targets).toHaveCount(0);
  await page.mouse.up();
  await expect(idle).toBeVisible();

  await pickUp('C');
  await expect(targets).toHaveCount(2);
  for (const rect of await targets.all()) await expect(rect).toBeVisible();
  for (const partner of ['Tool', 'Wheel']) await expect(tile(page, partner)).toHaveClass(/\bpossible\b/);
  for (const text of ['The outline means you can combine it here', 'or here']) {
    await expect(explore.getByText(text, {exact:true})).toBeVisible();
  }
  const rects = await targets.evaluateAll(nodes => nodes.map(node => node.getBoundingClientRect().top));
  expect(rects[0]).toBeLessThanOrEqual(rects[1]);
  await expect(idle).toHaveCount(0);
  await page.mouse.up();
  await expect(idle).toBeVisible();
  await combine(page, 'C', 'Wheel');
  await expect(tile(page, 'Y')).toBeVisible();
  await expect(explore).toBeHidden();
});

for (const reducedMotion of ['no-preference','reduce'] as const) test(`goals retain their backing and contrast during pickup and dragging (${reducedMotion})`, async ({page}) => {
  await page.emulateMedia({reducedMotion});
  await open(page, story.replace('- Make E -- E\n', '').replace('Keep exploring.', 'Keep exploring.\n**Items**\n- Plain tool')); await combine(page, 'A', 'B');
  await page.getByRole('button', {name: 'Close', exact: true}).click();
  await page.getByRole('button', {name:'Continue story'}).click();
  await page.getByRole('button', {name:'Begin', exact:true}).click();
  await expect(cue(page, 'explore')).toBeVisible();
  await expect(cue(page,'explore').locator('.tutorial-label')).toHaveCSS('animation-name', reducedMotion === 'reduce' ? 'none' : 'tutorial-lift');
  await expect(cue(page,'explore').locator('svg').first()).toHaveCSS('animation-name', 'none');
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
  await expect(cue(page, 'explore')).toBeVisible();
});

test('exploration follows a short opening into the next chapter and suppresses an advanced cue there after reload', async ({page}) => {
  await open(page, story.replace('- Make E -- E\n', '').replace('- Practice\n', '- Practice\n- Practice result\n\n  ---\n\n  An encyclopedia entry.\n\n'));
  await combine(page, 'A', 'B');
  await page.getByRole('button', {name: 'Close', exact: true}).click();
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
  await page.getByRole('button', {name:'Continue story'}).click();
  await page.getByRole('button', {name:'Begin',exact:true}).click();
  await expect(cue(page, 'explore')).toBeVisible();
  await page.reload();
  await expect(cue(page, 'explore')).toBeVisible();
  await firstCombinationInSecond(page);
  await expect(tile(page, 'Practice result').locator('.reading-indicator')).toHaveCount(1);
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
  await page.reload();
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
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
  await page.getByRole('button', {name: 'Close', exact: true}).tap();
  await page.getByRole('button', {name:'Continue story'}).tap();
  await expect(page.locator('.game-surface')).not.toHaveClass(/chapter-sliding/);
  await page.getByRole('button', {name:'Begin',exact:true}).tap();
  const label = cue(page, 'explore').getByText('Choose a goal. Pick up something that might help.', {exact:true});
  await expect(label).toBeVisible();
  await page.emulateMedia({reducedMotion: 'reduce'});
  await expect(label).toBeVisible();
  await expect(page.locator('.tutorial-gesture')).toBeHidden();
  await page.getByRole('button', {name: 'Read this chapter'}).tap();
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
  await context.close();
});

test('keyboard Start uses the reduced-motion drag demonstration', async ({page}) => {
  await page.emulateMedia({reducedMotion:'reduce'});
  await page.route('**/tutorial-one/story.md', route => route.fulfill({contentType:'text/markdown', body:story}));
  await page.goto('/index.html?story=tutorial-one/story.md');
  for (const name of ['Start', 'Begin']) {
    await page.getByRole('button', {name, exact:true}).focus();
    await page.keyboard.press('Enter');
  }
  await expect(cue(page, 'drag')).toBeVisible();
  await expect(cue(page, 'drag').locator('.tutorial-ghost')).toBeHidden();
  await expect(cue(page, 'drag').locator('.tutorial-label')).toBeVisible();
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
  await page.getByRole('button', {name: 'Close', exact: true}).click();
  await expect(page.locator('.save-alert')).toContainText('Tutorial progress could not be saved');
  await expect(cue(page, 'explore')).toBeVisible();
});

test('an eligible later chapter teaches on the latest optional creation with an authored encyclopedia half', async ({page}) => {
  await page.emulateMedia({reducedMotion:'reduce'});
  const text = story.replace('- Make E -- E\n', '') + `
## Third
Keep exploring.
**Goals**
- Make H -- H
**Items**
- Extra
- Reading tool
- Bookmarked item

  ---

  Its encyclopedia entry.

- Second discovery

  ---

  Another encyclopedia entry.

**Combinations**
- F [preserve] + Extra [preserve] -> H
- F [preserve] + Reading tool [preserve] -> Bookmarked item
- Reading tool [preserve] + Bookmarked item [preserve] -> Second discovery
- Second discovery [preserve] + Reading tool [preserve] -> Plain result
`;
  await open(page, text);
  await page.getByRole('button', {name:'Read this chapter'}).click();
  await page.getByRole('button', {name:'Close', exact:true}).click();
  await combine(page, 'A', 'B');
  await page.getByRole('button', {name:'Close', exact:true}).click();
  const advance = async () => {
    await page.getByRole('button', {name:'Continue story'}).click();
    await page.getByRole('button', {name:'Begin', exact:true}).click();
  };
  await advance();
  await firstCombinationInSecond(page);
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
  await combine(page, 'C', 'G');
  await advance();
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
  await combine(page, 'F', 'Reading tool');
  await expect(cue(page, 'encyclopedia')).toBeVisible();
  await expect(tile(page, 'Bookmarked item')).toHaveAttribute('aria-describedby', 'tutorial-instruction');
  await combine(page, 'Reading tool', 'Bookmarked item');
  await expect(tile(page, 'Second discovery')).toHaveAttribute('aria-describedby', 'tutorial-instruction');
  await combine(page, 'Second discovery', 'Reading tool');
  await expect(tile(page, 'Plain result')).toBeVisible();
  await page.reload();
  await expect(tile(page, 'Second discovery')).toHaveAttribute('aria-describedby', 'tutorial-instruction');
  await tile(page, 'Second discovery').dblclick();
  await expect(page.locator('.encyclopedia-reading')).toContainText('Another encyclopedia entry.');
  await page.getByRole('button', {name:'Close', exact:true}).click();
  await expect(page.locator('.tutorial-overlay')).toBeHidden();
});

test('Creation puts the vault command only in the checklist on arrival and restart', async ({page}) => {
  await page.goto('/index.html?story=stories/creation/creation.md');
  const button = (name: string) => page.getByRole('button', {name, exact: true});
  const reading = page.locator('dialog');
  const vault = 'Let there be a vault in the heavens';
  const checkVault = async () => {
    await expect(reading.getByText(vault, {exact: true})).toHaveCount(1);
    await expect(reading.locator('.intro-goals .goal-text').first()).toHaveText(vault);
  };
  await button('Start').click();
  await checkVault();
  await button('Begin').click();
  await button('Read this chapter').click();
  await checkVault();
  await button('Close').click();
  await drag(page, tile(page, 'Earth'), page.locator('[data-hotspot="name:Waters of the deep"]'));
  await expect(tile(page, 'Asteroids')).toBeVisible();
  await page.reload();
  await button('Read this chapter').click();
  await expect(reading).toContainText('In the beginning, the Earth was without form, and void.');
  await checkVault();
  await page.getByRole('button', {name: 'Restart', exact: true}).click();
  await button('Restart chapter').click();
  await checkVault();
});
