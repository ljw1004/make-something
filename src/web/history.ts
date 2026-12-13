import {act, newGame, recipeFor, type Action, type State} from '../engine/game.ts';
import type {Notice} from '../engine/types.ts';
import type {Story, Goal} from '../story/types.ts';
import {captureChapter, type ChapterSession} from './chapter-session.ts';
import type {CarouselResume} from './dialog-context.ts';
import type {EncyclopediaHistory} from './encyclopedia.ts';
import type {TutorialKind} from './tutorial-progress.ts';
import {restoreItemOrder} from './item-order.ts';
import {fingerprint} from './story-document.ts';

export interface View {
  chapterView: number;
  encyclopedia?: EncyclopediaHistory;
  carouselResume?: CarouselResume;
  chapterLesson?: {chapter:number; kind:TutorialKind|'none'};
}
export interface ChapterRef {name:string; id?:string; unique:boolean}
export interface Reading {item?:string; requires?:string[]; hash:string; chapter?:number}
export interface Pickup {cut:number; view:View}
export interface Step {
  action?: Action;
  raised?: string;
  pickup?: Pickup;
  result?: string;
  retired?: true;
  place?:string[];
  installed?: string;
  arrival?: number;
  positions?: [string,number,number][];
  divider?: boolean;
  emitted?: Reading[];
  dismissed?: Reading;
  goals?: [number,string][];
  excluded?: string[];
}
export interface Endpoint {view:View; chapter:number; completed:boolean}
export interface Future extends Endpoint {cut:number; steps:Step[]}
export interface HistoryData {
  chapters:Record<number,ChapterRef>;
  past:Step[];
  future:Future[];
}
interface Visit extends ChapterSession {cut:number; departure?:string[]}
export function check(ok:unknown): asserts ok {
  if (!ok) throw new Error('The saved game could not be restored.');
}
export function requirement(goal:Goal) {
  return JSON.stringify([goal.operator, goal.conditions.map(c =>
    [c.item.id, [...c.item.slots].sort(), c.hotspot]).sort()]);
}
export function reading(story:Story, notice:Notice, chapter:number):Reading {
  const hash = fingerprint(notice.markdown);
  if (!notice.item) return {chapter, hash};
  const wonder = story.items[notice.item].wonders.find(w => notice.key === `wonder:${notice.item}:${w.source.line}`);
  return {item:notice.item, requires:[...wonder?.requires ?? []].sort(), hash};
}
function result(story:Story, state:State, action:Action) {
  if (action.type !== 'combine') return;
  const recipe = recipeFor(story,state,action);
  check(recipe);
  return {result:recipe.result.id, installed:recipe.installation};
}

