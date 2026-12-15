// Use the existing Cook’s Pen exporter with this revision’s visible sizes.
import {chromium} from '@playwright/test';
import {readFile} from 'node:fs/promises';
import {resolve} from 'node:path';
import {exportItem, sizes} from '../../tools/item-framing.mjs';

const extents = {
  'plain-toast': 101,
  'lemon-juice': 79,
  'sliced-onions': 69,
  'prepared-roots': 107,
  'berries': 63,
  'flour-with-baking-soda': 96,
  'custard-soaked-slices': 117,
  'sliced-bread-pudding': 117,
  'caramel-sliced-bread-pudding': 118,
};
const output = resolve(import.meta.dirname, '../../../../../stories/cookbook/assets/rework/items');
const selected = process.argv.slice(2);
const browser = await chromium.launch();
try {
  const page = await browser.newPage({deviceScaleFactor: 1});
  for (const slug of selected.length ? selected : Object.keys(extents)) {
    if (!Object.hasOwn(extents, slug)) throw new Error('Unknown drawing ' + slug);
    sizes.items[slug] = {longestEdge: extents[slug]};
    const bytes = await readFile(resolve(import.meta.dirname, slug + '.png'));
    const data = 'data:image/png;base64,' + bytes.toString('base64');
    const result = await exportItem(page, {data, slug, output: resolve(output, slug + '.png')});
    console.log(slug, result.width, result.height, result.intendedLongestEdge);
  }
} finally {
  await browser.close();
}
