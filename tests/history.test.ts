import {checkpoint} from '../src/debug/checkpoint.ts';
import {test} from 'node:test';
import assert from 'node:assert/strict';
import {parseStory} from '../src/story/parser.ts';
import {act, type Action} from '../src/engine/game.ts';
import {Run} from '../src/web/history.ts';
import {restoreRun} from '../src/web/restore-run.ts';
import {resettable} from '../src/web/chapter-recovery.ts';
import {Progress} from '../src/web/persistence.ts';

const text=`# Bakery
## Mill
Grind the grain.
**Goals**
- Grind -- Flour
**Items**
- Grain
- Stone
- Flour

  Grain is ground.

**Combinations**
- Grain [transform] + Stone [preserve] -> Flour
## Kitchen
Add water.
**Goals**
- Mix -- Dough
**Items**
- Water
- Dough
**Combinations**
- Flour [transform] + Water [preserve] -> Dough
## Supper
Enjoy it.`;
const view={chapterView:0};
const grind:Action={type:'combine',a:'name:Grain',b:'name:Stone'};
const mix:Action={type:'combine',a:'name:Flour',b:'name:Water'};
const dismiss:Action={type:'dismiss'}, advance:Action={type:'advance'};
function play(run:Run,...actions:Action[]) {
  for (const action of actions) {
    const pickup=action.type==='combine' ? run.raise(action.a,{chapterView:run.state.visited.length-1}) : undefined;
    const next=act(run.story,run.state,action);
    if (action.type==='combine' && action.a==='name:Grain') next.tokens['name:Flour'].x=123.75;
    run.record(next,action,pickup);
  }
  return run;
}
function start(source=text) {
  const run=new Run(parseStory(source));
  run.state.tokens['name:Stone'].y=429.5;
  run.record(run.state);
  return run;
}
function kitchen() {return play(start(),dismiss,grind,dismiss,advance,dismiss);}
function migrate(run:Run,source:string) {
  return restoreRun(parseStory(source),structuredClone(run.data),run.endpoint(view),true);
}

test('preserve exact placements, visits, stacking and the valid part of redo through reload',()=>{
  const first=kitchen();
  const complete=play(first,mix,advance,dismiss);
  const once=complete.navigate('undo',view)!.run;
  const twice=once.navigate('undo',view)!.run;
  assert.equal(twice.state.tokens['name:Stone'].y,429.5);
  assert.equal(twice.state.tokens['name:Flour'],undefined);
  assert.equal(twice.navigate('undo',view),undefined);
  for (const changed of [true,false]) {
    const restored=restoreRun(complete.story,structuredClone(twice.data),twice.endpoint(view),changed);
    const again=restored.run.navigate('redo',view)!.run;
    assert.equal(again.state.tokens['name:Flour'].x,123.75);
    const final=again.navigate('redo',view)!.run;
    assert.deepEqual(final.state,complete.state);
    assert.deepEqual(final.order,complete.order);
  }
  twice.data.future[0].cut=999;
  const trimmed=restoreRun(complete.story,twice.data,twice.endpoint(view),false);
  assert.equal(trimmed.run.data.future.length,1);
  assert.equal(trimmed.run.navigate('redo',view)!.run.state.chapter,1);
});

test('changed publication replays introductions before pickup and retains revised notice identity',()=>{
  const old=play(start(text.replace('Grind the grain.','')),grind,dismiss);
  const revised=migrate(old,text.replace('Grain is ground.','A different explanation.'));
  assert.equal(revised.run.state.pending.length,0);
  const before=revised.run.navigate('undo',view)!.run;
  assert.equal(before.state.pending.length,0);
  assert.equal(before.session.entry.pending[0].markdown,'Grind the grain.');
  const after=before.navigate('redo',view)!.run;
  assert.deepEqual(Run.replay(after.story,after.data).state,revised.run.state);
});

test('inserted chapters use legal generated actions without becoming undo stops',()=>{
  const revised=text.replace('## Kitchen',`## Preparation
Prepare.
**Goals**
- Make a cup -- Cup
**Items**
- Clay
- Wheel
- Cup
**Combinations**
- Clay + Wheel -> Cup
## Kitchen`);
  const restored=migrate(kitchen(),revised);
  assert.equal(restored.run.state.chapter,2);
  assert.ok(restored.run.state.tokens['name:Cup']);
  const before=restored.run.navigate('undo',view)!.run;
  assert.equal(before.state.chapter,0);
  assert.deepEqual(before.navigate('redo',view)!.run.state,restored.run.state);
});

