import {test} from 'node:test';
import assert from 'node:assert/strict';
import {act, label, newGame, replay} from '../src/engine/game.ts';
import {itemPresentation} from '../src/engine/presentation.ts';
import {lintStory} from '../src/lint/lint.ts';
import {lintStoryImages} from '../src/lint/images.ts';
import {StoryLanguageDocument} from '../src/story/language-service.ts';
import {parseStory} from '../src/story/parser.ts';
import {changedArtwork, currentArtwork, lookaheadArtwork, resultArtwork} from '../src/web/artwork-plan.ts';

const manuscript = [
  '# ![story](rock.svg) Discoveries', '## First', 'background: ![scene](first.svg)',
  '**Goals**', '- Illuminate the world -- Light', '- Keep a remnant -- Remnant',
  '**Items**', '- `world` Rocky world', '  - icon: ![rock](rock.svg) (circular)',
  '  - name after creating Moon: Shattered Earth',
  '  - icon after creating Moon: ![impact](impact.svg) (circular)',
  '  - icon after creating Light: ![lit](lit.svg) (circular)',
  '  - from chapter "Later": Later world',
  '  - from chapter "Later" icon: ![later](later.svg) (circular)',
  ...['Asteroid', 'Sun', 'Moon', 'Light', 'Remnant'].flatMap(name => [`- ${name}`, `  - icon: ![icon](${name}.svg)`]),
  '**Combinations**',
  '- Asteroid [consume] + `world` [preserve] -> Moon (tutorial)',
  '- Sun [preserve] + `world` [preserve] -> Light',
  '- Moon [consume] + Sun [preserve] -> Remnant',
  '## Later', 'background: ![scene](second.svg)',
].join('\n');

const impact = {type:'combine', a:'name:Asteroid', b:'id:world'} as const;
const illuminate = {type:'combine', a:'name:Sun', b:'id:world'} as const;
const consumeMoon = {type:'combine', a:'name:Moon', b:'name:Sun'} as const;
const errors = (text: string) => lintStory(parseStory(text), {analysis:false}).filter(d => d.severity === 'error');

test('movable names and icons resolve independently from retained discoveries in authored order', () => {
  assert.deepEqual(errors(manuscript), []);
  const story = parseStory(manuscript);
  const plain = parseStory(manuscript.replace(/^.* after creating .*\n/gm, ''));
  const before = newGame(story);
  assert.equal(label(story, before, 'id:world'), 'Rocky world');
  assert.equal(before.tokens['name:Moon'], undefined);
  assert(resultArtwork(story, before, impact).includes('impact.svg'));
  assert(!currentArtwork(story, before).includes('impact.svg'));
  const firstImpact = act(story, before, impact);
  assert.equal(label(story, firstImpact, 'id:world'), 'Shattered Earth');
  assert(currentArtwork(story, firstImpact).includes('impact.svg'));

  const actions = [illuminate, impact, consumeMoon, {type:'advance'} as const];
  const after = replay(story, actions);
  assert.deepEqual(after, replay(plain, actions));
  assert.equal(after.chapter, 1);
  assert.equal(after.tokens['id:world'].chapter, 0);
  assert.equal(after.tokens['name:Moon'].status, 'consume');
  assert.equal(label(story, after, 'id:world'), 'Shattered Earth');
  assert.equal(itemPresentation(story, after.chapter, 'id:world', after).icon?.url, 'lit.svg');
  assert.equal(itemPresentation(story, 1, 'id:world', before).name, 'Later world');
});

test('a later primitive supply preloads discovery artwork for a movable item on an earlier board', () => {
  const story = parseStory('# Scenes\n## First\n**Items**\n- Lamp\n  - icon: ![off](off.svg)\n  - icon after creating Oil: ![lit](lit.svg)\n## Second\n**Items**\n- Oil\n  - icon: ![oil](oil.svg)');
  const before = newGame(story);
  const after = act(story, before, {type:'advance'});
  assert.equal(before.tokens['name:Oil'], undefined);
  assert.equal(after.tokens['name:Lamp'].chapter, 0);
  assert(lookaheadArtwork(story, before, true).includes('lit.svg'));
  assert.deepEqual(changedArtwork(story, before, after), ['lit.svg']);
});

test('discovery directives validate names, locations and artwork and link to trigger declarations', () => {
  const line = '  - name after creating Moon: Shattered Earth';
  const document = new StoryLanguageDocument(manuscript);
  const trigger = manuscript.indexOf('Moon: Shattered Earth');
  assert.equal(document.referenceAt(trigger)?.role, 'appearance');
  assert(document.definition(trigger).length);
  assert(errors(manuscript.replace(line, line.replace('Moon:', 'Unknown:'))).some(d => d.code === 'undeclared-item'));
  assert(errors(manuscript.replace(line, line.trimStart())).some(d => d.code === 'conditional-name-context'));
  assert(errors(manuscript.replace(line, '  - name after creating Moon:')).some(d => d.code === 'conditional-name-syntax'));
  assert(errors(manuscript.replace('- `world` Rocky world', '- Rocky world')).some(d => d.code === 'conditional-name-item-id'));
  assert(errors(manuscript.replace('+ `world` [preserve] -> Light', '+ Shattered Earth [preserve] -> Light')).some(d => d.code === 'presentation-item-reference'));
  assert(lintStoryImages(parseStory(manuscript), manuscript).some(d => manuscript.slice(d.span.from, d.span.to) === 'impact.svg'));
});
