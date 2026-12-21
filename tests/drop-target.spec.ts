import {test, expect, type Page, type Locator} from '@playwright/test';
import {jumpToChapter} from './debug-helpers.ts';

async function openFixture(page:Page,icons=true,station=false,circular=false) {
  const text=`# Drop workshop
## Work
background: ![room](room.svg)
Arrange and combine.
**Goals**
- Make X -- X
${station?'**Hotspots**\n- Oven (rebuff bad drops) (center 546px, 1012.8px)\n  - icon: ![Oven](station.svg)'+(circular?' (circular)':''):''}
**Items**
${['A','B','C','Blocker'].map((name,i)=>`- ${name}${icons?`\n  - icon: ![${name}](tile.svg) (center ${(15+i*22)*7.8}px, 337.6px)`:''}`).join('\n')}
- X
- Y
**Combinations**
${station?'- A [transform] @ Oven -> X':'- A [transform] + B [preserve] -> X\n- A [transform] + C [preserve] -> Y'}
`;
  await page.route('**/drop-fixture/story.md',route=>route.fulfill({contentType:'text/markdown',body:text}));
  await page.route('**/drop-fixture/*.svg',route=>{
    const size=route.request().url().endsWith('station.svg')?320:224;
    const room=route.request().url().endsWith('room.svg');
    return route.fulfill({contentType:'image/svg+xml',body:`<svg xmlns="http://www.w3.org/2000/svg" width="${room?780:size}" height="${room?1688:size}"><rect width="100%" height="100%" fill="#c3ab81"/></svg>`});
  });
  await page.emulateMedia({reducedMotion:'reduce'});
  await page.goto('/index.html?story=drop-fixture/story.md');
  await page.getByRole('button',{name:'Start',exact:true}).click();
  await page.getByRole('button',{name:'Begin',exact:true}).click();
}
const item=(page:Page,name:string)=>page.locator(`[data-item="name:${name}"]`);

test('an oversized sheet targets its held position before fitting back inside the page',async({page})=>{
  const text=`# Paper
## Fold
background: ![page](room.svg)
**Goals**
- Fold -- Folded
**Hotspots**
- Fold (center 170px, 300px)
**Items**
- Paper
  - icon: ![paper](paper.svg) (center 390px, 900px)
- Fold
- Folded
**Combinations**
- Paper [transform] @ Fold -> Folded
`;
  await page.route('**/paper-edge/story.md',r=>r.fulfill({contentType:'text/markdown',body:text}));
  await page.route('**/paper-edge/*.svg',r=>{
    const paper=r.request().url().endsWith('paper.svg');
    return r.fulfill({contentType:'image/svg+xml',body:`<svg xmlns="http://www.w3.org/2000/svg" width="${paper?800:780}" height="${paper?800:1688}"><rect width="100%" height="100%" fill="${paper?'orange':'white'}"/></svg>`});
  });
  await page.goto('/index.html?story=paper-edge/story.md');
  await page.getByRole('button',{name:'Start',exact:true}).click();
  const paper=item(page,'Paper'),fold=page.locator('[data-hotspot="name:Fold"]');
  // Every edge keeps the same finger-to-paper offset while held, without
  // extending the page's scroll range. Only release fits the whole sheet.
  for(const [x,y] of [[1,500],[389,500],[250,1],[250,843]]){
    const before=(await paper.boundingBox())!;
    await page.mouse.move(before.x+100,before.y+100);await page.mouse.down();
    await page.mouse.move(x,y);
    const held=(await paper.boundingBox())!;
    expect(held.x).toBeCloseTo(x-100,1);expect(held.y).toBeCloseTo(y-100,1);
    expect(await page.locator('.viewport').evaluate(el=>el.scrollWidth)).toBe(390);
    await page.mouse.up();
    const released=(await paper.boundingBox())!;
    expect(released.x).toBeCloseTo(Math.max(0,Math.min(190,x-100)),1);
    expect(released.y).toBeCloseTo(Math.max(0,Math.min(644,y-100)),1);
    await page.reload();expect(await paper.boundingBox()).toEqual(released);
  }
  const source=(await paper.boundingBox())!,target=(await fold.boundingBox())!;
  await page.mouse.move(source.x+source.width/2,source.y+source.height/2);await page.mouse.down();
  const y=target.y+target.height/2;
  await page.mouse.move(1,y);
  expect((await paper.boundingBox())!.x).toBeCloseTo(-99,1);
  await expect(fold).not.toHaveClass(/will-create/);
  await page.mouse.up();
  await expect(item(page,'Folded')).toHaveCount(0);
  expect((await paper.boundingBox())!.x).toBeCloseTo(0,1);
  // A genuine drop still works while part of the sheet hangs off the page.
  const settled=(await paper.boundingBox())!;
  await page.mouse.move(settled.x+100,settled.y+100);await page.mouse.down();
  await page.mouse.move(target.x+target.width/2,y);
  expect((await paper.boundingBox())!.x).toBeLessThan(0);
  await expect(fold).toHaveClass(/will-create/);
  await page.mouse.up();await expect(item(page,'Folded')).toBeVisible();
});

