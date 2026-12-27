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

/** The board keeps its layout and sampled backdrop in both directions. */
export function flyOpeningGoals(app: HTMLElement, scene: HTMLElement | null, destination: 'board' | 'reading', landed: () => void) {
  const reading = app.querySelector<HTMLElement>('dialog .intro-goals');
  const band = reading?.closest('.opening-band,.reading-band');
  const target = scene?.querySelector<HTMLElement>('.objective-overlay');
  if (!reading || !band || !scene || !target) return;

  const scale = previewScale(app);
  const from = layoutRect(reading, scale), to = layoutRect(target, scale);
  const origin = layoutRect(app, scale), page = layoutRect(scene, scale);
  // The chapter may still be sliding into place when Begin is pressed.
  const x = to.left - page.left, y = to.top - page.top;
  const bounds = layoutRect(band, scale);
  const shade = getComputedStyle(band).backgroundColor;
  const fromFont = getComputedStyle(reading).fontSize;
  const board = getComputedStyle(target);
  const opening = destination === 'reading';
  // Keep the destination in layout so the popup can sample contrast behind
  // its final lettering while the visible copy travels up from the board.
  const list = reading.cloneNode(true) as HTMLElement;
  list.setAttribute('aria-hidden','true');
  reading.style.visibility = 'hidden';
  list.dataset.goalInk = scene.dataset.goalInk ?? 'light';
  list.dataset.destination = destination;
  app.append(list);
  list.style.left = `${x}px`;
  list.style.top = `${y}px`;

  const timing = {duration:opening ? 267 : 400, easing:'cubic-bezier(.35,0,.2,1)', fill:'both'} as const;
  const atReading = {transform:`translate(${from.left - origin.left - x}px,${from.top - origin.top - y}px)`,
    width:`${from.width}px`, maxHeight:`${from.height}px`, fontSize:fromFont, paddingInline:'0px'};
  const atBoard = {transform:'translate(0,0)', width:`${to.width}px`, maxHeight:`${to.height}px`,
    fontSize:board.fontSize, paddingInline:board.paddingInlineStart};
  // Dismissal contracts the band's shade around the checklist. On opening,
  // let the real band appear behind the rows as they arrive.
  const radius = Math.hypot(origin.width, origin.height);
  const clip = `inset(${bounds.top - from.top}px ${from.right - bounds.right}px ${from.bottom - bounds.bottom}px ${bounds.left - from.left}px round 0px)`;
  list.style.backgroundColor = shade;
  const animation = list.animate(opening ? [
    atBoard, {offset:.65, backgroundColor:shade}, {...atReading, backgroundColor:'transparent'}
  ] : [
    {...atReading, clipPath:clip, boxShadow:`0 0 90px ${radius}px ${shade}`},
    {offset:.75, boxShadow:`0 0 90px 36px ${shade}`},
    {...atBoard, clipPath:'inset(0 round 10px)', boxShadow:'0 0 48px 0 transparent'}
  ], timing);
  // Fading their parent would isolate the backdrop filters from the scene.
  const fades = opening ? [band, band.nextElementSibling].map(part =>
    part?.animate([{opacity:0},{opacity:0,offset:.25},{opacity:1}], timing)) : [];
  const backdrop = target.querySelector<HTMLCanvasElement>('.objective-backdrop')!;
  const patch = backdrop.cloneNode() as HTMLCanvasElement;
  patch.style.background = board.backgroundColor;
  patch.getContext('2d')?.drawImage(backdrop, 0, 0);
  list.prepend(patch);
  const reveal = patch.animate(opening ? [{opacity:1},{opacity:0,offset:.25},{opacity:0}]
    : [{opacity:0},{opacity:0,offset:.75},{opacity:1}], timing);

  const finish = () => {
    animation.onfinish = null;
    animation.cancel();
    reveal.cancel();
    for (const fade of fades) fade?.cancel();
    list.remove();
    reading.style.removeProperty('visibility');
    landed();
  };
  animation.onfinish = finish;
  return finish;
}