test('changed result falls back to the matched chapter, including after removal, with no invented history',()=>{
  const revised=text.replaceAll('Flour','Meal');
  const restored=migrate(kitchen(),revised);
  assert.equal(restored.run.state.chapter,1);
  assert.ok(restored.run.state.tokens['name:Meal']);
  assert.equal(restored.run.navigate('undo',view),undefined);
  assert.equal(restored.run.data.past.at(-1)?.divider,undefined);
  const earlier=migrate(kitchen(),text.split('## Kitchen')[0]+'## Finale\nEnd.');
  assert.equal(earlier.run.state.chapter,0);
  assert.equal(earlier.run.state.pending[0].markdown,'Grind the grain.');
});

test('a unique ID survives a chapter rename and name reuse, an ambiguous title is never guessed',()=>{
  const old=text.replace('## Kitchen','## `bakery` Kitchen');
  const run=play(start(old),dismiss,grind,dismiss,advance,dismiss);
  const named=migrate(run,old.replace('`bakery` Kitchen','`bakery` Bakery').replace('## Supper','## `soup` Kitchen'));
  assert.equal(named.run.state.chapter,1);
  assert.equal(named.run.state.pending.length,0);
  const duplicate=play(start(text.replace('## Supper','## Kitchen')),dismiss,grind,dismiss,advance,dismiss);
  assert.equal(migrate(duplicate,text).run.state.chapter,0);
});

test('a changed recipe can retain a formerly retired ingredient and preserve an unrelated placement',()=>{
  const old=play(start(),dismiss,grind,dismiss);
  const updated=migrate(old,text.replace('Grain [transform]','Grain [preserve]'));
  assert.equal(updated.run.state.tokens['name:Grain'].status,'available');
  assert.equal(updated.run.state.tokens['name:Stone'].y,429.5);
  assert.equal(updated.run.state.tokens['name:Flour'].x,123.75);
});

test('compact progress protects failed writes, stale tabs, unknown versions and the rollout boundary',t=>{
  let value:string|null=null,full=false;
  const original=Object.getOwnPropertyDescriptor(globalThis,'localStorage');
  Object.defineProperty(globalThis,'localStorage',{configurable:true,value:{
    getItem:()=>value, setItem:(_:string,data:string)=>{if(full)throw new Error('quota'); value=data;},
  }});
  t.after(()=>{if (original) Object.defineProperty(globalThis,'localStorage',original); else Reflect.deleteProperty(globalThis,'localStorage');});
  const save=()=>new Progress('key','url','hash');
  const run=kitchen();
  value=JSON.stringify({hash:'original',state:{version:1,actions:[]}});
  assert.equal(resettable(value),true);
  const active=save();
  assert.equal(active.load(run.story),undefined);
  active.write(run,view);
  const good=value;
  assert.ok(!good.includes('Grind the grain.'));
  assert.deepEqual(save().load(run.story)?.run.state,run.state);
  full=true;
  assert.throws(()=>active.write(run,{chapterView:1}));
  assert.equal(value,good);
  full=false;
  value='{"version":23}';
  assert.throws(()=>active.write(run,view));
  const newer=save();
  assert.equal(newer.load(run.story),undefined);
  assert.throws(()=>newer.write(run,view));
  assert.equal(resettable(value),false);
  value='{"version":1,"url":"url","revision":"hash","body":"damaged"}';
  const broken=save();
  assert.throws(()=>broken.load(run.story));
  assert.equal(broken.canReplace,true);
});