async function pickup(page:Page,tile:Locator) {
  const box=(await tile.boundingBox())!;
  await page.mouse.move(box.x+7,box.y+11);await page.mouse.down();
}
async function place(page:Page,tile:Locator,x:number,y:number) {
  await pickup(page,tile);await page.mouse.move(x+7,y+11);await page.mouse.up();
}

for(const icons of [false,true])for(const mode of ['overlap','cursor','stacking'] as const)test(`${icons?'icon':'text'} drops choose by compatibility, cursor and stacking (${mode})`,async({page})=>{
  await openFixture(page,icons);
  const a=item(page,'A'),b=item(page,'B'),c=item(page,'C'),blocker=item(page,'Blocker');
  await place(page,a,20,270);
  await place(page,b,100,400);
  // Build a stable stack. Keep each pair below the slip threshold.
  const {width,height}=(await b.boundingBox())!;
  await place(page,c,100+.75*width,400);
  await place(page,blocker,100+.5*width,400-.75*height);
  // Aim just above both, inside B only, or inside both. The frontmost
  // incompatible blocker is under the cursor in all three cases.
  const x=100+(mode==='cursor' ? .65 : .85)*width, y=mode==='overlap'?399:408;
  expect(await page.evaluate(({x,y})=>document.elementFromPoint(x,y)?.closest<HTMLElement>('[data-item]')?.dataset.item,{x,y})).toBe('name:Blocker');
  await pickup(page,a);await page.mouse.move(x,y);
  const winner=mode==='cursor'?b:c,other=mode==='cursor'?c:b;
  await expect(winner).toHaveClass(/will-create/);await expect(other).not.toHaveClass(/will-create/);
  await expect(blocker).not.toHaveClass(/will-create/);
  await page.mouse.up();
  await expect(item(page,mode==='cursor'?'X':'Y')).toBeVisible();
  await expect(item(page,mode==='cursor'?'Y':'X')).toHaveCount(0);
});

