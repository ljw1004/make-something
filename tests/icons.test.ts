import {test} from 'node:test';
import assert from 'node:assert/strict';
import {mkdtempSync, rmSync, writeFileSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {parseStory} from '../src/story/parser.ts';
import {lintStory} from '../src/lint/lint.ts';
import {lintStoryImages} from '../src/lint/images.ts';
import {newGame} from '../src/engine/game.ts';

const manuscript = (body: string) => `# ![icon](icon.png) Icon workshop\n## Start\nbackground: ![room](room.webp)\n\n${body}`;
const iconErrors = (text: string) => lintStory(parseStory(text), {analysis: false, backgroundMeasurements:[{chapter:0,width:390,height:844}]}).filter(diagnostic => diagnostic.code.includes('icon'));

test('item icons and aligned slot overlays retain source spans without creating references or wonders', () => {
  const markdown = manuscript([
    '**Items**',
    '- House (compound)',
    '  - icon: ![base](assets/house.png)',
    '  - slot: opening, accepts "Glass, clear", icon: ![overlay](assets/window.png)',
    '  - unnamed slot: accepts Mat, icon: ![overlay](https://example.com/mat.png?size=224,224)',
    '',
    '  A shelter with room for two fittings.',
    '- "Glass, clear"',
    '  - icon: ![glass](assets/glass.png) (circular)',
    '- Mat',
    '  - icon: ![mat](assets/mat.png)',
  ].join('\n')).replaceAll('\n', '\r\n');
  const story = parseStory(markdown, {file: 'workshop/story.md'}), house = story.items['name:House'];
  assert.deepEqual(Object.keys(story.items).sort(), ['name:Glass, clear', 'name:House', 'name:Mat']);
  assert.equal(house.icon?.url, 'assets/house.png');
  assert.equal(house.icon?.circular, false);
  assert.equal(story.items['name:Glass, clear'].icon?.circular, true);
  assert.equal(house.slots[0].accepts, 'name:Glass, clear');
  assert.equal(house.slots[0].icon?.url, 'assets/window.png');
  assert.equal(house.slots[1].icon?.url, 'https://example.com/mat.png?size=224,224');
  assert.deepEqual(house.wonders.map(wonder => wonder.popup), ['A shelter with room for two fittings.']);
  assert.deepEqual(story.recipes.map(recipe => recipe.installation), ['name:Glass, clear', 'name:Mat']);
  for (const icon of [house.icon!, ...house.slots.map(slot => slot.icon!)]) {
    assert.equal(icon.source.file, 'workshop/story.md');
    assert.equal(markdown.slice(icon.source.span!.from, icon.source.span!.to).startsWith('icon:'), true);
  }
  assert.deepEqual(iconErrors(markdown), []);
});

test('icon completeness errors start strictly above 80% of distinct portable items', () => {
  const workshop = manuscript(`**Hotspots**
- Bench
  - icon: ![bench](bench.png)
**Items**
- Bench
- Frame (compound)
  - icon: ![frame](frame.png)
  - unnamed slot: accepts Glass, icon: ![fitted](fitted.png)
  - unnamed slot: accepts Mat
- Glass
  - icon: ![glass](glass.png)
- Mat
  - icon: ![mat](mat.png)
- Tool
  - icon: ![tool](tool.png)
**Combinations**
- Frame [preserve] + Tool [preserve] -> Display`);
  assert.deepEqual(iconErrors(workshop), [], 'four of five portable items have icons');
  const sparse = workshop.replaceAll(/^  - icon:.*\n/gm, '');
  assert.deepEqual(iconErrors(sparse), [], 'a slot overlay alone does not trigger completeness');
  assert.deepEqual(iconErrors(sparse + '\n**Items**\n- Book\n  - icon: ![book](book.png)'), []);

  const illustrated = workshop + '\n**Items**\n- Tool\n- Book\n  - icon: ![book](book.png)';
  const errors = iconErrors(illustrated);
  assert.deepEqual(errors.map(d => [d.code, d.severity]), [
    ['missing-item-icon', 'error'], ['missing-slot-icon', 'error'],
  ]);
  assert.match(errors[0].message, /^Display /);
  assert.match(errors[1].message, /accepting Mat/);

  const variant = illustrated.replace('icon: ![book]', 'icon after creating Mat: ![book]');
  assert(iconErrors(variant).some(d => d.code === 'missing-item-icon' && d.message.startsWith('Book ')),
    'an item with a conditional icon counts toward coverage and needs a default above the threshold');
});

test('slot icon punctuation preserves accepted item names containing an unquoted comma', () => {
  const story = parseStory(manuscript('**Items**\n- Frame (compound)\n  - unnamed slot: accepts Glass,clear, icon: ![fitted](glass.png)\n- Glass,clear'));
  assert.equal(story.items['name:Frame'].slots[0].accepts, 'name:Glass,clear');
  assert.deepEqual(Object.keys(story.items).sort(), ['name:Frame', 'name:Glass,clear']);
});

test('malformed, misplaced and conflicting icon declarations are diagnostics rather than extra items', () => {
  const markdown = manuscript([
    '**Items**', '- Earth',
    '  - icon: ![earth](earth.png) (circular)',
    '  - icon: ![same metadata](earth.png) (circular)',
    '  - icon: ![different](planet.png)',
    '- Air', '  - icon: air.png',
    '- icon: ![orphan](orphan.png)',
    '**Combinations**', '- Earth [preserve] + Air [preserve] -> Dust',
    '  - icon: ![nested result](dust.png)',
  ].join('\n'));
  const story = parseStory(markdown), codes = story.diagnostics.map(diagnostic => diagnostic.code);
  assert.deepEqual(Object.keys(story.items).sort(), ['name:Air', 'name:Dust', 'name:Earth']);
  assert.equal(story.items['name:Earth'].icon?.url, 'earth.png');
  assert.equal(story.items['name:Dust'].icon, undefined);
  assert.equal(codes.filter(code => code === 'conflicting-icon').length, 1);
  assert.equal(codes.filter(code => code === 'icon-syntax').length, 1);
  assert.equal(codes.filter(code => code === 'icon-placement').length, 2);
  for (const diagnostic of story.diagnostics) assert(markdown.slice(diagnostic.span.from, diagnostic.span.to).startsWith('icon:'));
});

test('declaring icons preserves primitive introduction chapters and derived metadata semantics', () => {
  const markdown = manuscript([
    '**Goals**', '- Build -- Result', '**Items**',
    '- Earth', '  - icon: ![earth](earth.png)',
    '- Tool', '  - icon: ![tool](tool.png)',
    '- Result', '  - icon: ![result](result.png)',
    '**Combinations**', '- Earth [preserve] + Tool [preserve] -> Result',
    '## Later', '![room](https://example.com/room.webp)', '**Items**',
    '- Water', '  - icon: ![water](water.png)',
  ].join('\n'));
  const story = parseStory(markdown), state = newGame(story);
  assert.deepEqual(Object.keys(state.tokens).sort(), ['name:Earth', 'name:Tool']);
  assert.deepEqual(story.chapters[1].items.map(item => item.id), ['name:Water']);
  assert.deepEqual(iconErrors(markdown), []);
});

test('CLI artwork lint checks item and slot icon files relative to the manuscript', () => {
  const folder = mkdtempSync(join(tmpdir(), 'combination-icons-'));
  try {
    const markdown = manuscript([
      '> NOTE: ![unused](author-note.png)', '**Items**',
      '- House (compound)', '  - icon: ![house](house.png)',
      '  - unnamed slot: accepts Window, icon: ![fitted](window-overlay.png)',
      '- Window', '  - icon: ![window](window.png)',
    ].join('\n')).replaceAll('\n', '\r\n');
    for (const image of ['icon.png', 'room.webp', 'window.png']) writeFileSync(join(folder, image), 'fixture');
    const story = parseStory(markdown, {file: join(folder, 'story.md')});
    let diagnostics = lintStoryImages(story, markdown);
    assert.deepEqual(diagnostics.map(diagnostic => markdown.slice(diagnostic.span.from, diagnostic.span.to)), ['house.png', 'window-overlay.png']);
    assert(diagnostics.every(diagnostic => diagnostic.code === 'missing-image' && diagnostic.severity === 'error'));
    writeFileSync(join(folder, 'house.png'), 'existing base');
    writeFileSync(join(folder, 'window-overlay.png'), 'existing overlay');
    diagnostics = lintStoryImages(story, markdown);
    assert.deepEqual(diagnostics, []);
  } finally { rmSync(folder, {recursive: true, force: true}); }
});

test('hotspot artwork retains coordinates and contextual recipes without introducing item icons', () => {
  const text = manuscript(`**Goals**
- Shape it -- Bowl
**Hotspots**
- Kiln yard (center 304.2px, 548.6px)
  - icon: ![yard](yard.png)
  - Clay [transform] + Fire [preserve] -> Bowl
> NOTE: Hotspot centre is on the right firing ground.
**Items**
- Kiln yard
- Clay
- Fire
## Return
background: ![yard](yard.webp)
**Hotspots**
- Kiln yard (center 304.2px, 548.6px)
  - icon: ![same yard](yard.png)
  - icon: ![conflicting](other.png)
`);
  const story = parseStory(text), hotspot = story.hotspots['name:Kiln yard'];
  assert.deepEqual(Object.keys(story.items).sort(), ['name:Bowl', 'name:Clay', 'name:Fire', 'name:Kiln yard']);
  assert.equal(hotspot.x, 304.2); assert.equal(hotspot.y, 548.6);
  assert.equal(hotspot.icon?.url, 'yard.png');
  assert.equal(story.recipes.length, 1);
  assert.equal(story.recipes[0].hotspot, hotspot.id);
  assert.deepEqual(iconErrors(text).map(d => d.code), ['conflicting-icon']);
  assert.deepEqual(Object.keys(newGame(story).tokens).sort(), ['name:Clay', 'name:Fire', 'name:Kiln yard']);
  const missing = lintStoryImages(story, text).filter(d => d.code === 'missing-image');
  assert.deepEqual(missing.map(d => text.slice(d.span.from, d.span.to)), ['icon.png', 'room.webp', 'yard.png', 'yard.webp', 'yard.png']);
});

test('primitive icon centres accept either marker order and preserve authoritative metadata', () => {
  const text = manuscript(`**Items**
- Air
  - icon: ![air](air.png) (center 273px, 675.2px) (circular)
  - icon: ![same](air.png) (circular) (center 273px, 675.2px)
- House (compound)
  - icon: ![house](house.png) (center 79.95px, 253.2px)
  - unnamed slot: accepts Window, icon: ![fitted](fitted.png)
- Window
  - icon: ![window](window.png)
`).replaceAll('\n', '\r\n');
  const story = parseStory(text), icon = story.items['name:Air'].icon!;
  assert.deepEqual(icon.position, {x:273,y:675.2}); assert.equal(icon.circular,true);
  assert.equal(text.slice(icon.source.span!.from,icon.source.span!.to),'icon: ![air](air.png) (center 273px, 675.2px) (circular)');
  assert.deepEqual(iconErrors(text),[], 'implicit installation does not make a compound derived');
  const conflict=text.replace('![same](air.png) (circular) (center 273px, 675.2px)','![same](air.png) (center 276.9px, 675.2px) (circular)');
  assert.deepEqual(iconErrors(conflict).map(d=>d.code),['conflicting-icon']);
  assert.deepEqual(parseStory(conflict).items['name:Air'].icon?.position,{x:273,y:675.2});
});

test('icon starting positions reject derived identities even when their producer appears later', () => {
  const text=manuscript(`**Items**
- Steam
  - icon: ![steam](steam.png) (center 273px, 675.2px)
- Water
  - icon: ![water](water.png)
- Fire
  - icon: ![fire](fire.png)
## Later
background: ![place](https://example.com/room.webp)
**Combinations**
- Water [preserve] + Fire [preserve] -> Steam
`);
  const errors=iconErrors(text);
  assert.deepEqual(errors.map(d=>d.code),['derived-icon-position']);
  assert(text.slice(errors[0].span.from,errors[0].span.to).startsWith('icon: ![steam]'));
});

test('icon start coordinates validate ranges, duplicate markers and placement context', () => {
  for(const suffix of ['(center -3.9px, 168.8px)','(center 78px, 852.44px)'])assert.deepEqual(iconErrors(manuscript(`**Items**\n- Air\n  - icon: ![air](air.png) ${suffix}`)).map(d=>d.code),['icon-position']);
  for(const suffix of ['(at 20, 30%)','(at NaN%, 20%)','(circular) (circular)','(center 78px, 253.2px) (center 78px, 253.2px)','(square)'])assert(iconErrors(manuscript(`**Items**\n- Air\n  - icon: ![air](air.png) ${suffix}`)).some(d=>d.code==='icon-syntax'));
  const text=manuscript(`**Hotspots**
- Shore (center 273px, 675.2px)
  - icon: ![shore](shore.png) (center 78px, 253.2px)
**Items**
- Shore
- House (compound)
  - icon: ![house](house.png)
  - unnamed slot: accepts Window, icon: ![fitted](fitted.png) (center 78px, 253.2px)
- Window
  - icon: ![window](window.png)
`);
  assert.deepEqual(iconErrors(text).map(d=>d.code),['icon-position','icon-position']);
});
