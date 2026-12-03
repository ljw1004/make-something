import {ReadingSwipe} from './reading-swipe.ts';
import {openBook} from './encyclopedia.ts';
import {tutorialGesture} from './tutorial-gesture.ts';

export const helpLink = '<a class="how-to-link" href="#how-to-play" data-command="how-to-play">How to play</a>';

export const howToPlayEntry = 'how-to-play';

export function howToPlayBody(mouse: boolean) {
  const catalogue = new URL(document.body.dataset.catalogue ?? './index.html', location.href);
  const picture = (file: string, cls: string) => {
    const url = new URL('stories/cookbook/assets/' + file, catalogue);
    return `<img alt="" draggable="false" class="${cls}" src="${url.href}">`;
  };
  return `<div class="help-instructions" data-modality="${mouse ? 'mouse' : 'touch'}">
    <p>This is a game about combining things. Start dragging something. Highlights show what you can drop it onto.</p>
    <div class="help-demo help-combine" role="img" aria-label="Grain moves onto a highlighted millstone">
      <div class="help-track"><span class="help-guide">→</span>${picture('cooks-pen/items/millstone.png','help-receiver')}
      <span class="help-moving">${picture('cooks-pen/items/grain.png','')}${tutorialGesture}</span></div></div>
    <p>Curious about something you’ve made? Some items have a book symbol, so you can ${mouse ? 'double-click' : 'double-tap'} them to read their encyclopedia entry.</p>
    <div class="help-demo help-book" role="img" aria-label="Two quick presses on a flour icon marked with an open book">
      <span class="help-example">${picture('rework/items/flour.png','')}${openBook}<span class="help-tap">${tutorialGesture}</span></span></div>
  </div>`;
}

/** A separate modal lets a reader return to the previous view. */
export function showHowToPlay(mouse: boolean) {
  if (document.querySelector('dialog.how-to-play')) return;
  const dialog = document.createElement('dialog');
  dialog.className = 'how-to-play';
  dialog.setAttribute('aria-labelledby', 'how-to-title');
  dialog.innerHTML = `<div class="help-backdrop" aria-hidden="true"></div><div class="help-card"><header><h1 id="how-to-title">How to play</h1><button aria-label="Close" autofocus>×</button></header>${howToPlayBody(mouse)}</div>`;
  const close = () => dialog.close();
  dialog.querySelector('button')!.onclick = close;
  dialog.querySelector('.help-backdrop')!.addEventListener('click', close);
  const lifecycle = new AbortController();
  const swipe = new ReadingSwipe(dialog, () => 'popup', () => {}, close, lifecycle.signal, dialog.querySelector<HTMLElement>('.help-card')!);
  dialog.addEventListener('close', () => {
    lifecycle.abort(); swipe.cancel(); dialog.remove();
  }, {once:true});
  document.body.append(dialog);
  dialog.showModal();
  return dialog;
}
