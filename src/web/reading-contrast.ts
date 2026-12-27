import {blurBackdrop, type Ink} from './backdrop-contrast.ts';
import {layoutRect, previewScale} from './device-preview.ts';
import {sceneSample, tintBackdrop, type GoalFootprint} from './goal-contrast.ts';

function footprints(band: HTMLElement, factor: number, margin: number) {
  const box = band.getBoundingClientRect(), range = document.createRange();
  const areas: GoalFootprint[] = [];
  for (const part of band.querySelectorAll('.reading-text,.intro-goals,.reading-close,.chapter-actions,.wonder-actions,.dialog-actions')) {
    const clip = part.getBoundingClientRect();
    function add(rect: DOMRect, done: boolean) {
      const left = Math.max(rect.left, clip.left), top = Math.max(rect.top, clip.top);
      const right = Math.min(rect.right, clip.right), bottom = Math.min(rect.bottom, clip.bottom);
      if (right <= left || bottom <= top) return;
      areas.push({
        left: Math.floor((left-box.left)*factor)+margin-1, top: Math.floor((top-box.top)*factor)+margin-1,
        right: Math.ceil((right-box.left)*factor)+margin+1, bottom: Math.ceil((bottom-box.top)*factor)+margin+1, done,
      });
    }
    const walker = document.createTreeWalker(part, NodeFilter.SHOW_TEXT);
    while (walker.nextNode()) {
      const node = walker.currentNode;
      if (!node.textContent?.trim() || node.parentElement?.closest('.sr-only,.restart-options')) continue;
      range.selectNodeContents(node);
      for (const rect of range.getClientRects()) add(rect, !!node.parentElement?.closest('.done'));
    }
    for (const mark of part.querySelectorAll('svg,.goal-checkbox')) add(mark.getBoundingClientRect(), !!mark.closest('.done'));
  }
  return areas;
}

/** Unlike the board checklist, a reopened reading sits over pieces as well as scenery. */
export function watchReadingContrast(surface: HTMLElement, layer: HTMLElement, page: () => HTMLElement | null, signal: AbortSignal) {
  const sample = document.createElement('canvas');
  const ctx = sample.getContext('2d', {willReadFrequently:true});
  let active: HTMLDialogElement | undefined, frame = 0;
  const resize = new ResizeObserver(schedule);

  function paint(canvas: HTMLCanvasElement, scene: HTMLElement, ink?: Ink) {
    const band = canvas.parentElement!, scale = previewScale(layer);
    const box = layoutRect(canvas, scale);
    const output = canvas.getContext('2d');
    if (!ctx || !output || !box.width || !box.height) return;
    const panel = surface.querySelector(`.chapter-panel[data-chapter="${scene.dataset.chapter}"]`);
    const pieces = [...panel?.querySelectorAll<HTMLElement>('.thing,.hotspot') ?? []]
      .filter(piece => getComputedStyle(piece).visibility !== 'hidden')
      .map(piece => {
        const stack = piece.querySelector('.icon-stack');
        return {piece, stack, rect:layoutRect(stack ?? piece, scale)};
      });
    const textBehind = pieces.some(({piece, stack, rect}) => !stack && !piece.classList.contains('hotspot-icon')
      && rect.bottom > box.top && rect.top < box.bottom && rect.right > box.left && rect.left < box.right);
    band.toggleAttribute('data-over-text', textBehind);
    const width = Math.min(Math.ceil(box.width * .75), 540);
    const res = width / box.width;
    const radius = Math.max(1, Math.round((textBehind ? 8 : 5) * Math.sqrt(3) * res));
    const padding = radius / res;
    const height = Math.ceil(box.height * res);
    sample.width = width + radius * 2; sample.height = height + radius * 2;
    ctx.fillStyle = '#000';
    ctx.fillRect(0, 0, sample.width, sample.height);
    ctx.scale(res, res);
    const background = sceneSample(scene, box, scale, padding);
    if (background) {
      const [x,y,w,h] = background.source;
      for (const image of background.layers) {
        ctx.drawImage(image, x*image.naturalWidth, y*image.naturalHeight,
          w*image.naturalWidth, h*image.naturalHeight, ...background.destination);
      }
    }
    pieces.sort((a,b) => Number(a.piece.style.zIndex) - Number(b.piece.style.zIndex));
    // Choose ink from the scene. Over text cards the stronger, uniform CSS
    // tint protects contrast even where a white card meets dark scenery.
    for (const {stack, rect} of pieces) {
      if (rect.bottom < box.top-padding || rect.top > box.bottom+padding) continue;
      const x = rect.x-box.x+padding, y = rect.y-box.y+padding;
      if (stack) {
        for (const image of stack.querySelectorAll('img')) {
          if (image.complete && image.naturalWidth) ctx.drawImage(image, x, y, rect.width, rect.height);
        }
      }
    }
    try {
      // Extend the visible edges into the blur margin instead of sampling
      // black beyond the screen and drawing a dark seam along each side.
      ctx.resetTransform();
      ctx.drawImage(sample, radius, 0, 1, sample.height, 0, 0, radius, sample.height);
      ctx.drawImage(sample, radius+width-2, 0, 1, sample.height, radius+width-1, 0, radius+1, sample.height);
      if (band.classList.contains('reading-footer')) {
        ctx.drawImage(sample, 0, radius+height-2, sample.width, 1, 0, radius+height-1, sample.width, radius+1);
      }
      const pixels = ctx.getImageData(0, 0, sample.width, sample.height);
      blurBackdrop(pixels, radius);
      band.dataset.ink = tintBackdrop(pixels, footprints(band, res / scale, radius), {ink, textBehind});
      canvas.hidden = textBehind;
      if (textBehind) return;
      canvas.width = width; canvas.height = height;
      output.putImageData(pixels, -radius, -radius);
    } catch (error) {
      if (!(error instanceof DOMException) || error.name !== 'SecurityError') throw error;
      output.clearRect(0, 0, canvas.width, canvas.height);
      delete band.dataset.ink;
    }
  }

  function refresh() {
    frame = 0;
    if (!active) return;
    const scene = page();
    if (!scene) return;
    const ink = active.querySelector('.intro-goals') ? (scene.dataset.goalInk === 'dark' ? 'dark' : 'light') : undefined;
    for (const canvas of active.querySelectorAll<HTMLCanvasElement>('.reading-backdrop')) paint(canvas, scene, ink);
  }
  function schedule() {
    if (active && !frame) frame = requestAnimationFrame(refresh);
  }
  function stop() {
    resize.disconnect();
    cancelAnimationFrame(frame);
    frame = 0;
    active = undefined;
  }
  function start(dialog: HTMLDialogElement) {
    stop();
    if (!dialog.querySelector('.reading-band')) return;
    active = dialog;
    for (const part of dialog.querySelectorAll('.reading-band,.reading-footer,.reading-text,.intro-goals')) resize.observe(part);
    schedule();
  }
  for (const element of [layer, surface]) element.addEventListener('load', schedule, {capture:true, signal});
  layer.addEventListener('scroll', schedule, {capture:true, signal});
  signal.addEventListener('abort', stop, {once:true});
  return {start, stop, schedule};
}
