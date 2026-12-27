import {test,expect} from '@playwright/test';
import {readFileSync} from 'node:fs';
import {parseStory} from '../src/story/parser.ts';
import {jumpToChapter, openDebugPanel} from './debug-helpers.ts';
const chapter = (story: string, index: number) => parseStory(readFileSync(`stories/${story}/${story}.md`, 'utf8')).chapters[index].name;
async function openMars(page:import('@playwright/test').Page){await page.goto('/#mars');await page.getByRole('button',{name:'Start',exact:true}).click();await page.getByRole('button',{name:'Begin',exact:true}).click();}
test('real pointer combination transforms a fixed target, survives reload and resets without instructions',async({page})=>{
  await openMars(page);const patch=page.locator('[data-item="id:pressure-patch"]'),habitat=page.locator('[data-hotspot="id:deflated-habitat"]');const a=(await patch.boundingBox())!,b=(await habitat.boundingBox())!;
  await page.mouse.move(a.x+a.width/2,a.y+a.height/2);await page.mouse.down();await expect(habitat).toHaveClass(/possible/);await page.mouse.move(b.x+b.width/2,b.y+b.height/2,{steps:6});await expect(habitat).toHaveClass(/will-create/);await page.mouse.up();await expect(page.locator('[data-hotspot="id:patched-habitat"]')).toHaveCount(1);
  await expect(patch).toHaveCount(0);await expect(page.locator('[data-item="id:rock"]')).toHaveCount(1);
  await expect(page.locator('dialog.wonder')).toBeVisible();
  await expect(page.locator('[data-hotspot="id:patched-habitat"]')).toBeVisible();
  await expect(page.locator('.wonder-flight, dialog.wonder .icon-stack, dialog.wonder .reading-footer')).toHaveCount(0);
  await page.reload();await expect(page.locator('[data-hotspot="id:patched-habitat"]')).toHaveCount(1);
  await page.getByRole('button',{name:'Close',exact:true}).click();
  await expect(page.locator('.objective-line')).toContainText(['Stabilise the habitat','Stabilise the lander']);
  await page.getByRole('button',{name:'Read this chapter'}).click();await page.getByRole('button', {name: 'Restart', exact: true}).click();
  await page.getByRole('button',{name:'Restart chapter'}).click();await expect(page.getByRole('button',{name:'Begin',exact:true})).toBeVisible();await expect(page.locator('dialog button')).toHaveCount(1);await expect(page.getByText('How to play',{exact:true})).toHaveCount(0);await expect(patch).toHaveCount(1);await expect(habitat).toHaveCount(1);await expect(page.locator('[data-hotspot="id:patched-habitat"]')).toHaveCount(0);
});
test('touch dragging moves a card while empty-space touch scrolls the story',async({browser})=>{
  const context=await browser.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true});const page=await context.newPage();await openMars(page);
  await jumpToChapter(page,chapter('mars',1),true);await page.getByRole('button',{name:'Begin',exact:true}).tap();
  const cdp=await context.newCDPSession(page),card=page.locator('.chapter-panel').last().locator('.thing').first(),box=(await card.boundingBox())!;
  const start={x:box.x+20,y:box.y+20};await cdp.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[start]});await cdp.send('Input.dispatchTouchEvent',{type:'touchMove',touchPoints:[{x:250,y:710}]});await cdp.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});
  const after=(await card.boundingBox())!;expect(Math.abs(after.y-box.y)).toBeGreaterThan(50);
  const empty={x:20,y:100};
  expect(await page.evaluate(p=>document.elementFromPoint(p.x,p.y)?.closest('.viewport') !== document.querySelector('.viewport') || !!document.elementFromPoint(p.x,p.y)?.closest('[data-item],[data-hotspot]'),empty)).toBe(false);
  const before=await page.locator('.viewport').evaluate(el=>el.scrollLeft);await cdp.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[empty]});for(let x=40;x<=340;x+=20){await cdp.send('Input.dispatchTouchEvent',{type:'touchMove',touchPoints:[{x,y:empty.y}]});await page.waitForTimeout(16);}await cdp.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});await expect.poll(()=>page.locator('.viewport').evaluate(el=>el.scrollLeft)).toBeLessThan(before);
  await context.close();
});
test('text cards follow the pickup point then fit their full rectangle at every board edge',async({page})=>{
  await page.route('**/text-edge-fixture/story.md',route=>route.fulfill({contentType:'text/markdown',body:`# Card edges
## Workshop
Fit the cabinet.
**Goals**
- Finish the cabinet -- Tall wooden cabinet[Panel,Shelf]
**Items**
- Tall wooden cabinet (compound)
  - unnamed slot: accepts Panel
  - unnamed slot: accepts Shelf
- Panel
- Shelf
`}));
  await page.goto('/index.html?story=text-edge-fixture/story.md');
  await page.getByRole('button',{name:'Start',exact:true}).click();
  await page.getByRole('button',{name:'Begin',exact:true}).click();
  const card=page.locator('[data-item="name:Tall wooden cabinet"]');
  for(const width of [390,320]){
    await page.setViewportSize({width,height:844});
    await expect(card).toHaveClass(/text-thing/);
    await expect.poll(async()=>(await page.locator('.chapter-panel').boundingBox())!.width).toBeCloseTo(width,1);
    const board=(await page.locator('.chapter-panel').boundingBox())!,short=(await page.locator('[data-item="name:Panel"]').boundingBox())!;
    expect((await card.boundingBox())!.height).toBeGreaterThan(short.height+30);
    for(const edge of ['right','left','bottom','top']){
      const before=(await card.boundingBox())!;
      const x=edge==='right'?width-1:edge==='left'?1:width/2;
      const y=edge==='bottom'?board.y+board.height-1:edge==='top'?board.y+1:450;
      await page.mouse.move(before.x+5,before.y+7);await page.mouse.down();
      await page.mouse.move(x,y,{steps:6});
      const preview=(await card.boundingBox())!;
      // WebKit can round the pointer's fractional pickup coordinates.
      expect(Math.abs(preview.x-(x-5))).toBeLessThan(1);expect(Math.abs(preview.y-(y-7))).toBeLessThan(1);
      await page.mouse.up();
      const placed=(await card.boundingBox())!;
      const boundary=edge==='right'?placed.x+placed.width:edge==='left'?placed.x:edge==='bottom'?placed.y+placed.height:placed.y;
      const expected=edge==='right'?width:edge==='left'?0:edge==='bottom'?board.y+board.height:board.y;
      expect(Math.abs(boundary-expected)).toBeLessThan(1);
      await page.reload();await expect(card).toBeVisible();expect(await card.boundingBox()).toEqual(placed);
    }
  }
});
test('generated checkpoint has authored hit targets and loaded assets at phone width',async({page})=>{
  await page.setViewportSize({width:320,height:740});await openMars(page);
  await openDebugPanel(page);
  await expect(page.getByRole('dialog',{name:'Jump to chapter'})).toBeVisible();
  await expect(page.locator('.story-editor')).toHaveCount(0);
  await expect(page.locator('.mobile-debug-chapters [aria-current]')).toHaveText(`1. ${chapter('mars',0)}`);
  const choices=await page.locator('.mobile-debug-chapters button').count();
  await expect(page.locator('.mobile-debug button')).toHaveCount(choices+1);
  await page.getByRole('button',{name:'Close debug panel'}).click();
  await expect(page.locator('.chapter-panel')).toHaveCount(1);
  await jumpToChapter(page,'Fire',true);await page.getByRole('button',{name:'Begin',exact:true}).click();await expect(page.getByText('Generated checkpoint',{exact:true})).toHaveCount(0);
  await expect.poll(()=>page.locator('.scene-art').evaluateAll(images=>images.every(i=>(i as HTMLImageElement).complete&&(i as HTMLImageElement).naturalWidth>0))).toBe(true);
  expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBe(true);
  const cards=page.locator('.chapter-panel').last().locator('.thing');
  await expect(page.locator('.chapter-panel').last().locator('[data-item="id:reflector-petals"]')).toBeVisible();
  // Artwork and its receiving rectangle scale together, including small icons.
  expect(await cards.evaluateAll(els=>els.every(el=>{
    const box=el.getBoundingClientRect(),x=box.x+box.width/2,y=box.y+box.height/2;
    return el.scrollWidth<=el.clientWidth&&[[-.4,0],[.4,0],[0,-.4],[0,.4]].every(([dx,dy])=>document.elementFromPoint(x+dx*box.width,y+dy*box.height)?.closest('[data-item]')===el);
  }))).toBe(true);
});