for(const icons of [false,true])for(const region of ['point','horizontal','vertical'] as const)test(`${icons?'icon':'text'} ${region} targeting ignores outer-edge overlap and matches release`,async({page})=>{
  await openFixture(page,icons);
  const a=item(page,'A'),b=item(page,'B');
  await place(page,a,20,650);await place(page,b,160,400);
  const source=(await a.boundingBox())!,target=(await b.boundingBox())!;
  const grab={x:region==='horizontal'?7:source.width/2,y:region==='vertical'?7:source.height/2};
  const centreOffset={x:source.width/2-grab.x,y:source.height/2-grab.y};
  const miss=region==='vertical'
    ? {x:target.x+target.width/2,y:target.y-centreOffset.y-5}
    : {x:target.x-centreOffset.x-5,y:target.y+target.height/2};
  const hit=region==='vertical'?{x:miss.x,y:miss.y+10}:{x:miss.x+10,y:miss.y};
  const pick=async()=>{
    const box=(await a.boundingBox())!;
    await page.mouse.move(box.x+grab.x,box.y+grab.y);await page.mouse.down();
  };
  await pick();await page.mouse.move(miss.x,miss.y);
  await expect(b).not.toHaveClass(/will-create/);
  const preview=(await a.boundingBox())!;
  expect(preview.x+preview.width).toBeGreaterThan(target.x);
  expect(preview.y+preview.height).toBeGreaterThan(target.y);
  await page.mouse.up();
  await expect(item(page,'X')).toHaveCount(0);
  // This misses the recipe but covers enough of the drawing to slide.
  const settled=(await a.boundingBox())!;
  expect(Math.hypot(settled.x-preview.x,settled.y-preview.y)).toBeGreaterThan(5);
  expect(await b.boundingBox()).toEqual(target);
  await pick();await page.mouse.move(hit.x,hit.y);
  await expect(b).toHaveClass(/will-create/);
  await page.mouse.up();await expect(item(page,'X')).toBeVisible();
});

for(const circular of [false,true])test(`station overlap respects its ${circular?'circle':'rectangle'} and matches release`,async({page})=>{
  await openFixture(page,true,true,circular);
  const a=item(page,'A'),oven=page.locator('[data-hotspot="name:Oven"]');
  const target=(await oven.boundingBox())!,source=(await a.boundingBox())!;
  // The cursor-to-centre rectangle reaches only 4px into the bounding corner.
  await page.mouse.move(source.x+source.width-7,source.y+source.height-11);await page.mouse.down();
  await page.mouse.move(target.x+4,target.y+4);
  if(circular)await expect(oven).not.toHaveClass(/will-create/);else await expect(oven).toHaveClass(/will-create/);
  const preview=await a.boundingBox();await page.mouse.up();
  if(circular){
    expect(await a.boundingBox()).toEqual(preview);await expect(item(page,'X')).toHaveCount(0);
    await pickup(page,a);await page.mouse.move(target.x-source.width/2+12,target.y+target.height/2);
    await expect(oven).toHaveClass(/will-create/);await page.mouse.up();
  }
  await expect(item(page,'X')).toBeVisible();
});

test('a rejected hotspot drop slides toward pickup and stops just outside the station', async ({page}) => {
  await openFixture(page, true, true);
  const piece = item(page, 'Blocker');
  const oven = (await page.locator('[data-hotspot]').boundingBox())!;
  await place(page, piece, 60, oven.y + 8);
  await page.emulateMedia({reducedMotion:'no-preference'});
  await piece.evaluate(el => window.addEventListener('pointerup', () => {
    el.getAnimations().find(a => a.id === 'drop-slip')?.pause();
  }, {once:true}));
  await place(page, piece, oven.x + 5, oven.y + 8);
  const motion = await piece.evaluate(el => {
    const animation = el.getAnimations().find(a => a.id === 'drop-slip')!;
    const duration = Number(animation.effect!.getTiming().duration);
    animation.currentTime = 0;
    const start = el.getBoundingClientRect();
    animation.finish();
    return {duration, x:start.x, y:start.y};
  });
  expect(motion.duration).toBe(180);
  expect(motion.x).toBeCloseTo(oven.x + 5, 1);
  expect(motion.y).toBeCloseTo(oven.y + 8, 1);
  const end = (await piece.boundingBox())!;
  expect(end.x + end.width).toBeCloseTo(oven.x - 5, 1);
  expect(end.y).toBeCloseTo(motion.y, 1);
});

