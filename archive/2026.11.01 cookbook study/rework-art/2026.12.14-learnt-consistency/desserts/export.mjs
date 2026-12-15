// Cook's Pen standalone variants and the matching plated Dinner cake.
import {readFile} from 'node:fs/promises';
import path from 'node:path';
import {chromium} from '@playwright/test';
import {exportItem, sizes} from '../../tools/item-framing.mjs';

const here = import.meta.dirname;
const runtime = path.resolve(here, '../../../../../stories/cookbook/assets/rework');
const readPlan = async file => JSON.parse(await readFile(path.join(here, file), 'utf8'));
const master = async name => 'data:image/png;base64,' +
  (await readFile(path.join(here, name + '.png'))).toString('base64');
const catalogue = Object.values((await readPlan('../../../cookbook/production/item-manifest.json')).items);
const equivalents = {
  'glazed-chocolate-cake': 'iced-chocolate-cake',
  'berry-meringue-nests': 'fruit-meringue-nests',
  'fruit-sundae': 'chocolate-sundae',
  'fruit-first-sponge': 'trifle-base',
  'fruit-first-trifle-layers': 'fruit-trifle',
  'fruit-first-trifle': 'cream-topped-trifle',
};

// Adapted from tools/build-serving.mjs for just the alternate cake on its plate.
async function dinner(page) {
  const table = (await readPlan('../../serving-registration.json')).compounds['dining-table'];
  const [x, y, width, height] = table.slots.find(s => s.item === equivalents['glazed-chocolate-cake']).rect;
  const source = await master('plated-glazed-chocolate-cake');
  const crop = await page.evaluate(async source => {
    const im = new Image();
    im.src = source;
    await im.decode();
    const canvas = document.createElement('canvas');
    const w = canvas.width = im.width, h = canvas.height = im.height;
    const ctx = canvas.getContext('2d');
    ctx.drawImage(im, 0, 0);
    const pixels = ctx.getImageData(0, 0, w, h).data;
    let l = w, t = h, r = 0, b = 0, clear = 0;
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
      const a = pixels[(y * w + x) * 4 + 3];
      if (a === 0) clear++;
      if (a > 24) {
        l = Math.min(l, x); t = Math.min(t, y);
        r = Math.max(r, x); b = Math.max(b, y);
      }
    }
    if (clear < w * h * .01 || l > r) throw new Error('Invalid plate alpha');
    l = Math.max(0, l - 4); t = Math.max(0, t - 4);
    r = Math.min(w, r + 5); b = Math.min(h, b + 5);
    return {w, h, bounds: [l, t, r - l, b - t].join(' ')};
  }, source);
  await page.setViewportSize({width: table.width, height: table.height});
  await page.setContent(`<style>body{margin:0}svg{display:block}</style>
    <svg xmlns="http://www.w3.org/2000/svg" width="${table.width}" height="${table.height}"
         viewBox="0 0 ${table.width / sizes.intrinsicMultiplier} ${table.height / sizes.intrinsicMultiplier}">
      <svg x="${x}" y="${y}" width="${width}" height="${height}" viewBox="${crop.bounds}" preserveAspectRatio="xMidYMax meet">
        <image href="${source}" width="${crop.w}" height="${crop.h}"/>
      </svg>
    </svg>`);
  await page.locator('svg image').evaluate(async element => {
    const image = new Image();
    image.src = element.getAttribute('href');
    await image.decode();
  });
  await page.locator('body > svg').screenshot({
    path: path.join(runtime, 'compounds/dining-table/glazed-chocolate-cake.png'),
    omitBackground: true,
  });
}

const browser = await chromium.launch();
try {
  const page = await browser.newPage({deviceScaleFactor: 1});
  const selected = process.argv.slice(2);
  for (const [slug, reference] of Object.entries(equivalents)) {
    if (selected.length && !selected.includes(slug)) continue;
    sizes.items[slug] = {longestEdge: catalogue.find(i => i.slug === reference).intendedLongestEdge};
    const output = path.join(runtime, 'items', slug + '.png');
    const {width, height} = await exportItem(page, {slug, output, data: await master(slug)});
    console.log(slug, width, height);
  }
  if (!selected.length || selected.includes('dinner')) await dinner(page);
} finally {
  await browser.close();
}
