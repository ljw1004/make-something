import {check, Run, applyLayout, reading, requirement, type HistoryData, type Endpoint, type Future, type Step, type View, type Reading} from './history.ts';
import type {Story} from '../story/types.ts';
import {dismissTextOnlyWonders} from './item-readings.ts';
import {act, recipeFor} from '../engine/game.ts';
import {analyzeContinuation} from '../engine/analysis.ts';
import {checkpoint} from '../debug/checkpoint.ts';

/** Bad bytes must never be classified as a change to the rules. No old manuscript is needed. */
function validateRecords(data:HistoryData,steps:Step[],endpoint:Endpoint,start=0) {
  const optionalString=(value:unknown)=>value===undefined || typeof value==='string';
  const known=(n:number)=>{
    const ref=data.chapters[n];
    return Number.isSafeInteger(n) && n>=0 && typeof ref?.name==='string' && optionalString(ref.id) && typeof ref.unique==='boolean';
  };
  const strings=(ids:string[])=>Array.isArray(ids) && ids.every(id=>typeof id==='string');
  const validReading=(r:Reading)=>typeof r.hash==='string' && (r.item===undefined
    ? r.chapter!==undefined && known(r.chapter)
    : typeof r.item==='string' && !!r.requires && strings(r.requires));
  check(Array.isArray(steps) && steps.length && known(endpoint.chapter) && typeof endpoint.completed==='boolean');
  check(Number.isFinite(endpoint.view.chapterView));
  let chapter:number|undefined;
  for (const [i,s] of steps.entries()) {
    const a=s.action;
    check(i+start ? (!!a !== !!s.raised) : !a && !s.raised && s.arrival!==undefined);
    if (s.raised!==undefined) check(typeof s.raised==='string');
    if (s.arrival!==undefined) {
      check(known(s.arrival) && (!i && !start || a?.type==='advance'));
      chapter=s.arrival;
    }
    if (a?.type!=='combine') check(s.result===undefined && s.installed===undefined && s.retired===undefined);
    if (a) {
      if (a.type==='combine' || a.type==='move') check(optionalString(a.hotspot));
      switch (a.type) {
        case 'dismiss': check(s.dismissed && validReading(s.dismissed)); break;
        case 'move': check(typeof a.item==='string' && known(a.chapter) && Number.isFinite(a.x) && Number.isFinite(a.y)); break;
        case 'combine':
          check(typeof a.a==='string' && typeof s.result==='string' && (a.chapter===undefined || known(a.chapter)));
          check(optionalString(a.b) && optionalString(s.installed) && (s.retired===undefined || s.retired===true));
          if (a.resultPlacement!==undefined) check(Number.isFinite(a.resultPlacement.x) && Number.isFinite(a.resultPlacement.y));
          break;
        case 'advance': break;
        default: check(false);
      }
    }
    if (s.pickup!==undefined) {
      const {cut,view}=s.pickup;
      check(Number.isFinite(view.chapterView) && a?.type==='combine' && (cut===start+i ||
        (cut===start+i-1 && steps[i-1]?.raised===a.a)));
    }
    if (s.divider!==undefined) check(typeof s.divider==='boolean');
    if (s.positions!==undefined) check(Array.isArray(s.positions));
    if (s.goals!==undefined) check(Array.isArray(s.goals));
    if (s.place!==undefined) {
      check(strings(s.place) && s.place.length>0);
      if (s.arrival===undefined) check(s.place.length===1 && s.place[0]===(a?.type==='move' ? a.item : s.result));
    }
    if (s.excluded!==undefined) check(strings(s.excluded));
    if (s.emitted!==undefined) check(Array.isArray(s.emitted) && s.emitted.every(validReading));
    for (const [id,x,y] of s.positions ?? []) check(typeof id==='string' && Number.isFinite(x) && Number.isFinite(y));
    for (const [index,key] of s.goals ?? []) check(known(index) && typeof key==='string');
  }
  check(chapter===undefined || chapter===endpoint.chapter);
}

