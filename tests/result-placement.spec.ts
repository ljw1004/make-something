import {test, expect} from '@playwright/test';
import {overlapsHotspot} from '../src/web/hotspot-view.ts';
import {jumpToChapter} from './debug-helpers.ts';

for (const viewport of [{width:390,height:844}, {width:820,height:1180}]) {
  test(`vinegar takes the lower corner beside the juice at ${viewport.width}px`, async ({page}) => {
    await page.setViewportSize(viewport);
    await page.emulateMedia({reducedMotion:'reduce'});
    await page.goto('/index.html?story=stories/cookbook/cookbook.md');
    await jumpToChapter(page, 'Vinegar and salad dressing', true);
    await page.getByRole('button', {name:'Begin', exact:true}).click();

    const item = (name: string) => page.locator(`[data-item="name:${name}"]`);
    const centre = async (name: string) => {
      const box = (await item(name).boundingBox())!;
      return {x:box.x + box.width / 2, y:box.y + box.height / 2};
    };
    const drag = async (name: string, target: {x:number;y:number}) => {
      const from = await centre(name);
      await page.mouse.move(from.x, from.y);
      await page.mouse.down();
      await page.mouse.move(target.x, target.y, {steps:8});
      await page.mouse.up();
    };
    const scale = viewport.width / 390;
    await drag('Vinegar culture', {x:208 * scale, y:157 * scale});
    await drag('Apple juice', {x:226 * scale, y:297 * scale});
    await drag('Cider yeast', await centre('Apple juice'));
    await expect(item('Hard cider')).toBeVisible();
    const culture = (await item('Vinegar culture').boundingBox())!;
    const juice = (await item('Apple juice').boundingBox())!;

    await drag('Hard cider', await centre('Vinegar culture'));
    const vinegar = item('Cider vinegar');
    await expect(vinegar).toBeVisible();
    const result = (await vinegar.boundingBox())!;
    expect(result.x).toBeLessThan(culture.x);
    expect(result.y).toBeGreaterThan(culture.y + culture.height / 2);
    const overlapX = Math.min(result.x + result.width, juice.x + juice.width) - Math.max(result.x, juice.x);
    const overlapY = Math.min(result.y + result.height, juice.y + juice.height) - Math.max(result.y, juice.y);
    expect(overlapX).toBeGreaterThan(0);
    expect(overlapY).toBeGreaterThan(0);
    expect(overlapX * overlapY / (juice.width * juice.height)).toBeLessThan(.05);
    expect(await item('Apple juice').boundingBox()).toEqual(juice);
    await page.reload();
    await expect(vinegar).toBeVisible();
    expect(await vinegar.boundingBox()).toEqual(result);
  });
}

test('a result overlaps its preserved receiver while avoiding another fixed receiving area', async ({page}) => {
    await page.emulateMedia({reducedMotion:'reduce'});
    const manuscript=`# A clear place for the result
## Work
background: ![room](room.svg)
Use the paper at the machine.
**Goals**
- Print -- Result
**Hotspots**
- Whole setup (center 295px, 250px)
  - icon: ![whole setup](setup.svg)
  - hitbox: (center 240px, 240px) (size 100px, 100px)
**Items**
- Whole setup
- Paper
  - icon: ![paper](part.svg) (center 50px, 550px)
- Machine
  - icon: ![machine](part.svg) (center 160px, 150px)
- Result
  - icon: ![result](part.svg)
**Combinations**
- Paper [consume] + Machine [preserve] -> Result`;
    await page.route('**/result-space/story.md', route => route.fulfill({contentType:'text/markdown',body:manuscript}));
    await page.route('**/result-space/*.svg', route => {
      const file=new URL(route.request().url()).pathname.split('/').at(-1);
      const [width,height]=file==='room.svg'?[390,844]:file==='setup.svg'?[800,400]:[320,320];
      return route.fulfill({contentType:'image/svg+xml',body:`<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${height}"><rect width="${width}" height="${height}" fill="${file==='room.svg'?'#efe9da':'#518794'}"/></svg>`});
    });
    await page.goto('/index.html?story=result-space/story.md');
    await page.getByRole('button',{name:'Start',exact:true}).click();
    await page.getByRole('button',{name:'Begin',exact:true}).click();
    const receiver=page.locator('[data-item="name:Machine"]'), before=(await receiver.boundingBox())!;
    const paper=(await page.locator('[data-item="name:Paper"]').boundingBox())!;
    await page.mouse.move(paper.x+paper.width/2,paper.y+paper.height/2);
    await page.mouse.down();
    await page.mouse.move(before.x+before.width/2,before.y+before.height/2,{steps:8});
    await page.mouse.up();
    const result=page.locator('[data-item="name:Result"]');
    await expect(result).toBeVisible();
    const created=(await result.boundingBox())!;
    expect(await receiver.boundingBox()).toEqual(before);
    for(const obstacle of [page.locator('[data-hotspot="name:Whole setup"]')]){
      const box=(await obstacle.boundingBox())!;
      expect(Math.min(created.x+created.width,box.x+box.width)<=Math.max(created.x,box.x)+.1||Math.min(created.y+created.height,box.y+box.height)<=Math.max(created.y,box.y)+.1).toBe(true);
    }
    expect(Math.min(created.x+created.width,before.x+before.width)-Math.max(created.x,before.x)).toBeGreaterThan(0);
    expect(Math.min(created.y+created.height,before.y+before.height)-Math.max(created.y,before.y)).toBeGreaterThan(0);
    await page.reload();
    await expect(result).toBeVisible();
    expect(await result.boundingBox()).toEqual(created);
    expect(await receiver.boundingBox()).toEqual(before);
  });

