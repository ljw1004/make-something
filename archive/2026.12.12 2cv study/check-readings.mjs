// Render each reading on its own, without the chapter, the popup or the index.
import assert from 'node:assert/strict';
import {existsSync, readFileSync} from 'node:fs';
import {parseStory} from '../../src/story/parser.ts';
import {textOnlyPassages} from '../../src/story/text-only.ts';
import {browserReadings} from '../../src/web/item-readings.ts';
import {readingBody} from '../../src/web/presentation.ts';

const manuscript = new URL('../../stories/2cv/2cv.md', import.meta.url);
const source = readFileSync(manuscript, 'utf8');
const link = source.match(/(?:\b(?:https?|ftp):\/\/|\bwww\.|\bmailto:|(?<!!)\[[^\]\n]+\]\().*/i);
assert(!link, `Keep links in the research notes. Found ${link?.[0]}`);
const story = parseStory(source, {id: '2cv'});
// A page on a bypassed intermediate will be absent from some readers’ indexes.
// Intersect the ingredients of alternate fits without enumerating whole builds.
const ingredients = new Map();
function commonParts(id) {
  if (ingredients.has(id)) return ingredients.get(id);
  const routes = story.recipes.filter(rule => rule.result.id === id).map(rule =>
    commonParts(rule.a.ref.id).union(commonParts(rule.b.ref.id)));
  const shared = routes.length ? routes.reduce((a, b) => a.intersection(b)) : new Set();
  ingredients.set(id, shared.add(id));
  return shared;
}
const everyRoute = commonParts('id:citroen-2cv-1952');
const optional = [];
const titles = new Set();
let popups = 0, french = 0, movingPages = 0;
const animations = new Set();
// A later animation may show the same action in context. Its assembly must
// include the moving part in every order and have its own illustrated entry.
const coveredBy = new Map([
  ['id:steering-axle', 'id:front-suspension'],
]);

// The 2CV uses WebP for both stills and loops. Check the animation flag in
// the extended WebP header, including later views and popup illustrations.
function animated(path) {
  if (!path.endsWith('.webp')) return false;
  const bytes = readFileSync(new URL(path, manuscript));
  return bytes.toString('ascii', 12, 16) === 'VP8X' && (bytes[20] & 2) !== 0;
}

function render(text, where) {
  const images = [];
  const html = readingBody(text, path => {
    assert(existsSync(new URL(path, manuscript)), `${where} has a missing illustration ${path}`);
    images.push(path);
    return path;
  });
  assert.doesNotMatch(html, /[{}*]/, where);
  // A quotation may also occur in the middle of an English sentence.
  assert.doesNotMatch(html.replaceAll(/<em>« [^«»]+ »<\/em>/g, ''), /[«»]/, where);
  return {html, images};
}

for (const chapter of story.chapters) {
  const {html} = render(chapter.intro, chapter.name);
  if (chapter.intro.startsWith('*')) {
    assert.match(html, /<p><em>[^<]+<\/em><\/p><p>.+<\/p>/, chapter.name);
    french++;
  }
}

for (const {id, name, icon, wonders, presentations, discoveryPresentations} of Object.values(story.items)) {
  // No prior discoveries or even a token should be necessary to explain the object.
  const readings = browserReadings(story, {tokens: {}}, id);
  assert.equal(readings.length, 1, id);
  const [{popup, encyclopedia, divided}] = readings;
  assert(divided && textOnlyPassages(wonders[0].encyclopedia).length, id);
  if (popup) popups++;
  const variants = [...presentations, ...(discoveryPresentations ?? [])];
  const views = [icon.url, ...variants.flatMap(v => v.icon ? [v.icon.url] : []), ...render(popup, id).images];
  const moving = [...new Set(views)].filter(animated);
  const {html, images} = render(encyclopedia, id);
  if (id === 'id:folding-window') {
    assert(!encyclopedia && moving.length === 0, 'Keep the loose window still');
    const door = story.items['id:fitted-front-door'];
    assert(commonParts(door.id).has(id) && animated(door.icon.url) && door.wonders[0].encyclopedia,
      'Show the window folding on the finished front door');
  }
  const assembly = coveredBy.get(id);
  if (assembly) {
    assert(!encyclopedia && moving.length === 1, id);
    assert(commonParts(assembly).has(id), assembly);
    assert(animated(story.items[assembly].icon.url), assembly);
    continue;
  }
  for (const path of moving) {
    assert(images.includes(path), `${id} needs ${path} in its encyclopedia entry`);
    animations.add(path);
  }
  if (moving.length) movingPages++;
  // A brace-only picture clue belongs to text play and stays out of the book.
  if (!encyclopedia) continue;
  if (!everyRoute.has(id)) optional.push(id);
  const title = html.match(/^<div class="reading-text"><p><strong>([^<]+)<\/strong><\/p>/)?.[1];
  assert(title && !titles.has(title), `${id} needs a distinct heading`);
  assert.equal(title, name, `${id} has different names in the index and article`);
  for (const label of [name, ...variants.map(v => v.name).filter(Boolean)]) {
    assert.doesNotMatch(label, /\b(?:with|without|and)\b|[+&]/i, `${id} needs a standalone name in the index`);
  }
  titles.add(title);
  // Two illustrated readings expose details that are hidden on the bench.
  if (id === 'id:working-chassis') {
    assert.deepEqual(images, ['assets/chassis-fuel.webp']);
  } else if (id === 'id:speedometer-and-wipers') {
    assert.deepEqual(images, [...moving, 'assets/wipers-by-hand.webp']);
    assert(animated(images.at(-1)));
    animations.add(images.at(-1));
  } else {
    assert.deepEqual(images, moving.length ? moving : [icon.url], `${id} needs its animation or still`);
  }
  const prose = html.replace(/<strong>.*?<\/strong>/, '').replaceAll(/<[^>]+>/g, '').trim();
  assert(prose, `${id} needs an explanation`);
}

for (const assembly of coveredBy.values()) assert(titles.has(story.items[assembly].name), assembly);
assert(titles.size > 0, 'No encyclopedia entries');
if (optional.length) console.log('Pages on optional assemblies', optional);
console.log(`${titles.size} illustrated entries, ${popups} discoveries, ${french} French openings.`);
console.log(`${animations.size} animations in ${movingPages} entries.`);
