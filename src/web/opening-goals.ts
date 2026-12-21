import type {displayedGoals} from './chapter-session.ts';
import {layoutRect, previewScale} from './device-preview.ts';
import {escape} from './markdown.ts';

type Goals = ReturnType<typeof displayedGoals>;

export function goalRows(goals: Goals) {
  return goals.map(({goal,done}, index) =>
    `<span class="objective-line ${done ? 'done' : ''}" data-goal-row="${index}"><span class="goal-checkbox" aria-hidden="true">${done ? '✓' : ''}</span><span class="goal-text">${escape(goal.text)}</span><span class="sr-only">${done ? 'Completed' : 'Not completed'}</span></span>`).join('');
}

export function openingGoals(goals: Goals) {
  return goals.some(row => !row.done)
    ? `<div class="intro-task"><div class="intro-goals">${goalRows(goals)}</div></div>` : '';
}

/** Lift the checklist off the paper. The hidden board panel still reserves its
 * place for arrival layout and can sample its final backdrop during the flight. */
export function flyOpeningGoals(app: HTMLElement, landed: () => void) {
  const list = app.querySelector<HTMLElement>('dialog .intro-goals');
  const scene = app.querySelector<HTMLElement>('.scene-page[data-active]');
  const target = scene?.querySelector<HTMLElement>('.objective-overlay');
  if (!list || !scene || !target) return;

  const scale = previewScale(app);
  const from = layoutRect(list, scale), to = layoutRect(target, scale);
  const origin = layoutRect(app, scale), page = layoutRect(scene, scale);
  // The chapter may still be sliding into place when Begin is pressed.
  const x = to.left - page.left, y = to.top - page.top;
  const parent = list.parentElement!;
  parent.style.height = `${layoutRect(parent, scale).height}px`;
  app.append(list);
  list.style.left = `${x}px`;
  list.style.top = `${y}px`;
  list.style.width = `${to.width}px`;
  const animation = list.animate([
    {transform:`translate(${from.left - origin.left - x}px,${from.top - origin.top - y}px)`, maxHeight:`${from.height}px`},
    {transform:'translate(0,0)', maxHeight:`${to.height}px`}
  ], {duration:400, easing:'cubic-bezier(.35,0,.2,1)'});

  const finish = () => {
    animation.onfinish = null;
    animation.cancel();
    list.remove();
    // A resize or a cancelled swipe can leave the original reading open.
    if (parent.isConnected) {
      parent.style.removeProperty('height');
      list.removeAttribute('style');
      parent.append(list);
    }
    landed();
  };
  animation.onfinish = finish;
  return finish;
}