function validate(run:Run,endpoint:Endpoint) {
  check(run.state.chapter===endpoint.chapter && run.state.completed===endpoint.completed);
  check(Number.isFinite(endpoint.view.chapterView));
}
function redoChain(run:Run,data:HistoryData,restore:(suffix:Future)=>Future) {
  // Validate the next redo first. Its destination may be the prefix for the one after it.
  if (!Array.isArray(data.future)) return;
  let length=data.past.length;
  for (const suffix of data.future.slice().reverse()) {
    try {
      const {cut,steps}=suffix;
      check(Number.isInteger(cut) && cut>0 && cut<=length);
      validateRecords(data,steps,suffix,cut);
      validateSuffix(steps,cut);
      run.data.future.unshift(restore(suffix));
      length=cut+steps.length;
    } catch { break; }
  }
}
export function restoreRun(story:Story,data:HistoryData,endpoint:Endpoint,changed:boolean) {
  check(Array.isArray(data.past) && data.chapters);
  validateRecords(data,data.past,endpoint);
  if (changed) return recover(story,data,endpoint);
  const run=Run.replay(story,data);
  validate(run,endpoint);
  let next:Run|undefined;
  redoChain(run,data,suffix=>{
    if (!next || next.data.past.length!==suffix.cut) next=(next ?? run).prefix(suffix.cut);
    for (const step of suffix.steps) next.apply(step);
    validate(next,suffix);
    return suffix;
  });
  return {run,view:endpoint.view};
}

function chapterMap(story:Story,data:HistoryData) {
  const mapping = new Map<number,number>();
  const reserved=new Set(Object.values(data.chapters).map(ref=>ref?.id));
  for (const [old,ref] of Object.entries(data.chapters)) {
    // A malformed reference may belong only to a discarded redo suffix.
    if (!ref) continue;
    let index=ref.id ? story.chapters.findIndex(c=>c.id===ref.id) : -1;
    if (index<0 && ref.unique) {
      const matches=story.chapters.filter(c=>c.name===ref.name);
      if (matches.length===1) {
        const match=matches[0];
        if (!match.id.startsWith('id:') || (!ref.id && !reserved.has(match.id))) index=story.chapters.indexOf(match);
      }
    }
    if (index>=0) mapping.set(Number(old),index);
  }
  return mapping;
}

/** Reserve exact matches for unread notices too. Only one unmatched pair in
 * a configuration can safely be treated as a prose edit. */
function matchReadings(before:Reading[], after:Reading[]) {
  const remaining=new Set(after);
  const map=new Map<Reading,Reading>();
  const same=(a:Reading,b:Reading)=>a.item===b.item && JSON.stringify(a.requires)===JSON.stringify(b.requires);
  for (const a of before) {
    const b=[...remaining].find(b=>same(a,b) && a.hash===b.hash);
    if (b) { map.set(a,b); remaining.delete(b); }
  }
  const unmatched=before.filter(a=>!map.has(a));
  for (const a of unmatched) {
    const candidates=[...remaining].filter(b=>same(a,b));
    if (candidates.length===1 && unmatched.filter(b=>same(a,b)).length===1) map.set(a,candidates[0]);
  }
  return before.map(old=>({old,current:map.get(old)}));
}

/** A translated redo can begin with generated acknowledgments of a new introduction. */
function validateSuffix(steps:Step[],cut:number) {
  const pickups=steps.filter(s=>s.pickup);
  check(pickups.length===1);
  const offset=pickups[0].pickup!.cut-cut;
  check(offset>=0 && offset<steps.length && steps.slice(0,offset).every(s=>s.action?.type==='dismiss'));
}

// Only a known change to play can justify discarding progress. A replay
// invariant failure or unexpected exception must reach the failed-load UI.
class IncompatibleStory extends Error {}
function compatible(ok:unknown):asserts ok {
  if (!ok) throw new IncompatibleStory();
}
function plan(story:Story,target:number,from?:Run['state']) {
  try { return checkpoint(story,target,from); }
  catch (error) {
    // The planner reports an unreachable chapter with a plain Error.
    if (error?.constructor!==Error) throw error;
    throw new IncompatibleStory();
  }
}

