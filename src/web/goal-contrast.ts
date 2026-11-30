import {blurBackdrop, clampLuminance, luminance, type Ink} from './backdrop-contrast.ts';
import {layoutRect, previewScale} from './device-preview.ts';

type ImageRegion = [x: number, y: number, width: number, height: number];

interface SceneSample {
  art: HTMLImageElement;
  source: ImageRegion;
  destination: ImageRegion;
}

function sceneSamples(viewport: HTMLElement, panel: DOMRect, scale: number, margin: number): SceneSample[] {
  const frame = layoutRect(viewport, scale);
  const moving = viewport.classList.contains('chapter-motion');
  const inset = moving
    ? parseFloat(getComputedStyle(viewport).getPropertyValue('--chapter-motion-inset')) || 0 : 0;
  const selector = moving
    ? '.scene-panel.chapter-motion-panel > .scene-art' : '.scene-panel > .scene-art';
  const samples: SceneSample[] = [];
  for (const art of viewport.querySelectorAll<HTMLImageElement>(selector)) {
    if (!art.complete || !art.naturalWidth) continue;
    const scene = layoutRect(art.parentElement!, scale);
    const left = Math.max(panel.left - margin, frame.left + inset, scene.left);
    const top = Math.max(panel.top - margin, frame.top, scene.top);
    const right = Math.min(panel.right + margin, frame.right - inset, scene.right);
    const bottom = Math.min(panel.bottom + margin, frame.bottom, scene.bottom);
    if (left >= right || top >= bottom) continue;
    const image = layoutRect(art, scale);
    const fit = Math.max(image.width / art.naturalWidth, image.height / art.naturalHeight);
    // The scene uses a center/top crop, clipped to its own chapter frame.
    const imageLeft = (image.left + image.right - art.naturalWidth * fit) / 2;
    samples.push({
      art,
      source: [(left - imageLeft) / fit, (top - image.top) / fit, (right - left) / fit, (bottom - top) / fit],
      destination: [left - panel.left + margin, top - panel.top + margin, right - left, bottom - top],
    });
  }
  return samples;
}

interface GoalFootprint {
  left: number;
  top: number;
  right: number;
  bottom: number;
  done: boolean;
}

function goalFootprints(canvas: HTMLCanvasElement, scale: number, resolution: number, margin: number): GoalFootprint[] {
  const panel = canvas.getBoundingClientRect();
  const clip = canvas.nextElementSibling!.getBoundingClientRect();
  const factor = resolution / scale;
  const footprints: GoalFootprint[] = [];
  const range = document.createRange();
  for (const row of canvas.parentElement!.querySelectorAll('.objective-line')) {
    range.selectNodeContents(row.querySelector('.goal-text') ?? row);
    const boxes = [...range.getClientRects()];
    const checkbox = row.querySelector('.goal-checkbox');
    if (checkbox) boxes.push(checkbox.getBoundingClientRect());
    for (const box of boxes) {
      const left = Math.max(box.left, panel.left, clip.left);
      const top = Math.max(box.top, panel.top, clip.top);
      const right = Math.min(box.right, panel.right, clip.right);
      const bottom = Math.min(box.bottom, panel.bottom, clip.bottom);
      if (left >= right || top >= bottom) continue;
      // A pixel of padding protects text edges during canvas resampling.
      footprints.push({
        left: Math.floor((left - panel.left) * factor) + margin - 1,
        top: Math.floor((top - panel.top) * factor) + margin - 1,
        right: Math.ceil((right - panel.left) * factor) + margin + 1,
        bottom: Math.ceil((bottom - panel.top) * factor) + margin + 1,
        done: row.classList.contains('done'),
      });
    }
  }
  return footprints;
}

