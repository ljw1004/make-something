import {previewScale} from './device-preview.ts';
import {blurBackdrop, clampLuminance, luminance, type Ink} from './backdrop-contrast.ts';

const normalTextContrast = 4.5;
interface Box { left: number; top: number; right: number; bottom: number }

function visibleText(element: HTMLElement, clip: DOMRect, image: DOMRect): Box[] {
  const walker = document.createTreeWalker(element, NodeFilter.SHOW_TEXT);
  const range = document.createRange();
  const boxes: Box[] = [];
  for (let node = walker.nextNode() as Text | null; node; node = walker.nextNode() as Text | null) {
    if (!node.data.trim()) continue;
    range.selectNodeContents(node);
    const rects = range.getClientRects();
    for (const rect of rects) {
      const left = Math.max(rect.left, clip.left, image.left) - image.left;
      const top = Math.max(rect.top, clip.top, image.top) - image.top;
      const right = Math.min(rect.right, clip.right, image.right) - image.left;
      const bottom = Math.min(rect.bottom, clip.bottom, image.bottom) - image.top;
      if (right > left && bottom > top) boxes.push({left, top, right, bottom});
    }
  }
  return boxes;
}

const floorForBlack = normalTextContrast * 0.05 - 0.05;
const ceilingForWhite = 1.05 / normalTextContrast - 0.05;

function chooseInk({width, data}: ImageData, lines: Box[]): Ink {
  let dark = 0, light = 0, total = 0, count = 0;
  for (const line of lines) {
    for (let y = line.top; y < line.bottom; y++) {
      for (let x = line.left; x < line.right; x++) {
        const value = luminance(data, (y * width + x) * 4);
        if (value >= floorForBlack) dark++;
        if (value <= ceilingForWhite) light++;
        total += value;
        count++;
      }
    }
  }
  const equalContrast = Math.sqrt(1.05 * 0.05) - 0.05;
  return dark > light || dark === light && total > equalContrast * count ? 'dark' : 'light';
}

function correctContrast({data}: ImageData, ink: Ink) {
  for (let i = 0; i < data.length; i += 4) {
    data[i + 3] = 0; // The line footprints below supply the opacity.
    clampLuminance(data, i, ink, ink === 'dark' ? floorForBlack : ceilingForWhite);
  }
}

function featherLines({width, height, data}: ImageData, lines: Box[], feather: number) {
  for (const line of lines) {
    const left = Math.max(0, line.left - feather), right = Math.min(width, line.right + feather);
    const top = Math.max(0, line.top - feather), bottom = Math.min(height, line.bottom + feather);
    for (let y = top; y < bottom; y++) {
      const dy = Math.max(0, line.top - y, y + 1 - line.bottom);
      for (let x = left; x < right; x++) {
        const dx = Math.max(0, line.left - x, x + 1 - line.right);
        const opacity = 1 - Math.hypot(dx, dy) / feather;
        const alpha = (y * width + x) * 4 + 3;
        data[alpha] = Math.max(data[alpha], opacity * 255);
      }
    }
  }
}