/** Translate the successful prefix in order. Only the past may request a planner repair. */
function translate(run:Run,path:Step[],endpoint:Endpoint,chapters:Map<number,number>,cuts:number[],start=0) {
  const {story}=run;
  const strict=start>0;
  const oldVisits=path.slice(0,start).flatMap(s=>s.arrival===undefined ? [] : [s.arrival]);
  function view(old:View):View {
    const chapter=chapters.get(oldVisits[Math.round(old.chapterView)]);
    const index=chapter===undefined ? -1 : run.state.visited.indexOf(chapter);
    let resume=old.carouselResume;
    if (resume?.kind==='chapter') {
      const target=chapters.get(resume.chapter);
      resume=target===undefined ? undefined : {...resume,chapter:target};
    }
    if (resume?.kind==='pending') {
      const notice=run.state.pending[0];
      const same=notice && JSON.stringify(matches[0]?.current)===JSON.stringify(reading(story,notice,run.state.chapter));
      resume=notice ? {kind:'pending',key:notice.key,scrollTop:same ? resume.scrollTop : 0} : undefined;
    }
    return {chapterView:index<0 ? run.state.visited.length-1 : index,encyclopedia:old.encyclopedia,
      carouselResume:resume,chapterLesson:old.chapterLesson && {...old.chapterLesson,chapter:run.state.chapter}};
  }
  let matches:ReturnType<typeof matchReadings>=[];
  function bridge(target:number,step:Step) {
    const planned=plan(story,target,{...run.state,actions:[]});
    compatible(planned.chapter===target);
    for (const action of planned.actions) {
      const next=act(story,{...run.state,actions:[]},action);
      if (next.chapter===target) {
        recordLayout(step,next,action);
      } else run.record(next,action,undefined,false);
    }
  }
  function drain() {
    matches=[];
    while (run.state.pending.length) run.record(act(story,{...run.state,actions:[]},{type:'dismiss'}),{type:'dismiss'});
  }
  for (let i=start;i<path.length;i++) {
    const step=path[i];
    let {action}=step;
    if (step.arrival!==undefined) oldVisits.push(step.arrival);
    const target=chapters.get(oldVisits.at(-1)!);
    compatible(target!==undefined);
    if (i && step.arrival!==undefined) compatible(target>run.state.chapter);
    // Planner combinations and placements can precede the dismissals for
    // their batch. A live player cannot move with an old reading still open.
    if (step.raised || step.pickup || action?.type==='advance' ||
        (action?.type==='move' && !matches.length)) drain();
    cuts[i]=run.data.past.length;
    if (step.raised) {
      if (run.state.tokens[step.raised]?.status==='available') run.raise(step.raised,{chapterView:0});
      else compatible(!strict);
      continue;
    }
    if (action?.type==='dismiss') {
      check(step.dismissed);
      const index=matches.findIndex(pair=>JSON.stringify(pair.old)===JSON.stringify(step.dismissed));
      if (index>=0) {
        const [{current}]=matches.splice(index,1);
        if (current) run.apply({action,dismissed:current});
      }
      continue;
    }
    if (action && 'chapter' in action && action.chapter!==undefined) {
      const mapped=chapters.get(action.chapter);
      if (mapped===undefined && action.type==='move' && !strict) continue;
      compatible(mapped!==undefined);
      action={...action,chapter:mapped};
    }
    if (action?.type==='combine') {
      const recipe=recipeFor(story,run.state,action);
      if (!strict && !recipe && step.result && !story.items[step.result]) continue;
      compatible(recipe && recipe.result.id===step.result && recipe.installation===step.installed);
    }
    const pickup=step.pickup && {cut:cuts[step.pickup.cut],view:view(step.pickup.view)};
    let next=run.state;
    if (!action) {
      check(i===0);
      if (target!==next.chapter) {
        run.record(next,undefined,undefined,false);
        bridge(target,step);
        continue;
      }
    } else {
      try { next=act(story,{...run.state,actions:[]},action); }
      catch (error) {
        if (strict || error?.constructor!==Error) throw error;
        if (action.type==='move') continue;
        if (action.type!=='advance') throw new IncompatibleStory();
      }
      if (action.type==='advance' && next.chapter!==target && !strict) {
        bridge(target,step);
        continue;
      }
      compatible(next.chapter===target);
    }
    recordLayout(step,next,action,pickup);
  }
  function recordLayout(step:Step,next:Run['state'],action?:Step['action'],pickup?:Step['pickup']) {
    const positions=step.positions?.filter(([id])=>next.tokens[id] &&
      (step.arrival===undefined || next.tokens[id].chapter===next.chapter));
    applyLayout(next,{positions,divider:step.divider});
    const order=step.arrival===undefined ? undefined : positions?.map(([id])=>id);
    run.record(next,action,pickup,step.arrival===undefined || step.divider!==undefined,order);
    const measured=run.data.past.at(-1)!;
    if (step.emitted) matches.push(...matchReadings(step.emitted,measured.emitted ?? []));
    if (step.arrival!==undefined && step.divider!==undefined) {
      const placed=new Set(positions?.map(([id])=>id));
      const added=Object.values(next.tokens).filter(t=>t.status==='available' && t.chapter===next.chapter &&
        (!placed.has(t.id) || t.hotspot)).map(t=>t.id);
      if (added.length) measured.place=added;
    }
    // A redo destination may still be waiting for its first browser layout
    // when another revision arrives. Its provisional coordinates are not final.
    if (step.place && step.arrival!==undefined) {
      const waiting=step.place.filter(id=>next.tokens[id]?.status==='available' && next.tokens[id].chapter===next.chapter);
      if (waiting.length) measured.place=[...new Set([...(measured.place ?? []),...waiting])];
    }
    if (action?.type==='move' && action.hotspot) measured.place=[action.item];
    if (action?.type==='combine' && step.result && !step.installed) {
      const retained=action.b && (step.retired || step.place) && next.tokens[action.b].status==='available';
      if (retained || next.tokens[step.result].hotspot) measured.place=[step.result];
    }
  }
  const dismissals:Run['state'][]=[];
  dismissTextOnlyWonders(story,run.state,dismissals);
  for (const after of dismissals) run.record(after,{type:'dismiss'});
  const state=run.state;
  compatible(state.chapter===chapters.get(endpoint.chapter) && state.completed===endpoint.completed);
  for (const step of path.slice(start)) {
    for (const id of step.excluded ?? []) if (story.items[id]) compatible(state.excluded.includes(id));
    for (const [index,key] of step.goals ?? []) {
      const mapped=chapters.get(index);
      if (mapped===undefined) continue;
      const matching=story.chapters[mapped].goals.filter(g=>requirement(g)===key);
      compatible(matching.every(g=>state.achieved.includes(g.id)));
    }
  }
  compatible(state.completed || analyzeContinuation(story,state).possible);
  cuts[path.length]=run.data.past.length;
  return view(endpoint.view);
}

