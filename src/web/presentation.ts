import { markdown } from './markdown.ts';

export const storyEntryArrow = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="11" fill="none" stroke="currentColor"/><path d="M12 6v11m-5-5 5 5 5-5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>';

export function readingAction(label: 'Start' | 'Begin', command: 'start-story' | 'dismiss' | 'close') {
  return `<button class="reading-action${command === 'start-story' ? ' story-start' : ''}" data-command="${command}" aria-label="${label}"><span>${label}</span></button>`;
}

export function closeButton(command: 'dismiss' | 'close') {
  return `<button class="reading-close" data-command="${command}" aria-label="Close" title="Close">
  <svg aria-hidden="true" viewBox="-8 -8 16 16" stroke="currentColor" stroke-linecap="round" fill="none"><path d="M-4.5 -4.5L4.5 4.5M-4.5 4.5L4.5 -4.5"/></svg>
</button>`;
}
export const readingClose = closeButton('close');

/** Item readings are authored paragraphs, not paragraphs plus an invented caption. */
export function readingBody(text:string,asset:(path:string)=>string = p=>p):string {
  return `<div class="reading-text">${markdown(text,asset)}</div>`;
}

export interface GoalPresentation { key:string; phase:'goals'|'leaving'|'arrow' }
/** Only newly earned readiness animates; a settled reload starts settled. */
export function goalPresentation(previous:GoalPresentation|undefined,key:string,complete:boolean,reducedMotion:boolean):GoalPresentation {
  if(!previous||previous.key!==key)return {key,phase:complete?'arrow':'goals'};
  if(!complete)return {key,phase:'goals'};
  if(previous.phase==='arrow')return previous;
  if(reducedMotion)return {key,phase:'arrow'};
  if(previous.phase==='leaving')return previous;
  return {key,phase:'leaving'};
}
