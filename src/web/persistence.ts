import {gzipSync, gunzipSync, strFromU8, strToU8} from 'fflate';
import {progressVersion,preRelease} from './chapter-recovery.ts';
import {check, type Endpoint, type HistoryData, type Run, type View} from './history.ts';
import {restoreRun} from './restore-run.ts';
import type {Story} from '../story/types.ts';

/** Notify presentation immediately, including when serialization/storage throws. */
export function saveProgress(write:()=>void,report:(error:string)=>void):string {
  let error='';
  try{write();}catch{error='Progress could not be saved on this device. Keep this page open to continue playing.';}
  report(error);
  return error;
}

function compress(data:HistoryData) {
  const bytes = gzipSync(strToU8(JSON.stringify(data)),{level:3});
  let binary = '';
  for (let i=0;i<bytes.length;i+=8192) binary += String.fromCharCode(...bytes.subarray(i,i+8192));
  return btoa(binary);
}
export function decodeHistory(body:string):HistoryData {
  const bytes = Uint8Array.from(atob(body),c=>c.charCodeAt(0));
  return JSON.parse(strFromU8(gunzipSync(bytes)));
}
interface Save extends Endpoint {
  version:number; url:string; revision:string; canContinue:boolean; body:string;
}

/** A single URL-owned key. Keep the original bytes until an accepted replacement succeeds. */
export class Progress {
  readonly key:string;
  readonly url:string;
  readonly revision:string;
  private previous:string|null|undefined;
  private cached?:{run:Run; length:number; body:string};
  private verify = false;
  canReplace = false;
  constructor(key:string,url:string,revision:string) {
    this.key=key; this.url=url; this.revision=revision;
  }
  load(story:Story) {
    try { this.previous = localStorage.getItem(this.key); }
    catch { return; } // play in memory, write() reports unavailable storage
    if (this.previous===null) return;
    let saved:Save;
    try { saved=JSON.parse(this.previous); }
    catch { this.canReplace=true; throw new Error('The saved game could not be read.'); }
    if (preRelease(saved)) return;
    if (saved?.version!==undefined && saved.version!==progressVersion) {
      this.previous=undefined;
      return;
    }
    this.canReplace=true;
    check(saved?.version===progressVersion && saved.url===this.url && typeof saved.revision==='string');
    const changed = saved.revision!==this.revision;
    const loaded = restoreRun(story,decodeHistory(saved.body),saved,changed);
    this.verify = changed;
    this.canReplace=false;
    return loaded;
  }
  write(run:Run,view:View) {
    const {past}=run.data;
    if (this.cached?.run!==run || this.cached.length!==past.length) {
      this.cached={run,length:past.length,body:compress(run.data)};
    }
    const saved:Save = {version:progressVersion,url:this.url,revision:this.revision,
      canContinue:run.state.completed || run.state.chapter>0 || run.session.combinations>0,
      ...run.endpoint(view),body:this.cached.body};
    const value = JSON.stringify(saved);
    if (this.verify) restoreRun(run.story,decodeHistory(saved.body),saved,false);
    check(this.previous!==undefined && localStorage.getItem(this.key)===this.previous);
    if (value===this.previous) return;
    localStorage.setItem(this.key,value);
    check(localStorage.getItem(this.key)===value);
    this.previous=value;
    this.verify=false;
    this.canReplace=false;
  }
}
