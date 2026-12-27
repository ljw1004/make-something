import type {displayedGoals} from './chapter-session.ts';
import {layoutRect, previewScale} from './device-preview.ts';
import {escape} from './markdown.ts';

type Goals = ReturnType<typeof displayedGoals>;

export function goalRows(goals: Goals) {
  return goals.map(({goal,done}, index) =>
    `<span class="objective-line ${done ? 'done' : ''}" data-goal-row="${index}"><span class="goal-checkbox" aria-hidden="true">${done ? '✓' : ''}</span><span class="goal-text">${escape(goal.text)}</span><span class="sr-only">${done ? 'Completed' : 'Not completed'}</span></span>`).join('');
}

export function openingGoals(goals: Goals, includeCompleted = false) {
  return goals.some(row => includeCompleted || !row.done)
    ? `<div class="intro-task"><div class="intro-goals">${goalRows(goals)}</div></div>` : '';
}

/** Lift the checklist out of the reading. The hidden board panel still reserves its
 * place for arrival layout and can sample its final backdrop during the flight. */
export function flyOpeningGoals(app: HTMLElement, scene: HTMLElement | null, landed: () => void) {
  const list = app.querySelector<HTMLElement>('dialog .intro-goals');
  const target = scene?.querySelector<HTMLElement>('.objective-overlay');
  if (!list || !scene || !target) return;

  const scale = previewScale(app);
  const from = layoutRect(list, scale), to = layoutRect(target, scale);
  const origin = layoutRect(app, scale), page = layoutRect(scene, scale);
  // The chapter may still be sliding into place when Begin is pressed.
  const x = to.left - page.left, y = to.top - page.top;
  const band = list.closest('.opening-band,.reading-band');
  if (!band) return;
  const bounds = layoutRect(band, scale);
  const shade = getComputedStyle(band).backgroundColor;
  const parent = list.parentElement!;
  parent.style.height = `${layoutRect(parent, scale).height}px`;
  const fromFont = getComputedStyle(list).fontSize;
  const board = getComputedStyle(target);
  list.dataset.goalInk = scene.dataset.goalInk ?? 'light';
  app.append(list);
  list.style.left = `${x}px`;
  list.style.top = `${y}px`;

  // Draw the reading's shade in around the same rows, then blend in the
  // actual patch of scenery under their destination before handing them over.
  list.style.backgroundColor = shade;
  const radius = Math.hypot(origin.width, origin.height);
  const timing = {duration:400, easing:'cubic-bezier(.35,0,.2,1)', fill:'both'} as const;
  // Keep the shade inside the band as it contracts. A full-screen flash
  // here would obscure the scenery and pieces just as Begin reveals them.
  const clip = `inset(${bounds.top - from.top}px ${from.right - bounds.right}px ${from.bottom - bounds.bottom}px ${bounds.left - from.left}px round 0px)`;
  const animation = list.animate([
    {transform:`translate(${from.left - origin.left - x}px,${from.top - origin.top - y}px)`,
      width:`${from.width}px`, maxHeight:`${from.height}px`, fontSize:fromFont, paddingInline:'0px',
      clipPath:clip, boxShadow:`0 0 90px ${radius}px ${shade}`},
    {offset:.75, boxShadow:`0 0 90px 36px ${shade}`},
    {transform:'translate(0,0)', width:`${to.width}px`, maxHeight:`${to.height}px`,
      fontSize:board.fontSize, paddingInline:board.paddingInlineStart,
      clipPath:'inset(0 round 10px)', boxShadow:'0 0 48px 0 transparent'}
  ], timing);
  const backdrop = target.querySelector<HTMLCanvasElement>('.objective-backdrop')!;
  const patch = backdrop.cloneNode() as HTMLCanvasElement;
  patch.style.background = board.backgroundColor;
  patch.getContext('2d')?.drawImage(backdrop, 0, 0);
  list.prepend(patch);
  const reveal = patch.animate([{opacity:0},{opacity:0,offset:.75},{opacity:1}], timing);

  const finish = () => {
    animation.onfinish = null;
    animation.cancel();
    reveal.cancel();
    patch.remove();
    delete list.dataset.goalInk;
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
