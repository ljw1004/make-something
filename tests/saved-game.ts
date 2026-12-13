import type {Page} from '@playwright/test';
import {parseStory} from '../src/story/parser.ts';
import {Run} from '../src/web/history.ts';
import {decodeHistory} from '../src/web/persistence.ts';

export async function savedGame(page:Page) {
  const {body,text,url} = await page.evaluate(async()=>{
    const url=new URL(new URL(location.href).searchParams.get('story')!,location.href).href;
    const {body}=JSON.parse(localStorage.getItem('combination-progress-v2:'+encodeURIComponent(url))!);
    return {body,url,text:await (await fetch(url)).text()};
  });
  return Run.replay(parseStory(text,{id:url}),decodeHistory(body)).state;
}