for (const station of [false, true]) test(`a slide exposing a ${station ? 'hotspot' : 'piece'} waits for mouse input before highlighting it`, async ({page}) => {
  await openFixture(page, true, station);
  if (!station) await page.emulateMedia({reducedMotion:'no-preference'});
  const blocker = item(page,'Blocker'), target = station ? page.locator('[data-hotspot]') : item(page,'B');
  if (!station) await place(page, target, 280, 410);
  const source = (await blocker.boundingBox())!, receiver = (await target.boundingBox())!;
  // Grab near the bottom so a short item slide also uncovers the cursor.
  const x = receiver.x + receiver.width / 2, y = receiver.y + receiver.height / 2 + source.height / 2 - 5;
  await page.mouse.move(source.x + source.width / 2, source.y + source.height - 5);
  await page.mouse.down();
  await page.mouse.move(x, y, {steps:4});
  await page.mouse.up();
  await page.waitForTimeout(160); // After the slide, during the released piece's feedback.
  expect(await target.evaluate((el,{x,y}) => el.contains(document.elementFromPoint(x,y)), {x,y})).toBe(true);
  expect(await target.locator('.icon-name').isVisible()).toBe(false);
  if (!station) await page.mouse.move(x + 1, y);
  await page.waitForTimeout(300); // Expiring that feedback must not trigger hover either.
  await expect(target).not.toHaveClass(/pressed/);
  await expect(target.locator('.icon-name')).toBeHidden();
  await expect(item(page,'A')).not.toHaveClass(/possible/);
  if (!station) {
    await page.mouse.move(x + 2, y);
    await expect(target.locator('.icon-name')).toBeVisible();
    await expect(item(page,'A')).not.toHaveClass(/possible/);
  }
  await page.mouse.down();
  await expect(target).toHaveClass(/pressed/);
  if (station) await expect(item(page,'A')).not.toHaveClass(/possible/);
  else await expect(item(page,'A')).toHaveClass(/possible/);
  await page.mouse.up();
});

test('hovering another item replaces release feedback immediately and survives its former deadline',async({page})=>{
  await page.clock.install();await openFixture(page);
  const a=item(page,'A'),b=item(page,'B'),c=item(page,'C');
  await a.click();
  await expect(b).toHaveClass(/possible/);
  await b.hover();
  expect(await b.evaluate(el=>el.classList.contains('pressed'))).toBe(true);
  expect(await page.locator('.possible').count()).toBe(0);
  await page.clock.runFor(450);
  await expect(b).toHaveClass(/pressed/);await expect(a).not.toHaveClass(/possible/);
  await c.hover();await expect(c).toHaveClass(/pressed/);
});

test('rapid releases use their final coordinates, retain capture through tile updates, and save the drop',async({page})=>{
  await openFixture(page);
  const blocker=item(page,'Blocker'),cdp=await page.context().newCDPSession(page);
  for(const move of [false,true]){
    const before=(await blocker.boundingBox())!,start={x:before.x+7,y:before.y+11};
    await cdp.send('Input.dispatchMouseEvent',{type:'mousePressed',...start,button:'left',buttons:1,clickCount:1});
    if(move){
      await cdp.send('Input.dispatchMouseEvent',{type:'mouseMoved',x:100,y:450,button:'left',buttons:1});
      // Reconciliation can move a tile within its panel. Capture belongs to the stable app.
      await blocker.evaluate(el=>el.parentElement!.prepend(el));
    }
    // Neither the prior paint nor an intermediate move is authoritative at release.
    const destination={x:move?260:180,y:move?610:500};
    await cdp.send('Input.dispatchMouseEvent',{type:'mouseReleased',...destination,button:'left',buttons:0,clickCount:1});
    const after=(await blocker.boundingBox())!;
    expect(after.x).toBeCloseTo(destination.x-7,1);expect(after.y).toBeCloseTo(destination.y-11,1);
    await page.reload();await expect(blocker).toBeVisible();expect(await blocker.boundingBox()).toEqual(after);
  }
});

