import type {Point} from '../story/coordinates.ts';
import {containsPoint, type HotspotRegion} from './hotspot-view.ts';
import type {BoardRect} from './board-geometry.ts';

const threshold = .3;
const shortSlide = 16;
const returnDistance = 32;
const aimRadius = .21;
const preferredTravel = .8;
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
      while (x < maskSize && pixels[(y * maskSize + x) * 4 + 3] > 0) x++;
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

  mask(tile: HTMLElement): BoardRect[] {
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

// Keep the centre in the station. Fitting a large tile against a board edge
// can already leave its centre outside. In that case keep the nearest point in.
function stationAnchor(rect: BoardRect, station: HotspotRegion): Point {
  const x = rect.x + rect.width / 2, y = rect.y + rect.height / 2;
  if (!station.circular) return {
    x:Math.max(station.x, Math.min(x, station.x + station.width)),
    y:Math.max(station.y, Math.min(y, station.y + station.height)),
  };
  const cx = station.x + station.width / 2, cy = station.y + station.height / 2;
  const scale = Math.min(1, station.width / 2 / Math.hypot(x - cx, y - cy));
  return {x:cx + (x - cx) * scale, y:cy + (y - cy) * scale};
}

function availableTravel(rect: BoardRect, bounds: BoardRect, limit: number, ux: number, uy: number, station?: HotspotRegion) {
  const toEdge = (u: number, low: number, high: number) =>
    Math.abs(u) < 1e-9 ? Infinity : (u > 0 ? high : low) / u;
  let hi = Math.min(limit, toEdge(ux, bounds.x - rect.x, bounds.x + bounds.width - rect.x - rect.width),
    toEdge(uy, bounds.y - rect.y, bounds.y + bounds.height - rect.y - rect.height));
  if (!station || hi <= 0) return hi;
  const anchor = stationAnchor(rect, station);
  const inside = (d: number) => containsPoint(station, {x:anchor.x + d * ux, y:anchor.y + d * uy});
  if (inside(hi)) return hi;
  let lo = 0;
  while (hi - lo > .01) {
    const mid = (lo + hi) / 2;
    if (inside(mid)) lo = mid;
    else hi = mid;
  }
  return lo;
}

interface Receiver {shape: Shape; initial: number; goal: number}

function uncover(upper: Shape, receiver: Receiver, ux: number, uy: number, max: number) {
  const {shape, initial, goal} = receiver;
  const covered = (d: number) => coveredArea(upper, shape, d * ux, d * uy);
  // A cutout can uncover the receiver and then cover it again along the same ray.
  const steps = 8;
  let lo = 0, area = initial;
  for (let step = 1; step <= steps; step++) {
    let hi = max * step / steps;
    area = covered(hi);
    if (area > goal) { lo = hi; continue; }
    while (hi - lo > .01) {
      const mid = (lo + hi) / 2;
      if (covered(mid) > goal) lo = mid;
      else hi = mid;
    }
    return {travel:hi, excess:0};
  }
  // If the travel limit leaves the smaller drawing buried, acknowledge
  // the attempt without pushing a large piece needlessly far.
  const travel = area < initial - 1e-6 ? max : Math.min(max, shortSlide);
  return {travel, excess:(travel === max ? area : covered(travel)) - goal};
}

/** All lengths are in the destination scene. Only measure artwork near the drop. */
export function slipDrop(moved: Tile, others: Tile[], bounds: BoardRect, back: Point, hotspot?: HotspotRegion, pointer?: Point): Point | undefined {
  const rect = moved.rect;
  const maxReach = Math.min(rect.width, rect.height);
  const reach = {x:rect.x - maxReach, y:rect.y - maxReach, width:rect.width + 2 * maxReach, height:rect.height + 2 * maxReach};
  const nearby = others.filter(item => overlap(reach, item.rect, 0, 0));
  if (!hotspot && !nearby.some(item => overlap(rect, item.rect, 0, 0))) return;
  const upper = shape(rect, moved.mask());
  const neighbours = nearby.map(item => {
    const lower = shape(item.rect, item.mask());
    return {shape:lower, initial:coveredArea(upper, lower, 0, 0), goal:threshold * Math.min(upper.area, lower.area)};
  });
  let target: Receiver | undefined, closest = Infinity, feedback = 0;
  for (const item of neighbours) {
    if (!item.initial) continue;
    const b = item.shape.rect, cx = b.x + b.width / 2, cy = b.y + b.height / 2;
    const distance = Math.hypot(rect.x + rect.width / 2 - cx, rect.y + rect.height / 2 - cy);
    const smaller = Math.min(maxReach, b.width, b.height);
    // A finger can aim a long piece at a receiver while the tile centres
    // remain far apart. Require painted contact even for a direct hit.
    const aimed = pointer && Math.hypot((pointer.x - cx) / b.width, (pointer.y - cy) / b.height) <= aimRadius;
    if (aimed || distance <= smaller / 8) feedback = Math.max(feedback, Math.min(smaller, returnDistance));
    if (item.initial > item.goal && distance < closest) {
      target = item;
      closest = distance;
    }
  }

  // Keep a longer separation, but don't let barely crossing 30% turn
  // a recognised attempt into a fraction of a pixel of movement.
  const limit = target ? Math.min(maxReach, target.shape.rect.width, target.shape.rect.height) : maxReach;
  const minimum = Math.min(limit, feedback || (hotspot ? shortSlide : 0));
  const ordinary = target && findSlide(upper, neighbours, bounds, back, hotspot, limit, target);
  if (!minimum || (ordinary && ordinary.travel >= minimum)) return ordinary?.position;
  const response = findSlide(upper, neighbours, bounds, back, hotspot, minimum);
  return ordinary && (!response || ordinary.travel >= response.travel) ? ordinary.position : response?.position;
}

function findSlide(upper: Shape, neighbours: Receiver[], bounds: BoardRect, back: Point,
    hotspot: HotspotRegion | undefined, limit: number, target?: Receiver) {
  const {rect} = upper;
  const backAngle = Math.atan2(back.y, back.x);
  const angles = [backAngle, ...Array.from({length:32}, (_, n) => n * Math.PI / 16)];
  let best: {position: Point; travel: number; excess: number; extended: boolean; occupied: number; alignment: number} | undefined;
  for (const angle of angles) {
    const ux = Math.cos(angle), uy = Math.sin(angle);
    const max = availableTravel(rect, bounds, limit, ux, uy, hotspot);
    if (max <= 0) continue;
    const {travel, excess} = target ? uncover(upper, target, ux, uy, max) : {travel:max, excess:limit - max};
    // Preserve ordinary slides on crowded boards. Use the last fifth of a
    // tile only when no shorter route achieves the desired separation.
    const extended = !!target && travel > preferredTravel * limit;
    if (best && excess > best.excess + 1e-6) continue;
    const dx = travel * ux, dy = travel * uy;
    // For a return, any direction that keeps existing overlap within its
    // allowance is equally clear. This lets the pickup direction win.
    const occupied = neighbours.reduce((sum, item) => {
      if (item === target) return sum;
      const allowed = target ? 0 : Math.min(item.initial, item.goal);
      return sum + Math.max(0, coveredArea(upper, item.shape, dx, dy) - allowed);
    }, 0);
    const alignment = Math.cos(angle - backAngle);
    if (best && Math.abs(excess - best.excess) <= 1e-6) {
      if (extended !== best.extended) {
        if (extended) continue;
      } else if (Math.abs(occupied - best.occupied) > 1e-6) {
        if (occupied > best.occupied) continue;
      } else if (alignment <= best.alignment) continue;
    }
    best = {position:{x:rect.x + dx, y:rect.y + dy}, travel, excess, extended, occupied, alignment};
  }
  return best;
}