for (const directive of ['place', 'create'] as const) test(`a transformed result uses the authored ${directive}: point`, async ({page}) => {
  await page.setViewportSize({width:390,height:664});
  await page.emulateMedia({reducedMotion:'reduce'});
  const manuscript=`# Baking
## Work
background: ![page](page.svg)
**Goals**
- Bake -- Bread
**Hotspots**
- Oven (center 280px, 200px)
  - ${directive}: Bread (center 300px, 220px)
**Items**
- Oven
- Dough
  - icon: ![dough](dough.svg) (center 100px, 420px)
- Bread
  - icon: ![bread](bread.svg)
**Combinations**
- Dough [transform] @ Oven -> Bread`;
  await page.route('**/hotspot-result/story.md',r=>r.fulfill({contentType:'text/markdown',body:manuscript}));
  await page.route('**/hotspot-result/*.svg',r=>{
    const file=new URL(r.request().url()).pathname.split('/').at(-1);
    const [w,h]=file==='page.svg'?[390,844]:file==='bread.svg'?[320,240]:[160,160];
    return r.fulfill({contentType:'image/svg+xml',body:`<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}"><rect width="100%" height="100%" fill="${file==='page.svg'?'white':'orange'}"/></svg>`});
  });
  await page.goto('/index.html?story=hotspot-result/story.md');
  await page.getByRole('button',{name:'Start',exact:true}).click();
  const oven=page.locator('[data-hotspot="name:Oven"]'), target=(await oven.boundingBox())!;
  await page.locator('[data-item="name:Dough"]').dragTo(oven);
  const result=page.locator('[data-item="name:Bread"]');
  await expect(result).toBeVisible();
  await expect(page.locator('[data-item="name:Dough"]')).toHaveCount(0);
  const bounds=(await result.boundingBox())!;
  expect(bounds.x+bounds.width/2).toBeCloseTo(target.x+target.width/2+20,1);
  expect(bounds.y+bounds.height/2).toBeCloseTo(target.y+target.height/2+20,1);
  expect(await oven.boundingBox()).toEqual(target);
  await expect(page.getByRole('dialog')).toHaveCount(0);
  await page.reload();await expect(result).toBeVisible();expect(await result.boundingBox()).toEqual(bounds);
});

