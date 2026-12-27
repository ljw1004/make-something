import {layoutRect, previewScale} from './device-preview.ts';
import type {SlipArtwork} from './drop-slip.ts';

/** The real tile keeps its position, fitted parts and stacking order throughout.
 * Move a single visible copy above the band so neither edge clips the journey. */
export function wonderIcon(app: HTMLElement, artwork: SlipArtwork, reduced: MediaQueryList,
  signal: AbortSignal, onReturn: () => void) {
  let loan: {tile: HTMLElement; slot: HTMLElement; hidden: Animation} | undefined;
  let flight: {copy: HTMLElement; animation: Animation; finish: () => void} | undefined;
  let pending = 0;

  function settle() { flight?.finish(); }
  function reset() {
    pending++;
    settle();
    loan?.hidden.cancel();
    loan = undefined;
  }

  function move(stack: HTMLElement, from: DOMRect, to: DOMRect, done: () => void) {
    if (reduced.matches || document.hidden || !from.width || !to.width) { done(); return; }
    const origin = layoutRect(app, previewScale(app));
    const copy = stack.cloneNode(true) as HTMLElement;
    copy.style.removeProperty('visibility');
    copy.classList.add('wonder-flight');
    Object.assign(copy.style, {left:from.x-origin.x+'px', top:from.y-origin.y+'px', width:from.width+'px', height:from.height+'px'});
    app.append(copy);
    const animation = copy.animate([
      {transform:'none'},
      {transform:`translate(${to.x-from.x}px,${to.y-from.y}px) scale(${to.width/from.width},${to.height/from.height})`},
    ], {duration:280, easing:'cubic-bezier(.28,0,.22,1)', fill:'both'});
    function finish() {
      if (flight?.animation !== animation) return;
      flight = undefined;
      copy.remove();
      animation.cancel();
      done();
    }
    flight = {copy, animation, finish};
    animation.onfinish = finish;
  }

  function borrow(tile: HTMLElement, slot: HTMLElement) {
    if (loan?.tile === tile && loan.slot === slot) { settle(); return; }
    reset();
    const version = pending;
    // The player has loaded the artwork, but a newly inserted image may not
    // have adopted its decoded resource until the end of the current task.
    const images = [...tile.querySelectorAll<HTMLImageElement>('.icon-stack img')];
    function start() {
      if (version !== pending || !slot.isConnected || !tile.isConnected) return;
      if (images.some(img => !img.naturalWidth) || !artwork.mask(tile).length) { slot.remove(); return; }
      // The flight replaces the ordinary arrival pulse. Measure at full size.
      tile.classList.remove('born');
      const scale = previewScale(app);
      const from = layoutRect(tile, scale), to = layoutRect(slot, scale);
      const hidden = tile.animate({visibility:['hidden','hidden']}, {fill:'both'});
      loan = {tile, slot, hidden};
      slot.style.visibility = 'hidden';
      move(slot, from, to, () => slot.style.removeProperty('visibility'));
    }
    if (images.every(img => img.complete)) start();
    else {
      slot.style.visibility = 'hidden';
      void Promise.allSettled(images.map(img => img.decode())).then(start);
    }
  }

  function giveBack() {
    pending++;
    if (!loan) return;
    const {tile, slot, hidden} = loan;
    loan = undefined;
    const scale = previewScale(app);
    const from = layoutRect(flight?.copy ?? slot, scale);
    settle();
    slot.style.visibility = 'hidden';
    move(slot, from, layoutRect(tile, scale), () => {
      hidden.cancel();
      if (!signal.aborted) onReturn();
    });
  }

  function pickupAt(event: PointerEvent) {
    if (!loan || event.target !== loan.slot) return;
    // The band fits the artwork inside a square. Exclude the empty margins
    // so the same point on a wide or tall piece stays under the pointer.
    const slot = loan.slot.getBoundingClientRect(), tile = loan.tile.getBoundingClientRect();
    const scale = Math.min(slot.width / tile.width, slot.height / tile.height);
    const width = tile.width * scale, height = tile.height * scale;
    const bounds = new DOMRect(slot.x + (slot.width - width) / 2, slot.y + (slot.height - height) / 2, width, height);
    if (event.clientX < bounds.left || event.clientX > bounds.right || event.clientY < bounds.top || event.clientY > bounds.bottom) return;
    return {tile:loan.tile, bounds};
  }

  app.addEventListener('pointerdown', () => { if (!loan) settle(); }, {capture:true, signal});
  window.addEventListener('resize', settle, {signal});
  reduced.addEventListener('change', settle, {signal});
  document.addEventListener('visibilitychange', settle, {signal});
  signal.addEventListener('abort', reset, {once:true});
  return {borrow, giveBack, pickupAt, reset, settle, get moving() { return !!flight; }};
}