function tintBackdrop({data, width, height}: ImageData, footprints: GoalFootprint[]): Ink {
  // Checked goals use muted ink and need its own contrast limits.
  const floor = (done: boolean) => done ? .315 : .225;
  const ceiling = (done: boolean) => done ? .145 : .171;
  let lift = 0, darken = 0;
  for (const {left, top, right, bottom, done} of footprints) {
    for (let y = top; y < bottom; y++) {
      for (let x = left; x < right; x++) {
        const value = luminance(data, (y * width + x) * 4);
        lift += Math.max(0, floor(done) - value);
        darken += Math.max(0, value - ceiling(done));
      }
    }
  }
  const ink = lift <= darken ? 'dark' : 'light';
  const tint = ink === 'dark' ? [255, 246, 229] : [109, 119, 115];
  for (let i = 0; i < data.length; i += 4) {
    for (let channel = 0; channel < 3; channel++) data[i + channel] = data[i + channel] * .95 + tint[channel] * .05;
  }
  const feather = 5;
  const correction = new Float32Array(width * height);
  for (const {left, top, right, bottom, done} of footprints) {
    const limit = ink === 'dark' ? floor(done) : ceiling(done);
    for (let y = Math.max(0, top - feather); y < Math.min(height, bottom + feather); y++) {
      const dy = Math.max(0, top - y, y + 1 - bottom);
      for (let x = Math.max(0, left - feather); x < Math.min(width, right + feather); x++) {
        const dx = Math.max(0, left - x, x + 1 - right);
        const opacity = Math.max(0, 1 - Math.hypot(dx, dy) / feather);
        const pixel = y * width + x;
        const value = luminance(data, pixel * 4);
        const change = ink === 'dark' ? limit - value : value - limit;
        correction[pixel] = Math.max(correction[pixel], change * opacity);
      }
    }
  }
  for (let pixel = 0; pixel < correction.length; pixel++) {
    if (!correction[pixel]) continue;
    const offset = pixel * 4;
    const value = luminance(data, offset);
    clampLuminance(data, offset, ink, ink === 'dark' ? value + correction[pixel] : value - correction[pixel]);
  }
  return ink;
}

/** Sample the scenery only, so objects can pass over the goals without changing their ink. */
export function watchGoalContrast(surface: HTMLElement, signal: AbortSignal) {
  const sample = document.createElement('canvas');
  const painter = sample.getContext('2d', {willReadFrequently: true});
  let previousCanvas: HTMLCanvasElement | undefined, previousSample = '';
  let frame = 0;
  function refresh() {
    const canvas = surface.querySelector<HTMLCanvasElement>('.objective-backdrop');
    const viewport = surface.querySelector<HTMLElement>('.viewport');
    if (!canvas || !viewport || !painter) { previousCanvas = undefined; return; }
    const scale = previewScale(surface);
    const panel = layoutRect(canvas, scale);
    if (!panel.width || !panel.height) return;
    const resolution = Math.min(1, 320 / panel.width);
    const margin = Math.max(1, Math.round(2.5 * resolution));
    const padding = margin / resolution;
    const width = Math.ceil(panel.width * resolution), height = Math.ceil(panel.height * resolution);
    const scenes = sceneSamples(viewport, panel, scale, padding);
    const footprints = goalFootprints(canvas, scale, resolution, margin);
    const signature = JSON.stringify([width, height, footprints, scenes.map(({art, source, destination}) =>
      [art.currentSrc, ...source, ...destination].map(value => typeof value === 'number' ? Math.round(value * 4) / 4 : value))]);
    if (canvas === previousCanvas && signature === previousSample) return;
    previousCanvas = canvas; previousSample = signature;
    const output = canvas.getContext('2d');
    if (!output) return;
    try {
      if (scenes.length) {
        sample.width = width + margin * 2; sample.height = height + margin * 2;
        painter.fillStyle = '#000';
        painter.fillRect(0, 0, sample.width, sample.height);
        for (const {art, source, destination: [left, top, drawnWidth, drawnHeight]} of scenes) {
          painter.drawImage(art, ...source, left * resolution, top * resolution, drawnWidth * resolution, drawnHeight * resolution);
        }
        const pixels = painter.getImageData(0, 0, sample.width, sample.height);
        blurBackdrop(pixels, margin);
        const ink = tintBackdrop(pixels, footprints);
        painter.putImageData(pixels, 0, 0);
        output.drawImage(sample, margin, margin, width, height, 0, 0, canvas.width, canvas.height);
        surface.dataset.goalInk = ink;
        return;
      }
    } catch (error) {
      if (!(error instanceof DOMException) || error.name !== 'SecurityError') throw error;
    }
    output.clearRect(0, 0, canvas.width, canvas.height);
    delete surface.dataset.goalInk;
  }
  function schedule() {
    if (signal.aborted || frame) return;
    frame = requestAnimationFrame(() => { frame = 0; refresh(); });
  }
  surface.addEventListener('load', schedule, {capture: true, signal});
  surface.addEventListener('scroll', schedule, {capture: true, signal});
  signal.addEventListener('abort', () => cancelAnimationFrame(frame), {once: true});
  return schedule;
}
