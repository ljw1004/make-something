import type { Story, Goal } from '../story/types.ts';
import type { State, Action } from '../engine/types.ts';
import { goalChains } from '../engine/analysis.ts';
import { restoreItemOrder } from './item-order.ts';

/** Browser-only arrival snapshot: geometry is not part of the logical replay. */
export interface ChapterSession { entry: State; combinations: number; itemOrder?: string[] }
export function captureChapter(state: State, itemOrder?: string[]): ChapterSession {
  return {entry:structuredClone(state),combinations:0,itemOrder:restoreItemOrder(Object.keys(state.tokens),itemOrder)};
}
export function isNoopMove(state: State, action: Action): boolean {
  if(action.type!=='move')return false;
  const token=state.tokens[action.item];
  return !!token&&token.chapter===action.chapter&&token.hotspot===action.hotspot&&token.x===action.x&&token.y===action.y;
}
export function noteChapterAction(session: ChapterSession, action: Action): void {
  if(action.type==='combine')session.combinations++;
}
/** Show one stage per goal chain, retaining finished chains as checked rows. */
export function displayedGoals(story: Story, state: State, chapter = state.chapter): {goal:Goal;done:boolean}[] {
  const goals=story.chapters[chapter]?.goals??[],rows:{goal:Goal;done:boolean}[]=[];
  for(const chain of goalChains(goals)){
    const unfinished=chain.find(g=>!state.achieved.includes(g.id));
    rows.push({goal:unfinished??chain.at(-1)!,done:!unfinished});
  }
  return rows;
}
