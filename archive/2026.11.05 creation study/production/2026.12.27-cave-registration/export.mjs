import sharp from 'sharp';
import { join } from 'node:path';

const original = 'archive/2026.11.05 creation study/assets';
const destination = 'stories/creation/assets';
const file = (state) => join(state === 'unlit' ? 'backgrounds' : 'hotspots', 'c25-' + state + '.webp');
const pixels = (state) =>
  sharp(join(original, file(state)))
    .ensureAlpha()
    .raw()
    .toBuffer();
const image = (data, width, height) => sharp(data, { raw: { width, height, channels: 4 } });
const clamp = (n) => Math.min(1, Math.max(0, n));

// Each row maps a contour in the lit scene to the same contour in the original dark scene.
// Coordinates here are background pixels. Outside the mesh keep the original framing.
async function registerDarkCave() {
  const src = await pixels('unlit');
  const out = Buffer.from(src);
  const x = [0, 40, 80, 110, 140, 160, 180, 200, 214, 260, 320, 400, 560, 700, 780];
  // Target y, source y, source x. Follow the rear and front edges separately.
  const rows = [
    [0, 0, x],
    [120, [120, 120, 119, 118, 118, 118, 118, 118, 118, 118, 118, 118, 118, 118, 118], x],
    [250, [250, 249, 248, 248, 248, 248, 248, 248, 248, 248, 248, 248, 248, 248, 248], x],
    [400, [398, 398, 398, 398, 398, 398, 398, 398, 398, 398, 400, 400, 400, 400, 400], x],
    [520, 520, x],
    [
      [650, 660, 680, 690, 700, 706, 710, 715, 720, 710, 710, 710, 710, 710, 710],
      [645, 655, 664, 675, 678, 680, 686, 693, 698, 700, 710, 710, 710, 710, 710],
      [0, 40, 80, 110, 155, 190, 215, 235, 251, 281, 325, 400, 560, 700, 780],
    ],
    [
      [747, 743, 739, 736, 729, 727, 724, 722, 721, 760, 760, 760, 760, 760, 760],
      [727, 724, 726, 722, 711, 708, 703, 701, 700, 750, 760, 760, 760, 760, 760],
      [0, 40, 80, 120, 155, 180, 210, 230, 251, 285, 325, 400, 560, 700, 780],
    ],
    [
      [840, 840, 840, 821, 804, 786, 766, 750, 738, 800, 820, 820, 820, 820, 820],
      [840, 840, 840, 827, 807, 789, 765, 747, 727, 800, 820, 820, 820, 820, 820],
      [0, 40, 80, 110, 144, 164, 192, 224, 245, 275, 320, 400, 560, 700, 780],
    ],
    [860, [860, 860, 860, 860, 860, 860, 860, 860, 860, 859, 859, 858, 859, 859, 859], x],
    [940, 940, x],
  ];
  for (let i = 0; i < x.length - 1; i++) {
    for (let u = x[i]; u < x[i + 1]; u++) {
      const t = (u - x[i]) / (x[i + 1] - x[i]);
      const column = rows.map((row) => row.map((v) => (Array.isArray(v) ? v[i] * (1 - t) + v[i + 1] * t : v)));
      for (let j = 1; j < column.length; j++) {
        const [top, y0, x0] = column[j - 1],
          [bottom, y1, x1] = column[j];
        for (let v = Math.ceil(top); v < bottom; v++) {
          const f = (v - top) / (bottom - top);
          const a = x0 + (x1 - x0) * f,
            b = y0 + (y1 - y0) * f;
          const p = (Math.floor(b) * 780 + Math.floor(a)) * 4;
          const dx = a - Math.floor(a),
            dy = b - Math.floor(b);
          for (let c = 0; c < 3; c++) {
            const sample = (k) => src[k + c] * (1 - dx) + src[k + c + 4] * dx;
            out[(v * 780 + u) * 4 + c] = Math.round(sample(p) * (1 - dy) + sample(p + 780 * 4) * dy);
          }
        }
      }
    }
  }
  await image(out, 780, 1688)
    .removeAlpha()
    .webp({ quality: 96, effort: 5 })
    .toFile(join(destination, file('unlit')));
}

