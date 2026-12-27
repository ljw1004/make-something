import {blurBackdrop, clampLuminance, luminance, type Ink} from './backdrop-contrast.ts';
import {layoutRect, previewScale} from './device-preview.ts';

type ImageRegion = [x: number, y: number, width: number, height: number];

interface SceneSample {
  layers: HTMLImageElement[];
  source: ImageRegion;
  destination: ImageRegion;
}

export function sceneSample(page: HTMLElement, panel: DOMRect, scale: number, margin: number): SceneSample | undefined {
  const art = page.querySelector<HTMLImageElement>('.scene-art');
  if (!art?.complete || !art.naturalWidth) return;
  const frame = art.parentElement!;
  const scene = layoutRect(frame, scale);
  const left = Math.max(panel.left - margin, scene.left);
  const top = Math.max(panel.top - margin, scene.top);
  const right = Math.min(panel.right + margin, scene.right);
  const bottom = Math.min(panel.bottom + margin, scene.bottom);
  if (left >= right || top >= bottom) return;
  const image = layoutRect(art, scale);
  const fit = Math.max(image.width / art.naturalWidth, image.height / art.naturalHeight);
  // All layers share the same crop, but their source resolutions may differ.
  const width = art.naturalWidth * fit, height = art.naturalHeight * fit;
  const imageLeft = (image.left + image.right - width) / 2;
  const overlays = [...frame.querySelectorAll<HTMLImageElement>('.scene-overlay img')];
  return {
    layers: [art, ...overlays.filter(layer => layer.complete && layer.naturalWidth)],
    source: [(left - imageLeft) / width, (top - image.top) / height, (right - left) / width, (bottom - top) / height],
    destination: [left - panel.left + margin, top - panel.top + margin, right - left, bottom - top],
  };
}

export interface GoalFootprint {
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

export function tintBackdrop({data, width, height}: ImageData, footprints: GoalFootprint[],
  reading?: {ink?: Ink; textBehind: boolean}): Ink {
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
  const ink = reading?.ink ?? (lift <= darken ? 'dark' : 'light');
  if (reading?.textBehind) return ink;
  const tint = ink === 'dark' ? [255, 246, 229] : reading ? [0, 0, 0] : [109, 119, 115];
  const amount = reading ? .4 : .05;
  for (let i = 0; i < data.length; i += 4) {
    for (let channel = 0; channel < 3; channel++) data[i + channel] = data[i + channel] * (1 - amount) + tint[channel] * amount;
  }
  const feather = reading ? 12 : 5;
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
    data[offset + 3] = 255;
    const value = luminance(data, offset);
    clampLuminance(data, offset, ink, ink === 'dark' ? value + correction[pixel] : value - correction[pixel]);
  }
  return ink;
}

/** Sample the scenery only, so objects can pass over the goals without changing their ink. */
export function watchGoalContrast(surface: HTMLElement, signal: AbortSignal, afterRefresh: () => void) {
  const sample = document.createElement('canvas');
  const painter = sample.getContext('2d', {willReadFrequently: true});
  const samples = new WeakMap<HTMLCanvasElement, string>();
  let frame = 0;
  function refresh() {
    const viewport = surface.querySelector<HTMLElement>('.viewport');
    const pages = viewport?.querySelector('.scene-layer')?.children;
    if (!viewport?.clientWidth || !pages) return;
    // The two adjacent viewport slots travel together, even with fitted artwork.
    const position = viewport.scrollLeft / viewport.clientWidth;
    const scale = previewScale(surface);
    for (let index = Math.floor(position); index <= Math.ceil(position); index++) {
      const page = pages[index] as HTMLElement | undefined;
      const canvas = page?.querySelector<HTMLCanvasElement>('.objective-backdrop');
      if (page && canvas) paint(page, canvas, scale);
    }
    afterRefresh();
  }
  function paint(page: HTMLElement, canvas: HTMLCanvasElement, scale: number) {
    if (!painter) return;
    const panel = layoutRect(canvas, scale);
    if (!panel.width || !panel.height) return;
    const resolution = Math.min(1, 320 / panel.width);
    const margin = Math.max(1, Math.round(2.5 * resolution));
    const padding = margin / resolution;
    const width = Math.ceil(panel.width * resolution), height = Math.ceil(panel.height * resolution);
    const scene = sceneSample(page, panel, scale, padding);
    const footprints = goalFootprints(canvas, scale, resolution, margin);
    const signature = JSON.stringify([width, height, footprints, scene?.layers.map(layer => layer.currentSrc),
      scene?.source, scene?.destination.map(value => Math.round(value * 4) / 4)]);
    if (samples.get(canvas) === signature) return;
    samples.set(canvas, signature);
    const output = canvas.getContext('2d');
    if (!output) return;
    try {
      if (scene) {
        sample.width = width + margin * 2; sample.height = height + margin * 2;
        painter.fillStyle = '#000';
        painter.fillRect(0, 0, sample.width, sample.height);
        const [x, y, w, h] = scene.source;
        const [left, top, drawnWidth, drawnHeight] = scene.destination;
        for (const layer of scene.layers) {
          painter.drawImage(layer, x * layer.naturalWidth, y * layer.naturalHeight, w * layer.naturalWidth, h * layer.naturalHeight,
            left * resolution, top * resolution, drawnWidth * resolution, drawnHeight * resolution);
        }
        const pixels = painter.getImageData(0, 0, sample.width, sample.height);
        blurBackdrop(pixels, margin);
        const ink = tintBackdrop(pixels, footprints);
        painter.putImageData(pixels, 0, 0);
        output.drawImage(sample, margin, margin, width, height, 0, 0, canvas.width, canvas.height);
        page.dataset.goalInk = ink;
        return;
      }
    } catch (error) {
      if (!(error instanceof DOMException) || error.name !== 'SecurityError') throw error;
    }
    output.clearRect(0, 0, canvas.width, canvas.height);
    delete page.dataset.goalInk;
  }
  function schedule() {
    if (signal.aborted || frame) return;
    frame = requestAnimationFrame(() => { frame = 0; refresh(); });
  }
  surface.addEventListener('load', schedule, {capture: true, signal});
  surface.addEventListener('scroll', schedule, {capture: true, signal});
  signal.addEventListener('abort', () => cancelAnimationFrame(frame), {once: true});
  function prepare(page: HTMLElement) {
    const canvas = page.querySelector<HTMLCanvasElement>('.objective-backdrop');
    if (canvas) paint(page, canvas, previewScale(surface));
  }
  return {schedule, prepare};
}