test('reject corrupt records before a revision repair can overwrite progress',()=>{
  for (const change of ['action','point','endpoint']) {
    const run=kitchen(), endpoint=run.endpoint(view);
    if (change==='action') Object.assign(run.data.past[1],{action:{type:'unknown'}});
    if (change==='point') Object.assign(run.data.past[0].positions![0],{1:null});
    if (change==='endpoint') Reflect.deleteProperty(endpoint,'chapter');
    assert.throws(()=>restoreRun(parseStory(text+'\n'),run.data,endpoint,true));
  }
});
test('reordered or removed notices do not implicitly acknowledge the other reading',()=>{
  const source=text.replace('Grain is ground.', 'Reading A.\n- Flour\n\n  Reading B.');
  const old=play(start(source),dismiss,grind,dismiss);
  assert.equal(old.state.pending[0].markdown,'Reading B.');
  for (const replacement of ['Reading B.', 'Reading B.\n- Flour\n\n  Reading A.']) {
    const revised=migrate(old,text.replace('Grain is ground.',replacement));
    assert.deepEqual(revised.run.state.pending.map(n=>n.markdown),['Reading B.']);
    assert.deepEqual(Run.replay(revised.run.story,revised.run.data).state.pending,revised.run.state.pending);
  }
  const hidden=migrate(play(start(),dismiss,grind),text.replace('Grain is ground.','{Text only.}'));
  assert.equal(hidden.run.state.pending.length,0);
});
test('a new introduction stays pending at the cursor without removing redo after reload',()=>{
  const old=play(start(text.replace('Grind the grain.','')),grind,dismiss).navigate('undo',view)!.run;
  const revised=migrate(old,text).run;
  assert.equal(revised.state.pending.length,1);
  const loaded=restoreRun(revised.story,revised.data,revised.endpoint(view),false).run;
  play(loaded,dismiss);
  const redone=loaded.navigate('redo',view)!.run;
  assert.ok(redone.state.tokens['name:Flour']);
  assert.equal(redone.navigate('undo',view)!.run.state.pending.length,0);
});

test('generated combinations can queue readings across multiple publication changes without losing later play',()=>{
  const source=text.replace('Grind -- Flour','Mix -- Dough')
    .replace('**Combinations**','- Water\n- Dough\n\n  The dough is ready.\n\n**Combinations**')
    .replace('## Kitchen','- Flour [transform] + Water [preserve] -> Dough\n## Kitchen')
    .replace('Mix -- Dough\n**Items**\n- Water\n- Dough\n**Combinations**\n- Flour [transform] + Water [preserve] -> Dough',
      'Bake -- Bread\n**Items**\n- Fire\n- Bread\n**Combinations**\n- Dough + Fire -> Bread');
  const story=parseStory(source);
  const planned=Run.generated(story,checkpoint(story,1));
  assert.match(planned.state.actions.map(a=>a.type).join(' '),/combine combine dismiss dismiss/);
  const baked=play(planned,dismiss,{type:'combine',a:'name:Dough',b:'name:Fire'});
  const revised=migrate(migrate(baked,source+'\n').run,source+'\n\n').run;
  assert.deepEqual(revised.state,baked.finish().state);
  const before=revised.navigate('undo',view)!.run;
  assert.equal(before.state.tokens['name:Bread'],undefined);
  assert.equal(before.navigate('undo',view),undefined);
});

test('malformed redo-only chapter references do not block recovery of the past',()=>{
  const run=kitchen().navigate('undo',view)!.run;
  Object.assign(run.data.chapters,{1:null});
  const revised=migrate(run,text+'\n').run;
  assert.deepEqual(revised.state,run.state);
  assert.equal(revised.data.future.length,0);
});

test('bad operand and recovery metadata types never trigger silent chapter fallback',()=>{
  for (const broken of [{place:[]},{place:['unknown']},{installed:false},{retired:1},{action:{...grind,b:{}}},{action:{...grind,hotspot:[]}},
    {action:{...grind,resultPlacement:null}},{emitted:[{hash:'a',item:'name:Flour',requires:[0]}]}]) {
    const run=kitchen();
    Object.assign(run.data.past.find(s=>s.result)!,broken);
    assert.throws(()=>migrate(run,text+'\n'));
  }
});

test('adding a use for a previous ingredient rechecks its placement on arrival',()=>{
  const old=kitchen();
  const source=text.replace('Mix -- Dough','Bake -- Bread')
    .replace('## Supper','- Dough + Stone -> Bread\n## Supper');
  const revised=migrate(old,source).run;
  assert.equal(revised.state.tokens['name:Stone'].chapter,1);
  assert.deepEqual(revised.data.past[revised.session.cut-1].place,['name:Stone']);
});

