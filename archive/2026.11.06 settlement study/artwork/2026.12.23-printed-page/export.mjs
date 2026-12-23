import {fileURLToPath} from 'node:url';
import {join} from 'node:path';
import sharp from 'sharp';

const here = fileURLToPath(new URL('.', import.meta.url));
const icons = join(here, '../../../../stories/settlement/assets/icons');

async function save(name, image) {
  const {data, info} = await image.raw().toBuffer({resolveWithObject: true});
  // Settlement uses black at minimum alpha for the whole pickup rectangle.
  for (let i = 0; i < data.length; i += 4) {
    if (!data[i + 3]) data.writeUInt32BE(1, i);
  }
  await sharp(data, {raw: info}).png({compressionLevel: 9}).toFile(join(icons, name));
}

// Bounds at alpha >= 16. Leave six pixels of padding as on the other woodcuts.
const page = await sharp(join(here, 'printed-page.png'))
  .extract({left: 104, top: 101, width: 926, height: 1180})
  .resize(212, 212, {fit: 'contain', background: '#00000000'})
  .extend({top: 6, bottom: 6, left: 6, right: 6, background: '#00000000'})
  .png().toBuffer();
await save('printed-page.png', sharp(page));

// Keep the rear position in the left fan from export-binding.py.
const fitted = await sharp(page).resize(180, 180).png().toBuffer();
await save('binding-art.png', sharp({create: {width: 640, height: 426, channels: 4, background: '#00000000'}})
  .composite([{input: fitted, left: 60, top: 68}]));
