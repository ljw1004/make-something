// Read the current manuscript, including both orders of independent fits.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {activeHotspots} from '../../../src/engine/fixed-items.ts';
import {itemPresentation} from '../../../src/engine/presentation.ts';
import {parseStory} from '../../../src/story/parser.ts';
import {browserReadings} from '../../../src/web/item-readings.ts';
import {encyclopediaEntries} from '../../../src/web/encyclopedia.ts';

const manuscript = readFileSync(new URL('../../../contrib/mechanic-enfield/enfield.md', import.meta.url), 'utf8');
const story = parseStory(manuscript, {id:'enfield'});
const names = Object.fromEntries(Object.entries(story.items).map(([id,item])=>[id,item.name]));
const icons = Object.fromEntries(Object.entries(story.items).map(([id,item])=>[id,item.icon.url]));
const chapters = story.chapters.map((c,index)=>{
  const items = c.items.map(i=>i.id);
  const recipes = story.recipes.filter(r=>items.includes(r.result.id))
    .map(r=>[r.a.ref.id,r.b.ref.id,r.result.id]);
  const inputs = new Set(recipes.flatMap(([a,b])=>[a,b]));
  const returns = Object.fromEntries([...inputs].filter(id=>!items.includes(id))
    .map(id=>[id,itemPresentation(story,index,id).name]));
  return {name:c.name,items,recipes,returns};
});

// Check what the book actually shows. Hidden captions alone are not entries.
// Include all alternative results so even a rarely seen item is checked.
const tokens = {};
for (const [chapter, {items}] of chapters.entries()) {
  const state = {chapter, tokens};
  for (const id of items) {
    tokens[id] = {id, slots: []};
    const readings = browserReadings(story, state, id);
    const entry = readings.map(r => r.encyclopedia).join('\n\n').trim();
    const art = [story.items[id].icon, ...story.items[id].presentations.map(p => p.icon)]
      .filter(Boolean).map(icon => icon.url);
    const moving = art.find(url => url.endsWith('-animated.webp'));
    if (moving) assert.ok(entry, 'Missing animation entry for ' + id);
    if (!entry) continue;
    assert.ok(entry.startsWith('**' + names[id] + '**\n\n'), id);
    assert.doesNotMatch(names[id], /\b(with|without|awaiting|ready for|missing)\b/i, id);
    const images = Array.from(entry.matchAll(/!\[[^\]]*\]\(([^)]+)\)/g), m => m[1]);
    // The shared rear-hub result uses the close-up of the four rubber pockets.
    const illustrated = id === 'id:rearcentred' ? icons['id:cush'] : icons[id];
    assert.deepEqual(images, [moving ?? illustrated], id);
  }
  const entries = encyclopediaEntries(story, state);
  assert.equal(new Set(entries.map(e => e.name)).size, entries.length);
  for (const e of entries) assert.equal(e.name, names[e.id], e.id);
}
assert.doesNotMatch(manuscript, /https?:\/\//);

// The solved final goal carries the same movable bike into the cutaway.
const last = chapters.length - 1;
const bike = 'id:bullet';
for (const i of [last - 1, last]) {
  assert.deepEqual(activeHotspots(story,i), []);
  assert.deepEqual(story.chapters[i].goals.map(g=>g.conditions.map(c=>c.item.id)), [[bike]]);
}
assert.ok(story.recipes.every(r=>r.a.ref.id !== bike && r.b.ref.id !== bike));
assert.equal(chapters[last].items.length, 0);
assert.equal(itemPresentation(story,last - 1,bike).icon.url, 'assets/items/bullet.webp');
const animation = itemPresentation(story,last,bike).icon.url;
assert.equal(animation, 'assets/items/running-animated.webp');
console.log(JSON.stringify({names,icons,chapters,animation}));