test('a mouse release still drops after capture ends before pointerup',async({page})=>{
  await openFixture(page);
  const blocker=item(page,'Blocker'),cdp=await page.context().newCDPSession(page);
  const before=(await blocker.boundingBox())!;
  await page.evaluate(()=>window.dragTrace!.start());
  await cdp.send('Input.dispatchMouseEvent',{type:'mousePressed',x:before.x+7,y:before.y+11,button:'left',buttons:1,clickCount:1});
  await cdp.send('Input.dispatchMouseEvent',{type:'mouseMoved',x:120,y:550,button:'left',buttons:1});
  // The reported Chrome sequence: capture ends on a move with no buttons,
  // then pointerup arrives. This must not discard the active drag.
  await cdp.send('Input.dispatchMouseEvent',{type:'mouseMoved',x:180,y:650,button:'none',buttons:0});
  await cdp.send('Input.dispatchMouseEvent',{type:'mouseReleased',x:210,y:660,button:'left',buttons:0,clickCount:1});
  const trace=await page.evaluate(()=>JSON.parse(window.dragTrace!.stop()));
  const kinds=trace.entries.map((entry:{type:string})=>entry.type);
  expect(kinds.indexOf('event:lostpointercapture')).toBeGreaterThan(kinds.indexOf('drag:recognized'));
  expect(kinds.indexOf('event:lostpointercapture')).toBeLessThan(kinds.indexOf('event:pointerup'));
  expect(trace.entries.filter((entry:{type:string})=>entry.type==='commit:applied')).toHaveLength(1);
  const after=(await blocker.boundingBox())!;
  expect(after.x).toBeCloseTo(203,1);expect(after.y).toBeCloseTo(649,1);
  await expect(blocker).not.toHaveClass(/dragging/);
  await page.reload();await expect(blocker).toBeVisible();expect(await blocker.boundingBox()).toEqual(after);
});

for(const interruption of ['pointercancel','capture loss while pressed'])test(`${interruption} still cancels without saving the drag`,async({page})=>{
  await openFixture(page);
  const blocker=item(page,'Blocker'),before=await blocker.boundingBox();
  await page.evaluate(()=>window.dragTrace!.start());
  await pickup(page,blocker);await page.mouse.move(180,650);
  await page.evaluate(interruption=>{
    const trace=JSON.parse(window.dragTrace!.json());
    const pointerId=trace.entries.find((entry:{type:string})=>entry.type==='drag:begin').state.drag.pointer;
    if(interruption==='pointercancel')document.dispatchEvent(new PointerEvent('pointercancel',{pointerId,pointerType:'mouse'}));
    else document.querySelector('#app')!.releasePointerCapture(pointerId);
  },interruption);
  // Flush the capture change with the button still held before releasing it.
  await page.mouse.move(190,650);await page.mouse.up();
  expect(await blocker.boundingBox()).toEqual(before);await expect(blocker).not.toHaveClass(/dragging/);
  const trace=await page.evaluate(()=>JSON.parse(window.dragTrace!.stop()));
  expect(trace.entries.filter((entry:{type:string})=>entry.type==='commit:applied')).toHaveLength(0);
  await place(page,blocker,190,650); // Cancellation cannot leave the next gesture stuck.
  const after=(await blocker.boundingBox())!;
  expect(after.x).toBeCloseTo(190,1);expect(after.y).toBeCloseTo(650,1);
});

test('opt-in drag tracing captures native input, immutable positions and the committed drop, then stops',async({page})=>{
  await openFixture(page);
  expect(await page.evaluate(()=>JSON.parse(window.dragTrace!.json()).entries)).toEqual([]);
  const blocker=item(page,'Blocker'),before=(await blocker.boundingBox())!;
  await page.evaluate(()=>window.dragTrace!.start());
  await pickup(page,blocker);await page.mouse.move(180,650);await page.mouse.up();
  await expect.poll(()=>page.evaluate(()=>JSON.parse(window.dragTrace!.json()).entries.some((e:{type:string})=>e.type==='drop:after-frame'))).toBe(true);
  const exported=await page.evaluate(()=>window.dragTrace!.stop()),trace=JSON.parse(exported);
  const kinds=trace.entries.map((entry:{type:string})=>entry.type);
  for(const kind of ['event:pointerdown','event:pointermove','event:mousemove','event:pointerup','drag:begin','drag:recognized','drag:preview','drop:resolved','commit:applied','drop:after-frame'])expect(kinds).toContain(kind);
  // Preventing pointerdown suppresses compatibility mousedown/up; the trace must not invent them.
  expect(kinds).not.toContain('event:mousedown');expect(kinds).not.toContain('event:mouseup');
  const begin=trace.entries.find((entry:{type:string})=>entry.type==='drag:begin');
  expect(parseFloat(begin.state.tile.left)).toBeCloseTo(before.x,1);
  const release=trace.entries.find((entry:{type:string})=>entry.type==='event:pointerup');
  expect(release.details).toMatchObject({clientX:180,clientY:650,buttons:0,pointerType:'mouse',trusted:true});
  const applied=trace.entries.find((entry:{type:string})=>entry.type==='commit:applied');
  expect(applied.details.action).toMatchObject({type:'move',item:'name:Blocker',x:173,y:639});
  expect(applied.state.item).toMatchObject({x:173,y:639});
  expect(kinds.indexOf('event:pointerup')).toBeLessThan(kinds.indexOf('drop:resolved'));
  await page.mouse.move(5,800);
  expect(await page.evaluate(()=>window.dragTrace!.json())).toBe(exported);
});