/** One live projection. Only the steps, chapter references, view and redo stack go to storage. */
export class Run {
  readonly story:Story;
  readonly data:HistoryData;
  readonly visits = new Map<number,Visit>();
  state:State;
  order:string[] = [];
  constructor(story:Story, chapters:HistoryData['chapters'] = {}) {
    this.story = story;
    this.state = newGame(story);
    this.data = {chapters,past:[],future:[]};
  }
  get session() { return this.visits.get(this.state.chapter)!; }
  endpoint(view:View):Endpoint { return {view, chapter:this.state.chapter, completed:this.state.completed}; }
  private identify(index:number) {
    const {name,id} = this.story.chapters[index];
    this.data.chapters[index] = {name,id:id.startsWith('id:') ? id : undefined,
      unique:this.story.chapters.filter(c => c.name===name).length===1};
  }
  private append(step:Step, next:State) {
    if (step.arrival!==undefined && this.session) this.session.departure=this.state.achieved;
    this.data.past.push(step);
    this.state = next;
    if (step.raised) {
      check(next.tokens[step.raised]?.status==='available');
      this.order = [...this.order.filter(id=>id!==step.raised),step.raised];
    }
    if (step.arrival !== undefined) {
      check(next.chapter===step.arrival);
      this.identify(next.chapter);
      // Arrival positions list new supplies in their original stacking order.
      const supplies=step.positions?.map(([id])=>id) ?? [];
      this.order=restoreItemOrder(Object.keys(next.tokens),[...this.order,...supplies]);
      // A revision can reorder declarations. Keep the original encounter
      // sequence within this arrival, independently of later pickup raises.
      if (next.newItems.length && supplies.length) {
        const fresh=new Set(next.newItems);
        let ordinal=next.tokens[next.newItems[0]].firstSeen!.order;
        for (const id of this.order) if (fresh.has(id)) next.tokens[id].firstSeen!.order=ordinal++;
      }
      this.visits.set(next.chapter,{...captureChapter({...next,actions:[]},this.order),cut:this.data.past.length});
    } else if (step.result) {
      if (!step.installed) this.order = [...this.order, step.result];
      this.session.combinations++;
    }
  }
  raise(id:string,view:View):Pickup {
    const cut = this.data.past.length;
    if (this.order.at(-1)!==id) this.append({raised:id},this.state);
    return {cut,view};
  }
  /** Record an already accepted action after browser placement. The first record is the opening. */
  record(next:State, action?:Action, pickup?:Pickup, measured=true, arrivalOrder?:string[]) {
    const before = this.state;
    const root = !this.data.past.length;
    const step:Step = {action,pickup};
    if (action) Object.assign(step,result(this.story,before,action));
    if (action?.type==='combine' && action.b && next.tokens[action.b].status!=='available') step.retired=true;
    if (!measured && action?.type==='move' && action.hotspot) step.place=[action.item];
    if (pickup) this.data.future = [];
    if (root || before.chapter!==next.chapter) step.arrival = next.chapter;
    if (measured && (step.arrival!==undefined || step.result)) {
      const positions:NonNullable<Step['positions']> = [];
      const ids=Object.keys(next.tokens);
      for (const id of arrivalOrder ? restoreItemOrder(ids,arrivalOrder) : ids) {
        const t=next.tokens[id];
        const old = !root && before.tokens[t.id];
        // A carry matters even at unchanged coordinates. On a later revision
        // this tells us which items already belonged on the destination board.
        if (!old || t.chapter!==old.chapter || t.x!==old.x || t.y!==old.y) positions.push([t.id,t.x,t.y]);
      }
      if (positions.length) step.positions = positions;
      if (step.arrival!==undefined) step.divider = next.arrivalDivider;
    }
    if (action?.type==='dismiss') step.dismissed = reading(this.story,before.pending[0],before.chapter);
    const added = next.pending.slice(root ? 0 : before.pending.length);
    if (added.length) step.emitted = added.map(n=>reading(this.story,n,next.chapter));
    const excluded = next.excluded.slice(root ? 0 : before.excluded.length);
    if (excluded.length) step.excluded = excluded;
    for (const id of next.achieved.slice(root ? 0 : before.achieved.length)) {
      const index = this.story.chapters.findIndex(c=>c.goals.some(g=>g.id===id));
      this.identify(index);
      (step.goals ??= []).push([index,requirement(this.story.chapters[index].goals.find(g=>g.id===id)!)]);
    }
    this.append(step,next);
  }
  /** Replay without repeatedly structured-cloning the entire growing action list. */
  apply(step:Step) {
    const {action, pickup, raised} = step, before = this.state;
    const index = this.data.past.length;
    check(index ? (!!action !== !!raised) : !action && !raised && step.arrival===before.chapter);
    if (pickup) {
      check(action?.type==='combine' && Number.isInteger(pickup.cut) && pickup.cut>0 &&
        (pickup.cut===index || (pickup.cut===index-1 && this.data.past.at(-1)?.raised===action.a)));
      check(Number.isFinite(pickup.view.chapterView));
    }
    let next = before;
    if (action) {
      check(['dismiss','advance','combine','move'].includes(action.type));
      const expected = result(this.story,before,action);
      check(expected?.result===step.result && expected?.installed===step.installed);
      if (action.type==='dismiss') {
        const i = before.pending.findIndex(n=>JSON.stringify(reading(this.story,n,before.chapter))===JSON.stringify(step.dismissed));
        check(i>=0);
        if (i>0) {
          // Give the engine the matched reading while preserving the order of the rest.
          const pending=before.pending.slice();
          pending.unshift(...pending.splice(i,1));
          next={...before,pending};
        }
      }
      next = act(this.story,{...next,actions:[]},action);
      check((before.chapter!==next.chapter)===(step.arrival!==undefined));
    }
    if (step.place) check(step.place.every(id=>next.tokens[id]?.status==='available'));
    applyLayout(next,step);
    this.append(step,next);
  }
  finish() {
    this.state.actions = this.data.past.flatMap(s=>s.action ? [s.action] : []);
    return this;
  }
  static replay(story:Story, data:HistoryData, end=data.past.length) {
    const run = new Run(story,{...data.chapters});
    for (let i=0;i<end;i++) run.apply(data.past[i]);
    check(run.session);
    return run.finish();
  }
  /** Planner actions are legal play, but never player undo stops. */
  static generated(story:Story, state:State) {
    const run = new Run(story);
    run.record(run.state,undefined,undefined,false);
    for (const action of state.actions) run.record(act(story,{...run.state,actions:[]},action),action,undefined,false);
    return run.finish();
  }
  measureArrival() {
    const step = this.data.past[this.session.cut-1];
    step.divider = this.state.arrivalDivider;
    step.positions = this.order.map(id=>this.state.tokens[id]).filter(t=>t.chapter===this.state.chapter).map(t=>[t.id,t.x,t.y]);
    this.session.entry = structuredClone({...this.state,actions:[]});
  }
  /** Start from the nearest measured arrival. Earlier entries are immutable. */
  prefix(end:number) {
    const run=new Run(this.story,{...this.data.chapters});
    for (const [chapter,visit] of this.visits) {
      if (visit.cut>end) break;
      run.visits.set(chapter,visit);
    }
    const visit=[...run.visits.values()].at(-1)!;
    run.state=structuredClone(visit.entry);
    run.order=visit.itemOrder!;
    run.visits.set(run.state.chapter,{...visit,combinations:0,departure:undefined});
    run.data.past=this.data.past.slice(0,visit.cut);
    for (let i=visit.cut;i<end;i++) run.apply(this.data.past[i]);
    return run;
  }
  navigate(direction:'undo'|'redo',view:View) {
    const {past,future} = this.data;
    if (direction==='undo') {
      const pickup = past.findLast(s=>s.pickup)?.pickup;
      if (!pickup) return;
      const {cut} = pickup;
      const run = this.prefix(cut).finish();
      run.data.future = [...future,{cut,steps:past.slice(cut),...this.endpoint(view)}];
      return {run, view:pickup.view};
    }
    const redo = future.at(-1);
    if (!redo) return;
    const run = this.prefix(redo.cut);
    for (const step of redo.steps) run.apply(step);
    run.finish();
    run.data.future = future.slice(0,-1);
    return {run,view:redo.view};
  }
}

export function applyLayout(state:State,step:Step) {
  for (const [id,x,y] of step.positions ?? []) {
    check(state.tokens[id] && Number.isFinite(x) && Number.isFinite(y));
    state.tokens[id].x=x; state.tokens[id].y=y;
  }
  if (step.divider!==undefined) state.arrivalDivider = step.divider;
}