function recover(story:Story,data:HistoryData,endpoint:Endpoint) {
  const chapters=chapterMap(story,data);
  try {
    const run=new Run(story), cuts:number[]=[];
    let path=data.past;
    const view=translate(run,path,endpoint,chapters,cuts);
    run.finish();
    let next:Run|undefined;
    redoChain(run,data,suffix=>{
      path=[...path.slice(0,suffix.cut),...suffix.steps];
      const cut=cuts[suffix.cut];
      if (!next || next.data.past.length!==cut) next=(next ?? run).prefix(cut);
      const destination=translate(next,path,suffix,chapters,cuts,suffix.cut);
      const steps=next.data.past.slice(cut);
      validateSuffix(steps,cut);
      Object.assign(run.data.chapters,next.data.chapters);
      return {cut,steps,...next.endpoint(destination)};
    });
    return {run,view};
  } catch (error) {
    if (!(error instanceof IncompatibleStory)) throw error;
    for (const step of data.past.slice().reverse()) {
      if (step.arrival===undefined) continue;
      const target=chapters.get(step.arrival);
      if (target===undefined) continue;
      try {
        const state=plan(story,target);
        if (state.chapter!==target || (!state.completed && !analyzeContinuation(story,state).possible)) continue;
        const run=Run.generated(story,state);
        return {run,view:{chapterView:state.visited.length-1}};
      } catch (failure) {
        if (!(failure instanceof IncompatibleStory)) throw failure;
      }
    }
    throw new Error('The saved game could not be restored.');
  }
}