test('drag tracing identifies cancellation and preserves the last trace across a development reload',async({page})=>{
  await openFixture(page);
  const blocker=item(page,'Blocker'),before=await blocker.boundingBox();
  await page.evaluate(()=>window.dragTrace!.start());
  await pickup(page,blocker);await page.mouse.move(180,650);
  await page.evaluate(()=>window.dispatchEvent(new Event('blur')));await page.mouse.up();
  expect(await blocker.boundingBox()).toEqual(before);
  await page.reload();await expect(blocker).toBeVisible();
  const trace=await page.evaluate(()=>JSON.parse(window.dragTrace!.stop()));
  const canceled=trace.entries.find((entry:{type:string;details:{reason?:string}})=>entry.type==='gesture:cancel'&&entry.details.reason==='window-blur');
  expect(canceled.state.drag).toMatchObject({id:'name:Blocker',moved:true});
  expect(trace.entries.some((entry:{type:string})=>entry.type==='commit:applied')).toBe(false);
  expect(trace.entries.at(-1).type).toBe('event:pagehide');
  await page.evaluate(()=>window.dragTrace!.start());
  expect(await page.evaluate(()=>JSON.parse(window.dragTrace!.stop()).entries.map((entry:{type:string})=>entry.type))).toEqual(['trace:start','trace:stop']);
});

test('both Mars ports keep clear until filled, then allow ordinary parking', async ({page}) => {
  await page.emulateMedia({reducedMotion:'reduce'});
  await page.goto('/index.html?story=stories/mars/mars.md');
  await jumpToChapter(page, 'Fuel for the return', true);
  await page.getByRole('button', {name:'Begin', exact:true}).click();
  const cylinder = (gas:string) => page.locator(`[data-item="id:${gas}-cylinder"]`);
  const port = (gas:string) => page.locator(`[data-hotspot="id:lander-${gas}-port"]`);
  for (const [gas, other] of [['methane','oxygen'], ['oxygen','methane']]) {
    await port(gas).click();
    await expect(page.locator('.possible')).toHaveCount(0);
    await cylinder(other).dragTo(port(gas));
    const a = (await cylinder(other).boundingBox())!, b = (await port(gas).boundingBox())!;
    expect(a.x+a.width <= b.x || a.x >= b.x+b.width || a.y+a.height <= b.y || a.y >= b.y+b.height).toBe(true);
  }
  await cylinder('methane').dragTo(port('methane'));
  const filled = page.locator('[data-hotspot="id:methane-transferred"]');
  await expect(filled).toBeVisible();
  const next = page.getByRole('button', {name:'Continue', exact:true});
  if (await next.isVisible()) await next.click();
  await cylinder('oxygen').dragTo(filled);
  const a = (await cylinder('oxygen').boundingBox())!, b = (await filled.boundingBox())!;
  expect(a.x+a.width/2).toBeCloseTo(b.x+b.width/2, 0);
  expect(a.y+a.height/2).toBeCloseTo(b.y+b.height/2, 0);
});