test.describe('Cookbook on a notched phone', () => {
  test.use({viewport:{width:390,height:844}, reducedMotion:'reduce'});

  test.beforeEach(async ({page}) => {
    const session = await page.context().newCDPSession(page);
    await session.send('Emulation.setSafeAreaInsetsOverride', {insets:{top:47,bottom:34}});
    await page.goto('/index.html?story=stories/cookbook/cookbook.md');
  });

  test('the hob keeps apples through rejected drops and still makes compote', async ({page}) => {
    await jumpToChapter(page, 'Herb toast and apple compote', true);
    await page.getByRole('button', {name:'Begin',exact:true}).click();
    const item = (name:string) => page.locator(`[data-item="name:${name}"]`);
    const hob = page.locator('[data-hotspot="id:orchard-stove-orchard-lunch"]');
    const apples = item('Apples');
    await apples.dragTo(hob);
    const waiting = (await apples.boundingBox())!;
    const station = (await hob.boundingBox())!;
    expect(overlapsHotspot(waiting, station)).toBe(true);
    for (const name of ['Butter', 'Yoghurt', 'Herbs']) {
      const ingredient = item(name);
      const start = (await ingredient.boundingBox())!;
      await ingredient.dragTo(apples);
      const end = (await ingredient.boundingBox())!;
      const x = waiting.x + (waiting.width - end.width) / 2, y = waiting.y + (waiting.height - end.height) / 2;
      const radius = (p: {x:number; y:number}) => Math.hypot(p.x + end.width/2 - 195, p.y + end.height/2 - 422);
      expect(radius(end), name).toBeLessThanOrEqual(Math.max(radius(start), radius({x,y})) + .1);
      const back = Math.atan2(start.y - y, start.x - x);
      const slide = Math.atan2(end.y - y, end.x - x);
      expect(Math.cos(slide - back), name).toBeGreaterThanOrEqual(Math.SQRT1_2 - .01);
      expect(overlapsHotspot(end, station), name).toBe(false);
      expect(end.y, name).toBeLessThanOrEqual(station.y + station.height + 5.1);
      expect(await apples.boundingBox()).toEqual(waiting);
    }
    await item('Apple juice').dragTo(apples);
    await expect(item('Apple compote')).toBeVisible();
  });

  test('porridge settles below the flatbread left in the cooker', async ({page}) => {
    await jumpToChapter(page, 'Breakfast', true);
    await page.getByRole('button', {name:'Begin',exact:true}).click();
    const item = (name:string) => page.locator(`[data-item="name:${name}"]`);
    const stove = page.locator('[data-hotspot="name:Cookstove"]');
    await item('Grain').dragTo(item('Millstone'));
    await item('Flour').dragTo(item('Water'));
    await item('Dough').dragTo(stove);
    const flatbread = (await item('Flatbread').boundingBox())!;
    await item('Grain').dragTo(item('Water'));
    await item('Soaked grain').dragTo(stove, {targetPosition:{x:15,y:45}});

    const porridge = item('Porridge');
    await expect(porridge).toBeVisible();
    expect((await porridge.boundingBox())!.y).toBeGreaterThanOrEqual(flatbread.y + flatbread.height - 1);
    expect((await porridge.locator('.icon-name').boundingBox())!.y).toBeGreaterThanOrEqual(47);
    expect(await item('Flatbread').boundingBox()).toEqual(flatbread);
  });

  for (const display of ['native insets', 'iPhone preview'] as const) test(`butter clears the bread oven with ${display}`, async ({page}) => {
    if (display === 'iPhone preview') {
      const session = await page.context().newCDPSession(page);
      await session.send('Emulation.setSafeAreaInsetsOverride', {insets:{}});
      await page.evaluate(() => localStorage.setItem('make-something-device-preview-v1', 'iphone'));
      await page.reload();
      await expect(page.locator('html')).toHaveAttribute('data-device-preview', 'iphone');
      expect(await page.locator('#app').evaluate(el => getComputedStyle(el).getPropertyValue('--safe-top').trim())).toBe('47px');
    }
    await jumpToChapter(page, 'Dairy', true);
    await page.getByRole('button', {name:'Begin',exact:true}).click();
    const item = (name:string) => page.locator(`[data-item="name:${name}"]`);
    const station = (name:string) => page.locator(`[data-hotspot="name:${name}"]`);
    await item('Cream').dragTo(station('Butter churn'));
    const churn = (await station('Butter churn').boundingBox())!;
    const butter = (await item('Butter').boundingBox())!;
    expect(butter.y + butter.height / 2).toBeCloseTo(churn.y + churn.height / 2, 0);
    await item('Cream').dragTo(item('Whisk'));
    await item('Yoghurt starter').dragTo(station('Warm shelf'));
    await item('Milk').dragTo(item('Yoghurt starter'));
    await page.getByRole('button', {name:'Continue story'}).click();
    await page.getByRole('button', {name:'Begin',exact:true}).click();

    await item('Butter').hover();
    const badge = (await item('Butter').locator('.icon-name').boundingBox())!;
    expect(badge.y).toBeGreaterThanOrEqual(47);
    const oven = (await page.locator('[data-hotspot="id:bakehouse-oven-bread"]').boundingBox())!;
    expect(badge.y).toBeGreaterThanOrEqual(oven.y + oven.height - 1);
  });
});