test('Goals offers both restarts at chapter entry and dismisses the choices on outside interaction',async({page})=>{
  await openMars(page);
  const button = (name: string) => page.getByRole('button', {name, exact:true});
  const restart = button('Restart'), chapterChoice = button('Restart chapter'), story = button('Restart story...');
  await button('Read this chapter').click();
  await restart.click();
  const paper = page.locator('.chapter-popup');
  const choices = page.getByRole('group', {name:'Restart options'});
  await expect(choices).toHaveCSS('background-color', 'rgb(21, 21, 21)');
  await expect(chapterChoice).toHaveCSS('color', 'rgb(255, 255, 255)');
  await expect(chapterChoice).toBeEnabled();
  await expect(story).toBeEnabled();
  await page.keyboard.press('Escape');
  await expect(restart).toBeFocused();
  await expect(chapterChoice).toBeHidden();
  await restart.click();
  await page.locator('.game-dialog-backdrop').click({position:{x:4,y:4}});
  await expect(restart).toBeVisible();
  await expect(story).toBeHidden();
  await restart.click();
  await chapterChoice.click();
  await button('Begin').click();
  await jumpToChapter(page,chapter('mars',1),true);
  await button('Begin').click();
  await button('Read this chapter').click();
  await restart.click();
  const prose = paper.locator('.reading-text');
  await prose.click({position:{x:(await prose.boundingBox())!.width - 5,y:5}});
  await expect(story).toBeHidden();
  await restart.click();
  await story.click();
  await expect(page.getByText('You’ll lose all your progress in this story.')).toBeVisible();
  await expect(button('Restart story')).toHaveCSS('color', 'rgb(255, 255, 255)');
  await button('Cancel').click();
  await expect(restart).toBeVisible();
});