test('unmeasured redo corrections survive another revision before the player redoes',()=>{
  const old=play(start(text.replace('Stone [preserve]','Stone [consume]')),dismiss,grind,dismiss);
  const undone=old.navigate('undo',view)!.run;
  const revised=migrate(migrate(undone,text).run,text+'\n').run;
  const redone=revised.navigate('redo',view)!.run;
  assert.deepEqual(redone.data.past.find(s=>s.result)?.place,['name:Flour']);
});

test('discarded redo metadata cannot poison a new visit to that chapter',()=>{
  const old=kitchen().navigate('undo',view)!.run;
  Object.assign(old.data.chapters,{1:{name:42}});
  const loaded=restoreRun(old.story,old.data,old.endpoint(view),false).run;
  assert.equal(loaded.data.future.length,0);
  play(loaded,grind,dismiss,advance,dismiss);
  const again=restoreRun(old.story,loaded.data,loaded.endpoint(view),false).run;
  assert.deepEqual(again.state,loaded.state);
});

test('unexpected translation failures do not silently restart the chapter',()=>{
  const old=kitchen();
  const positions=old.data.past.find(s=>s.result)!.positions!;
  positions.filter=()=>{ throw new TypeError('unexpected error'); };
  assert.throws(()=>restoreRun(parseStory(text+'\n'),old.data,old.endpoint(view),true),TypeError);
});

test('a planner placement before its queued reading survives publication changes',()=>{
  const source=text.replace('Grind -- Flour','Grind -- Flour @ Bench\n**Hotspots**\n- Bench')
    .replace('- Grain\n','- Bench\n- Grain\n');
  const story=parseStory(source);
  const run=Run.generated(story,checkpoint(story,1));
  assert.match(run.state.actions.map(a=>a.type).join(' '),/combine move dismiss/);
  assert.deepEqual(run.data.past.find(s=>s.action?.type==='move')?.place,['name:Flour']);
  play(run,dismiss,mix);
  const revised=migrate(run,source+'\n').run;
  assert.deepEqual(revised.state,run.finish().state);
  assert.equal(revised.navigate('undo',view)!.run.state.chapter,1);
});

test('an open reading follows its chapter across insertions and keeps its scroll',()=>{
  const open=play(start(),dismiss,grind,dismiss,advance);
  const endpoint=open.endpoint({chapterView:1,carouselResume:{kind:'pending',key:'chapter:1',scrollTop:53}});
  const story=parseStory(text.replace('## Kitchen','## Cup\n**Goals**\n- Make a cup -- Cup\n**Items**\n- Wheel\n- Clay\n- Cup\n**Combinations**\n- Wheel + Clay -> Cup\n## Kitchen'));
  const revised=restoreRun(story,open.data,endpoint,true);
  assert.equal(revised.run.state.pending[0].key,'chapter:2');
  assert.deepEqual(revised.view.carouselResume,{kind:'pending',key:'chapter:2',scrollTop:53});
});

test('reordering declarations preserves the stack of surviving supplies through a reload',()=>{
  const old=play(start(),dismiss);
  const revised=migrate(old,text.replace('- Grain\n- Stone','- Stone\n- Grain')).run;
  assert.deepEqual(revised.order,old.order);
  const reloaded=Run.replay(revised.story,revised.data);
  assert.deepEqual(reloaded.order,old.order);
  for (const id of old.order) assert.deepEqual(reloaded.state.tokens[id].firstSeen,old.state.tokens[id].firstSeen);
});

test('a renamed chapter retains its explicit identity when the next visit has the same old name',()=>{
  const original=text.replace('## Mill','## `mill` Mill');
  const old=play(start(original),dismiss,grind,dismiss,advance,dismiss);
  const edited=text.replace('## Mill','## `mill` Kitchen').replace('\n## Kitchen','\n## `new` New Kitchen');
  const revised=migrate(old,edited).run;
  assert.equal(revised.state.chapter,0);
  assert.equal(revised.state.tokens['name:Flour'],undefined);
  assert.equal(revised.state.pending[0].markdown,'Grind the grain.');
});