await registerDarkCave();

// Offsets are in hotspot pixels, measured on the torch and roof. The deer
// outline alone uses 390 × 844 playing coordinates via the SVG viewBox.
const width = 1560,
  height = 3376;
// Run WebP's near-lossless prefilter only once so its block decisions cannot
// introduce differences far from a new mark. Export each layer losslessly.
const base = await sharp(join(original, file('lit')))
  .webp({ nearLossless: true, quality: 35, effort: 4 })
  .toBuffer();
const scene = await sharp(base).raw().toBuffer();
async function save(state) {
  const output = join(destination, file(state));
  await image(scene, width, height).webp({ lossless: true, effort: 5 }).toFile(output);
  const decoded = await sharp(output).raw().toBuffer();
  for (let p = 0; p < scene.length; p += 4) {
    if (decoded[p + 3] !== lit[p + 3] || (lit[p + 3] && decoded.readUInt32LE(p) !== scene.readUInt32LE(p))) {
      throw new Error(`Unexpected pixel change in ${output} at byte ${p}`);
    }
  }
}
const lit = await pixels('lit');
for (let p = 3; p < scene.length; p += 4) scene[p] = lit[p];
await save('lit');
const deer = await pixels('painted');
const stars = await pixels('stars');

// Feather along the outside of the painted figure. Leave the rock between
// the antlers and legs visible by selecting dark strokes outside the torso.
const bounds = `M 98 358 L 106 338 121 330 125 305 102 321 115 292 150 275
  174 273 214 279 244 274 278 258 288 253 280 250 261 255
  246 248 233 242 205 244 201 213 214 210 225 224 222 195
  249 185 277 169 315 168 348 185 355 225 321 239 313 244 342 255
  347 271 310 278 295 315 278 330 300 351 317 375 309 384 285 359
  261 349 237 398 225 397 240 349 197 347 167 336 133 361 112 399
  101 395 116 350 Z`;
const wall = await image(deer, width, height).blur(19).extractChannel('green').raw().toBuffer();
const mask = await sharp(
  Buffer.from(`<svg width="1560" height="3376" viewBox="0 0 390 844"><path d="${bounds}" fill="white"/></svg>`),
)
  .blur(9)
  .extractChannel('alpha')
  .raw()
  .toBuffer();
function addPigment(source, sx, sy, left, top, right, bottom, coverage) {
  for (let y = top; y < bottom; y++)
    for (let x = left; x < right; x++) {
      const p = 4 * (y * width + x),
        q = p - 4 * (width * sy + sx);
      const alpha = coverage(x, y, p, q);
      for (let c = 0; c < 3; c++)
        scene[p + c] = Math.round(scene[p + c] + alpha * (source[q + c] - scene[p + c]));
    }
}
addPigment(deer, 3, 3, 381, 650, 1450, 1620, (x, y, p, q) => {
  const density = wall[q / 4] - deer[q + 1];
  const body = clamp((y - 970) / 40) * clamp((1370 - y) / 70);
  const ink = clamp((density - 1) / 8);
  const dark = clamp((scene[p + 1] - deer[q + 1] - 5) / 16);
  return ((clamp((x - 405) / 22) * mask[p / 4]) / 255) * Math.max(body, ink, dark);
});
await save('painted');

// Individual dot centres and radii in the original stars export.
const dots = [
  [454, 710, 17],
  [560, 673, 24],
  [608, 735, 14],
  [697, 659, 25],
  [808, 708, 19],
  [853, 613, 18],
  [925, 686, 20],
  [1018, 625, 28],
  [1086, 550, 20],
  [1104, 644, 18],
  [1190, 624, 20],
];
for (const [cx, cy, r] of dots) {
  const x = cx + 4,
    y = cy + 6,
    d = r + 12;
  addPigment(
    stars,
    4,
    6,
    x - d,
    y - d,
    x + d,
    y + d,
    (u, v, p, q) => clamp((d - Math.hypot(u - x, v - y)) / 12) * clamp((scene[p + 1] - stars[q + 1]) / 12),
  );
}
await save('stars');