function paintBackdrop(context: CanvasRenderingContext2D, art: HTMLImageElement, image: DOMRect,
  clip: DOMRect, canvas: HTMLCanvasElement, text: Box[]): Ink {
  const scale = Math.max(image.width / art.naturalWidth, image.height / art.naturalHeight);
  const cropX = (art.naturalWidth - image.width / scale) / 2;
  const resolution = Math.min(1, 800 / image.width);
  const cssScale = previewScale(canvas) * resolution;
  const feather = Math.max(1, Math.round(8 * cssScale));
  // A box with this radius approximates the previous 3 CSS pixel blur.
  const radius = Math.round(3 * Math.sqrt(3) * cssScale);
  const margin = radius + feather;
  const lines = text.map(({left, top, right, bottom}) => ({
    left: Math.floor(left * resolution), top: Math.floor(top * resolution),
    right: Math.ceil(right * resolution), bottom: Math.ceil(bottom * resolution),
  }));
  const left = Math.max(0, Math.min(...lines.map(rect => rect.left)) - margin);
  const top = Math.max(0, Math.min(...lines.map(rect => rect.top)) - margin);
  const right = Math.min(Math.ceil(image.width * resolution), Math.max(...lines.map(rect => rect.right)) + margin);
  const bottom = Math.min(Math.ceil(image.height * resolution), Math.max(...lines.map(rect => rect.bottom)) + margin);
  const width = right - left, height = bottom - top;
  canvas.width = width;
  canvas.height = height;
  // Match the cover's center/top object positioning and include enough
  // surrounding art to estimate the blur at every line edge.
  const factor = resolution * scale;
  context.drawImage(art, cropX + left / factor, top / factor, width / factor, height / factor, 0, 0, width, height);
  const pixels = context.getImageData(0, 0, width, height);
  const localLines = lines.map(box => ({
    left: box.left - left, top: box.top - top, right: box.right - left, bottom: box.bottom - top,
  }));
  blurBackdrop(pixels, radius);
  const ink = chooseInk(pixels, localLines);
  correctContrast(pixels, ink);
  featherLines(pixels, localLines, feather);
  context.putImageData(pixels, 0, 0);
  canvas.style.left = `${(left - (clip.left - image.left) * resolution) / cssScale}px`;
  canvas.style.top = `${(top - (clip.top - image.top) * resolution) / cssScale}px`;
  canvas.style.width = `${width / cssScale}px`;
  canvas.style.height = `${height / cssScale}px`;
  return ink;
}

export function watchCarouselContrast(frame: HTMLElement) {
  const blocked = new WeakMap<HTMLImageElement, string>();
  const refresh = (preview?: HTMLImageElement) => {
    // Rectangles during a story's 3D turn are projected out of scene space.
    if (frame.parentElement?.querySelector('.collection-opening.zooming')) return;
    if (frame.dataset.storyFlip && frame.dataset.storyFlip !== 'waiting') return;
    for (const slide of frame.querySelectorAll<HTMLElement>('.carousel-slide:not([hidden])')) {
      const cover = slide.querySelector<HTMLImageElement>('.carousel-art');
      const art = preview ?? cover;
      // A slow full-size image can outlast the opening. Preserve the preview's
      // contrast until the decoded replacement can supply its own.
      if (!preview && cover?.style.backgroundImage && slide.dataset.ink) continue;
      const description = slide.querySelector<HTMLElement>('.carousel-description');
      const canvas = slide.querySelector<HTMLCanvasElement>('.carousel-description-backdrop');
      if (!description || !canvas) continue;
      const clip = description.getBoundingClientRect();
      const image = cover?.getBoundingClientRect() ?? clip;
      const text = visibleText(description, clip, image);
      const context = canvas.getContext('2d', {willReadFrequently: true});
      if (!context || !text.length || !art?.complete || !art.naturalWidth || blocked.get(art) === art.currentSrc) {
        canvas.hidden = true;
        delete slide.dataset.ink;
        continue;
      }
      try {
        slide.dataset.ink = paintBackdrop(context, art, image, clip, canvas, text);
        canvas.hidden = false;
      } catch (error) {
        // A remote cover without pixel-read permission still displays normally.
        if (!(error instanceof DOMException) || error.name !== 'SecurityError') throw error;
        blocked.set(art, art.currentSrc);
        canvas.hidden = true;
        delete slide.dataset.ink;
      }
    }
  };

  let pending = 0;
  function schedule() {
    if (pending) return;
    pending = requestAnimationFrame(() => { pending = 0; refresh(); });
  }
  const resize = new ResizeObserver(schedule);
  resize.observe(frame);
  frame.querySelectorAll('.carousel-description').forEach(label => resize.observe(label));
  frame.addEventListener('load', schedule, true);
  frame.addEventListener('scroll', schedule, true);
  return {refresh, schedule};
}
