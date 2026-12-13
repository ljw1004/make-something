import {Run} from '../src/web/history.ts';
import {test} from 'node:test';
import assert from 'node:assert/strict';
import {saveProgress} from '../src/web/persistence.ts';
import {parseStory} from '../src/story/parser.ts';
import {newGame,act,chapterText} from '../src/engine/game.ts';
import {captureChapter,isNoopMove,noteChapterAction,displayedGoals} from '../src/web/chapter-session.ts';
const story=parseStory(`# Session
## First
background: ![room](room.webp)
Start here.
**Goals**
- Make C -- C
- Place A -- A @ Bench
**Hotspots**
- Bench
**Combinations**
- A [preserve] + B [preserve] -> C

**Items**
- Bench

## Already done
background: ![room](room.webp)
**Goals**
- Have C -- C
## Later
background: ![room](room.webp)
Keep going.
**Goals**
- Make D -- D
**Combinations**
- C [preserve] + E [preserve] -> D`,{id:'session'});

test('chapter sessions track successful combinations and preserve the arrival snapshot',()=>{
  let state=newGame(story);state.tokens['name:A'].x=40;state.tokens['name:A'].y=270;
  const session=captureChapter(state);assert.equal(session.combinations,0);
  noteChapterAction(session,{type:'dismiss'});assert.equal(session.combinations,0);
  const noop={type:'move' as const,item:'name:A',chapter:0,x:40,y:270};
  assert(isNoopMove(state,noop));noteChapterAction(session,noop);assert.equal(session.combinations,0);
  const move={...noop,x:90,hotspot:'name:Bench'};noteChapterAction(session,move);state=act(story,state,move);
  assert.equal(session.combinations,0);
  assert.equal(Run.generated(story,state).session.combinations,0);
  const combine={type:'combine' as const,a:'name:A',b:'name:B'};
  state=act(story,state,combine);noteChapterAction(session,combine);
  assert.equal(session.combinations,1);
  assert.equal(session.entry.tokens['name:A'].x,40);
  assert.equal(session.entry.tokens['name:A'].y,270);
});
test('snapshot reconstruction uses actual visited boundaries including skipped chapters and preserves scrollback geometry',()=>{
  let state=newGame(story);state=act(story,state,{type:'dismiss'});
  state=act(story,state,{type:'combine',a:'name:A',b:'name:B'});
  state=act(story,state,{type:'move',item:'name:A',chapter:0,x:100,y:600,hotspot:'name:Bench'});
  state=act(story,state,{type:'move',item:'name:B',chapter:0,x:71,y:333});
  state=act(story,state,{type:'advance'});assert.equal(state.chapter,2);
  const run=Run.generated(story,state);
  run.state.tokens['name:E'].x=211; run.state.tokens['name:E'].y=400;
  run.measureArrival();
  const loaded=Run.replay(story,run.data);
  assert.deepEqual([...loaded.visits.keys()],[0,2]);
  assert.equal(loaded.visits.get(0)?.combinations,1);
  assert.equal(loaded.session.combinations,0);
  assert.equal(loaded.session.entry.tokens['name:E'].x,211);
  assert.equal(loaded.session.entry.tokens['name:B'].x,71);
  assert.equal(loaded.session.entry.tokens['name:B'].y,333);
});
test('edge placements survive actions, no-op detection and saved presentation without text-card caps',()=>{
  const move={type:'move' as const,item:'name:A',chapter:0,x:321.5,y:781.25};
  const state=act(story,newGame(story),move);
  assert.equal(state.tokens['name:A'].x,move.x);assert.equal(state.tokens['name:A'].y,move.y);
  assert(isNoopMove(state,move));assert(!isNoopMove(state,{...move,x:320}));
  const loaded=Run.generated(story,state).state;
  assert.deepEqual(loaded,state);
  assert.throws(()=>act(story,state,{...move,x:Infinity}),/finite/);
});
test('partial goals retain checked rows while remaining goals are unchecked',()=>{
  let state=newGame(story);
  assert.deepEqual(displayedGoals(story,state).map(r=>r.done),[false,false]);
  state=act(story,state,{type:'combine',a:'name:A',b:'name:B'});
  assert.deepEqual(displayedGoals(story,state).map(r=>r.done),[true,false]);
});

test('failed storage reports immediately and a subsequent successful write clears the alert',()=>{
  const alerts:string[]=[];let written=false;
  const failure=saveProgress(()=>{throw new Error('Quota exceeded');},message=>alerts.push(message));
  assert.match(failure,/Progress could not be saved/);assert.deepEqual(alerts,[failure]);
  const success=saveProgress(()=>{written=true;},message=>alerts.push(message));
  assert.equal(written,true);assert.equal(success,'');assert.deepEqual(alerts,[failure,'']);
});

test('chapter dividers replace the full reading while retaining skipped passages', () => {
  const manuscript = `# Reading
## First
**Goals**
- Make C -- C
**Combinations**
- A + B -> C
## Skipped
[If skipped] A bridge.
**Goals**
- Already have C -- C
## Later
Opening -- with inline punctuation.

*Opening hint*
--
Revisited.

[If skipped] A different bridge.
`;
  const story = parseStory(manuscript);
  let state = act(story, newGame(story), {type: 'combine', a: 'name:A', b: 'name:B'});
  state = act(story, state, {type: 'advance'});
  assert.equal(state.pending[0].markdown, 'A bridge.\n\nOpening -- with inline punctuation.\n\n*Opening hint*');
  assert.equal(chapterText(story, state, state.chapter, true), 'A bridge.\n\nRevisited.');
  assert.equal(story.chapters[state.chapter].skipped, 'A different bridge.');
  const empty = parseStory(manuscript.replace('Revisited.', ''));
  assert.equal(chapterText(empty, state, state.chapter, true), 'A bridge.');
});
