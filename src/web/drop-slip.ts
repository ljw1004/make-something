import type {Point} from '../story/coordinates.ts';
import {containsPoint, type HotspotRegion} from './hotspot-view.ts';
import type {BoardRect} from './board-geometry.ts';

const threshold = .3;
const travelFraction = .8;
const maskSize = 32;
const fullTile = [{x:0, y:0, width:1, height:1}];

// Merge matching runs on adjacent rows. Solid rectangular art becomes one rectangle.
function silhouette(pixels: Uint8ClampedArray): BoardRect[] {
  const rectangles: BoardRect[] = [];
  let previous = new Map<number, BoardRect>();
  for (let y = 0; y < maskSize; y++) {
    const row = new Map<number, BoardRect>();
    for (let x = 0; x < maskSize;) {
      const start = x;
      while (x < maskSize && pixels[(y * maskSize + x) * 4 + 3] >= 128) x++;
      if (x === start) { x++; continue; }
      const key = start * (maskSize + 1) + x;
      const run = previous.get(key) ?? {x:start / maskSize, y:y / maskSize, width:(x - start) / maskSize, height:0};
      if (!run.height) rectangles.push(run);
      run.height += 1 / maskSize;
      row.set(key, run);
    }
    previous = row;
  }
  return rectangles;
}

export class SlipArtwork {
  private masks = new Map<string, BoardRect[]>();

  mask(tile: HTMLElement, useTileOutline: boolean): BoardRect[] {
    if (useTileOutline) return fullTile;
    const layers = [...tile.querySelectorAll<HTMLImageElement>('.icon-stack img')];
    if (!layers.length) return fullTile;
    const key = JSON.stringify(layers.map(layer => layer.currentSrc || layer.src));
    const cached = this.masks.get(key);
    if (cached) return cached;
    if (layers.some(layer => !layer.complete || !layer.naturalWidth)) return fullTile;
    const canvas = document.createElement('canvas');
    canvas.width = canvas.height = maskSize;
    const ctx = canvas.getContext('2d');
    if (!ctx) return fullTile;
    let mask = fullTile;
    try {
      for (const layer of layers) ctx.drawImage(layer, 0, 0, maskSize, maskSize);
      mask = silhouette(ctx.getImageData(0, 0, maskSize, maskSize).data);
    } catch { /* Use the tile's hit rectangle when artwork pixels are unavailable. */ }
    this.masks.set(key, mask);
    return mask;
  }
}

function shape(rect: BoardRect, mask: BoardRect[]) {
  const parts = mask.map(part => ({
    x: rect.x + part.x * rect.width, y: rect.y + part.y * rect.height,
    width: part.width * rect.width, height: part.height * rect.height,
  }));
  const area = parts.reduce((sum, part) => sum + part.width * part.height, 0);
  return {rect, parts, area};
}

type Shape = ReturnType<typeof shape>;
interface Tile {rect: BoardRect; mask(): BoardRect[]}

function overlap(a: BoardRect, b: BoardRect, dx: number, dy: number) {
  const w = Math.min(a.x + dx + a.width, b.x + b.width) - Math.max(a.x + dx, b.x);
  if (w <= 0) return 0;
  const h = Math.min(a.y + dy + a.height, b.y + b.height) - Math.max(a.y + dy, b.y);
  return w * Math.max(0, h);
}

function coveredArea(upper: Shape, lower: Shape, dx: number, dy: number) {
  if (!overlap(upper.rect, lower.rect, dx, dy)) return 0;
  let area = 0;
  for (const a of upper.parts) {
    for (const b of lower.parts) {
      // Parts are ordered by their first row.
      if (b.y >= a.y + dy + a.height) break;
      if (b.y + b.height > a.y + dy) area += overlap(a, b, dx, dy);
    }
  }
  return area;
}

/** All lengths are in the destination scene. Only measure artwork near the drop. */
export function slipDrop(moved: Tile, others: Tile[], bounds: BoardRect, back: Point, hotspot?: HotspotRegion): Point | undefined {
  const rect = moved.rect;
  const maxReach = travelFraction * Math.min(rect.width, rect.height);
  const reach = {x:rect.x - maxReach, y:rect.y - maxReach, width:rect.width + 2 * maxReach, height:rect.height + 2 * maxReach};
  const nearby = others.filter(item => overlap(reach, item.rect, 0, 0));
  if (!nearby.some(item => overlap(rect, item.rect, 0, 0))) return;
  const upper = shape(rect, moved.mask());
  const neighbours = nearby.map(item => shape(item.rect, item.mask()));
  let target: Shape | undefined, closest = Infinity;
  for (const item of neighbours) {
    if (!item.area || coveredArea(upper, item, 0, 0) < threshold * item.area) continue;
    const distance = Math.hypot(rect.x - item.rect.x + (rect.width - item.rect.width) / 2,
      rect.y - item.rect.y + (rect.height - item.rect.height) / 2);
    if (distance < closest) { target = item; closest = distance; }
  }
  if (!target) return;
  const limit = Math.min(maxReach, travelFraction * Math.min(target.rect.width, target.rect.height));
  const goal = threshold * target.area;
  if (coveredArea(upper, target, 0, 0) <= goal) return;

  const backAngle = Math.atan2(back.y, back.x);
  const angles = [backAngle, ...Array.from({length:32}, (_, n) => n * Math.PI / 16)];
  let best: {position: Point; occupied: number; alignment: number} | undefined;
  for (const angle of angles) {
    const ux = Math.cos(angle), uy = Math.sin(angle);
    const toEdge = (u: number, low: number, high: number) =>
      Math.abs(u) < 1e-9 ? Infinity : (u > 0 ? high : low) / u;
    const max = Math.min(limit, toEdge(ux, bounds.x - rect.x, bounds.x + bounds.width - rect.x - rect.width),
      toEdge(uy, bounds.y - rect.y, bounds.y + bounds.height - rect.y - rect.height));
    if (max <= 0) continue;
    // A cutout can uncover the receiver and then cover it again along the same ray.
    const steps = 8;
    let lo = 0;
    for (let step = 1; step <= steps; step++) {
      let hi = max * step / steps;
      if (coveredArea(upper, target, hi * ux, hi * uy) > goal) { lo = hi; continue; }
      while (hi - lo > .01) {
        const mid = (lo + hi) / 2;
        if (coveredArea(upper, target, mid * ux, mid * uy) > goal) lo = mid;
        else hi = mid;
      }
      const dx = hi * ux, dy = hi * uy;
      const position = {x:rect.x + dx, y:rect.y + dy};
      if (hotspot && !containsPoint(hotspot, {x:position.x + rect.width / 2, y:position.y + rect.height / 2})) break;
      const occupied = neighbours.reduce((sum, item) => sum + (item === target ? 0 : coveredArea(upper, item, dx, dy)), 0);
      const alignment = Math.cos(angle - backAngle);
      if (!best || occupied < best.occupied - 1e-6 ||
          (Math.abs(occupied - best.occupied) <= 1e-6 && alignment > best.alignment)) {
        best = {position, occupied, alignment};
      }
      break;
    }
  }
  return best?.position;
}
