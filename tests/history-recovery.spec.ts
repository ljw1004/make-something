import {test,expect,type Page} from '@playwright/test';

const mill=`# Bread
## Workshop
Start grinding.
**Goals**
- Grind -- Flour
**Items**
- Grain
- Stone
- Flour
**Combinations**
- Grain [transform] + Stone [preserve] -> Flour`;
const url='/index.html?story=mill.md';
const saveKey=(page:Page)=>'combination-progress-v2:'+encodeURIComponent(new URL('mill.md',page.url()).href);
const raw=(page:Page)=>page.evaluate(key=>localStorage.getItem(key),saveKey(page));
const button=(page:Page,name:string)=>page.getByRole('button',{name,exact:true});

test('a failed publication does not overwrite the game, and corrected prose keeps real undo',async({page})=>{
  let body=mill;
  await page.addInitScript(()=>Object.defineProperty(navigator,'platform',{value:'Win32'}));
  await page.route('**/mill.md',route=>route.fulfill({body,contentType:'text/markdown'}));
  await page.goto(url);
  await button(page,'Start').click();
  await button(page,'Begin').click();
  await page.locator('[data-item="name:Grain"]').dragTo(page.locator('[data-item="name:Stone"]'));
  await expect(page.locator('[data-item="name:Flour"]')).toBeVisible();
  const before=await raw(page);
  expect(before).toBeTruthy();
  body='Broken download';
  await page.reload();
  await expect(button(page,'Try again')).toBeVisible();
  expect(await raw(page)).toBe(before);
  body=mill.replace('Start grinding.','Grind a handful at a time.');
  await button(page,'Try again').click();
  await expect(page.locator('[data-item="name:Flour"]')).toBeVisible();
  await page.keyboard.press('Control+z');
  await button(page,'Read this chapter').click();
  await expect(page.getByRole('dialog')).toContainText('Grind a handful at a time.');
  await button(page,'Close').click();
  await page.keyboard.press('Control+y');
  await expect(page.locator('[data-item="name:Flour"]')).toBeVisible();
});

test('failed load keeps bytes through cancellation and a failed confirmed replacement',async({page})=>{
  await page.route('**/mill.md',route=>route.fulfill({body:mill,contentType:'text/markdown'}));
  await page.goto(url);
  await button(page,'Start').click();
  await page.evaluate(key=>localStorage.setItem(key,'{broken'),saveKey(page));
  await page.reload();
  await button(page,'Restart story…').click();
  await button(page,'Cancel').click();
  expect(await raw(page)).toBe('{broken');
  await page.evaluate(()=>{Storage.prototype.setItem=()=>{throw new Error('quota');};});
  await button(page,'Restart story…').click();
  await button(page,'Restart story').click();
  await expect(button(page,'Try again')).toBeVisible();
  expect(await raw(page)).toBe('{broken');
  await page.reload();
  await button(page,'Restart story…').click();
  await button(page,'Restart story').click();
  await expect(button(page,'Begin')).toBeVisible();
  expect(JSON.parse((await raw(page))!).version).toBe(1);
});

test('a planner bridge measures the inserted scene while preserving the destination after dismissal',async({page})=>{
  let body=mill+`
## Kitchen
Add water.
**Goals**
- Mix -- Dough
**Items**
- Water
- Dough
**Combinations**
- Flour + Water -> Dough`;
  await page.emulateMedia({reducedMotion:'reduce'});
  await page.route('**/mill.md',route=>route.fulfill({body,contentType:'text/markdown'}));
  await page.goto(url);
  await button(page,'Start').click();
  await button(page,'Begin').click();
  const item=(name:string)=>page.locator(`[data-item="name:${name}"]`);
  await item('Grain').dragTo(item('Stone'));
  await button(page,'Continue story').click();
  await button(page,'Begin').click();
  const water=await item('Water').boundingBox();
  body=body.replace('## Kitchen',`## Preparation
Form a cup.
**Goals**
- Make cup -- Cup
**Items**
- Clay
- Wheel
- Cup
**Combinations**
- Clay + Wheel -> Cup
## Kitchen`);
  await page.reload();
  await expect(item('Water')).toBeInViewport();
  expect(await item('Water').boundingBox()).toEqual(water);
  await expect(page.getByRole('dialog')).toHaveCount(0);
  const saved=JSON.parse((await raw(page))!);
  const {decodeHistory}=await import('../src/web/persistence.ts');
  const visits=decodeHistory(saved.body).past.filter(s=>s.arrival!==undefined);
  expect(visits.map(s=>s.arrival)).toEqual([0,1,2]);
  expect(visits.every(s=>s.divider!==undefined && s.positions?.length)).toBe(true);
  await page.reload();
  await expect(item('Water')).toBeInViewport();
  expect(await item('Water').boundingBox()).toEqual(water);
});
