// From the repository root, run node 'archive/2026.11.06 settlement study/artwork/2026.12.22-craft/export.mjs'
import {fileURLToPath} from 'node:url';
import {join} from 'node:path';
import sharp from 'sharp';

const here = fileURLToPath(new URL('.', import.meta.url));
const icons = join(here, '../../../../stories/settlement/assets/icons');
const source = name => join(icons, name + '.png');

// Keep the whole hit rectangle, including the almost transparent margins.
async function exportIcon(name, image) {
  const {data, info} = await image.ensureAlpha().raw().toBuffer({resolveWithObject: true});
  for (let i = 0; i < data.length; i += 4) {
    if (!data[i + 3]) data.writeUInt32BE(1, i);
  }
  await sharp(data, {raw: info}).png({compressionLevel: 9}).toFile(source(name));
}

async function crop(name) {
  const {data, info} = await sharp(name).ensureAlpha().raw().toBuffer({resolveWithObject: true});
  let left = info.width, top = info.height, right = 0, bottom = 0;
  for (let i = 0; i < data.length; i += 4) {
    if (data[i + 3] < 16) continue;
    const x = i / 4 % info.width, y = Math.floor(i / 4 / info.width);
    left = Math.min(x, left);
    top = Math.min(y, top);
    right = Math.max(x, right);
    bottom = Math.max(y, bottom);
  }
  return sharp(name).extract({left, top, width: right - left + 1, height: bottom - top + 1});
}

const canvas = (width, height) => sharp({create: {width, height, channels: 4, background: '#00000000'}});
const part = async (name, left, top, width) => ({
  input: await (await crop(source(name))).resize({width}).png().toBuffer(), left, top,
});

const tile = await crop(join(here, 'glazed-tiles-master.png'));
await exportIcon('glazed-tiles', tile.resize(276, 212, {fit: 'contain', background: '#00000000',
  kernel: 'lanczos3'}).extend({top: 6, bottom: 6, left: 6, right: 6, background: '#00000000'}));

// Scale the four-tile table and pad its top for the rear dishes.
const table = () => canvas(576, 480);
await exportIcon('meal-table', table().composite([{
  input: await sharp(source('tiled-table')).resize(576, 448).png().toBuffer(), left: 0, top: 32,
}]));
for (const [name, left, top, width] of [
  ['bread', 149, 10, 132],
  ['fruit-compote', 348, 35, 137],
  ['porridge', 217, 72, 137],
]) {
  await exportIcon('meal-' + name, table().composite([await part(name, left, top, width)]));
}

await exportIcon('paper-with-lens', canvas(288, 224).composite([
  await part('paper', 18, 7, 228),
  await part('lens', 145, 97, 132),
]));
