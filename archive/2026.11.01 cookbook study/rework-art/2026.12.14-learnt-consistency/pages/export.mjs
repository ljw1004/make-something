// Reuse the approved page frame and the finished upper page at native size.
// Only the lower masked painting changes. The original apparatus stays in place.
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import fs from 'node:fs/promises';
import path from 'node:path';
import {chromium} from 'playwright';
import {pageFrame} from '../../../page-composition/tools/page-frame.mjs';

const here = import.meta.dirname;
const study = path.resolve(here, '../../..');
const production = path.join(study, 'pencil-stations/production');
const output = path.resolve(process.argv[2]);
const pages = ['jam-spirals-and-trifle', 'soda-bread-and-fruit-muffins'];
const selected = process.argv[3] ? [process.argv[3]] : pages;
const registration = JSON.parse(await fs.readFile(path.join(production, 'registration.json'), 'utf8'));
const data = async file => 'data:image/png;base64,' + (await fs.readFile(file)).toString('base64');
await fs.mkdir(output, {recursive: true});
const browser = await chromium.launch();
try {
  const page = await browser.newPage({viewport: {width: 800, height: 1700}, deviceScaleFactor: 1});
  for (const slug of selected) {
    assert(pages.includes(slug));
    const {frameOffset} = registration.chapters.find(c => c.slug === slug);
    assert.equal(frameOffset, 55);
    const revised = pageFrame(await data(path.join(here, slug + '.png')), frameOffset);
    const original = await data(path.join(production, 'backgrounds', slug + '.png'));
    // The original overlay, including the oven, ends well above the lower fade.
    // Use the native lower mask and let the old page show through above it.
    const defs = revised.match(/<defs>[\s\S]*?<\/defs>/)[0];
    const spread = revised.match(/<g mask="url\(#bottomMask\)">[\s\S]*?<\/g>/)[0];
    await page.setContent(`<style>body{margin:0}</style>
      <svg xmlns="http://www.w3.org/2000/svg" width="780" height="1688" viewBox="0 0 390 844">
        ${defs}<image href="${original}" width="390" height="844"/>${spread}
      </svg>`);
    await page.evaluate(() => Promise.all(Array.from(document.querySelectorAll('image'), el => {
      const img = new Image();
      img.src = el.getAttribute('href');
      return img.decode();
    })));
    const png = path.join(output, slug + '.png');
    await page.locator('body > svg').screenshot({path: png});
    execFileSync('cwebp', ['-q', '94', '-m', '6', '-quiet', png, '-o', path.join(output, slug + '.webp')]);
  }
} finally {
  await browser.close();
}
