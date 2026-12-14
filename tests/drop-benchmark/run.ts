import {chromium} from '@playwright/test';
import {createServer} from 'vite';
import {availableTokens, chapterComplete, type State} from '../../src/engine/game.ts';
import {isFixed} from '../../src/engine/fixed-items.ts';
import {loadStory} from '../../src/story/load.ts';
import {checkpoint} from '../../src/debug/checkpoint.ts';
import {measure,restore} from './boards.ts';
import {crowd,dismiss} from './creation.ts';
import {attempt,arrange,checkCrossings,heap,makeYoghurt,retries} from './pointers.ts';
import {Results,sweep} from './sweep.ts';

const chapters = {
  cookbook:[1,2,3,4,5,6,7,8,10,12,16,20,25],
  settlement:[1,2,3,6,8,12], mars:[1,2,4,6,11], creation:[1,2,4,8],
  anatomy:[1,2,3,6], '2cv':[1,2,3,4], dictionary:[1,2],
};
const shapes = process.argv.includes('--shapes');
const quick = process.argv.includes('--quick');
async function benchmark(baseURL: string) {
  const browser = await chromium.launch();
  const results = new Results();
  const summary: string[] = [];
  try {
    const page = await browser.newPage({baseURL,viewport:{width:390,height:844},reducedMotion:'reduce'});
    page.setDefaultTimeout(20000);
    await page.goto('/');
    if (shapes) {
      for (const id of ['mars','2cv']) {
        const {story,path} = loadStory(id);
        const byStory = new Results();
        let state: State | undefined;
        for (const i of story.chapters.keys()) {
          state = dismiss(story,checkpoint(story,i,state));
          if (!availableTokens(state).some(t=>t.chapter===i && !isFixed(story,t))) continue;
          console.log(chromium.name(),id,i+1,story.chapters[i].name);
          const opening = state;
          const reset = () => restore(page,story,path,opening);
          await reset();
          const board = await measure(page,story,opening);
          sweep(byStory,story,opening,board,{shapes:true});
          await checkCrossings(page,byStory,board,id,i+1,reset);
        }
        console.log(id,browser.version());
        byStory.print();
      }
      return;
    }
    const sample = quick ? {cookbook:[2,4],creation:[1]} : chapters;
    for (const [id,numbers] of Object.entries(sample)) {
      console.log(chromium.name(),id,numbers.length,'boards');
      const {story,path} = loadStory(id);
      for (const n of numbers) {
        const state = dismiss(story,checkpoint(story,n-1));
        await restore(page,story,path,state);
        sweep(results,story,state,await measure(page,story,state));
        if (id==='cookbook' && n===2) {
          await attempt(page,results,'Dairy / starter onto milk','name:Yoghurt starter','name:Milk');
          await makeYoghurt(page,'Yoghurt starter');
          await restore(page,story,path,state);
          await attempt(page,results,'Dairy / milk onto starter','name:Milk','name:Yoghurt starter');
          await makeYoghurt(page,'Milk');
        }
        if (id==='cookbook' && n===4) await attempt(page,results,'Yoghurt / herbs onto yoghurt','name:Herbs','name:Unstrained yoghurt');
        if (id==='creation' && n===1) await retries(page,results);
      }
    }
    const creation = loadStory('creation');
    function describeRoute(carry: boolean) {
      const route = crowd(creation.story,carry);
      console.log(`Creation 2 ${carry?'with carries':'arrival only'}: ${route.combinations} combinations, ${route.peakCount} at peak, ${route.endCount} at end`);
      return route;
    }
    describeRoute(false);
    const {peak,end} = describeRoute(true);
    const next = creation.story.chapters.findIndex((_,i)=>i>1 && !chapterComplete(creation.story,end,i));
    console.log('First chapter with unfinished goals:',next+1,creation.story.chapters[next].name);
    console.log(chromium.name(),'Creation 2 stress test');
    for (const state of [peak,end]) {
      await restore(page,creation.story,creation.path,state,true);
      const board = await measure(page,creation.story,state);
      sweep(results,creation.story,state,board,{stress:state===peak?'Peak':'End'});
      summary.push(...await arrange(page,board));
      if (state===peak) {
        for (const compact of [false,true]) {
          await restore(page,creation.story,creation.path,state,true);
          summary.push(...await heap(page,board,compact));
        }
      }
    }
    console.log(chromium.name(),browser.version(),...summary.map(line=>"\n"+line));
    results.print();
  } finally { await browser.close(); }
}

const server = await createServer({server:{host:'127.0.0.1',port:0},logLevel:'error'});
try {
  await server.listen();
  await benchmark(server.resolvedUrls!.local[0]);
} finally { await server.close(); }