test('a card covering centered goals keeps native pointer precedence',async({page})=>{
  await openMars(page);
  const card=page.locator('[data-item="id:pressure-patch"]'),goals=page.getByRole('button',{name:'Read this chapter'});
  const initial=(await card.boundingBox())!,dock=(await goals.boundingBox())!;
  await page.mouse.move(initial.x+initial.width/2,initial.y+initial.height/2);await page.mouse.down();await page.mouse.move(dock.x+dock.width/2,dock.y+dock.height/2,{steps:6});await page.mouse.up();
  const overlap=(await card.boundingBox())!;
  await page.mouse.move(overlap.x+overlap.width/2,overlap.y+overlap.height/2);await page.mouse.down();await page.mouse.move(60,650,{steps:6});await page.mouse.up();
  expect((await card.boundingBox())!.y).toBeLessThan(overlap.y-100);await expect(page.locator('dialog')).toHaveCount(0);
  await page.reload();
  await goals.click();await expect(page.getByRole('button',{name:'Restart',exact:true})).toBeVisible();
  await expect(page.getByRole('button',{name:'Restart chapter'})).toHaveCount(0);
});

test('holding a described item does not read or obstruct a later drag; double-click still reads',async({page})=>{
  await page.route('**/reading-hold/story.md', route => route.fulfill({contentType:'text/markdown', body:`# Reading
## Garden
Read about the things in the garden.
**Items**
- Plant

  A plant can be read about.

- Spade
**Goals**
- Dig -- Bed
**Combinations**
- Plant [preserve] + Spade [preserve] -> Bed
`}));
  await page.goto('/index.html?story=reading-hold/story.md');
  await page.getByRole('button',{name:'Start',exact:true}).click();
  await page.getByRole('button',{name:'Begin',exact:true}).click();
  const plant=page.locator('[data-item="name:Plant"]'),box=(await plant.boundingBox())!;
  await page.mouse.move(box.x+20,box.y+20);await page.mouse.down();await page.waitForTimeout(650);
  await expect(page.locator('dialog')).toHaveCount(0);
  await page.mouse.move(75,580,{steps:5});await page.mouse.up();
  await expect(page.locator('dialog')).toHaveCount(0);
  expect(Math.abs((await plant.boundingBox())!.y-box.y)).toBeGreaterThan(30);
  await page.waitForTimeout(450);await plant.dblclick();
  await expect(page.locator('dialog')).toBeVisible();
  await page.getByRole('button',{name:'Close',exact:true}).click();await expect(page.locator('dialog')).toHaveCount(0);
});
test('first-release partner highlights linger after the pointer leaves the card',async({page})=>{
  await openMars(page);const patch=page.locator('[data-item="id:pressure-patch"]'),habitat=page.locator('[data-hotspot="id:deflated-habitat"]');
  await patch.click();await page.mouse.move(5,600);await expect(habitat).toHaveClass(/possible/);
  await page.waitForTimeout(450);await expect(habitat).not.toHaveClass(/possible/);
});
