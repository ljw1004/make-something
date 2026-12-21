// Reconstruct fixed layers on the checkpoint route without opening a game or loading a save.
import {parseStory} from '../../src/story/parser.ts';
import {act, newGame} from '../../src/engine/game.ts';
import {planChapter} from '../../src/engine/chapter-plan.ts';
import {presentHotspots} from '../../src/engine/fixed-items.ts';
import {hotspotPresentation} from '../../src/engine/presentation.ts';

const manuscripts = [
  'stories/creation/creation.md', 'stories/settlement/settlement.md', 'stories/mars/mars.md',
  'contrib/anatomy/anatomy.md', 'stories/cookbook/cookbook.md', 'contrib/ideas/ideas.md',
  'contrib/mechanic-mgb/mgb.md',
];

// Compare distinct silhouettes and ambiguous regions first. Keep all stages
// available in the wider review, including repeated footprints.
const review = {
  creation: [1, 11, 12, 16, 20, 24, 25],
  settlement: [6, 7, 9, 15, 16, 24, 27],
  mars: [1, 3, 4, 5, 6, 7, 8, 10, 11, 13, 15, 17, 19, 20, 21, 23],
  anatomy: [4, 5, 17, 22, 23, 25],
  cookbook: [2, 3, 13, 16],
  ideas: [14],
  mgb: [38],
};
const shortlist = {
  creation: ['Variation','Void','Glacier','Advancing ice','cave','Painted cave with stars','Social group'],
  settlement: ['Warm cellar','Kiln yard','Iron quarry','Harbour headland','Fishing waters','Mill pond','Binding table'],
  mars: ['deflated-habitat','damaged-lander','visible-ice','surveyed-cavern-floor','pressurized-growing-room',
    'reflector-base','solar-furnace','powered-reduction-furnace','berth-alcove','ceramic-berth','potato-plot',
    'potato-bed-walls','soybean-plot','soybean-bed-walls','lettuce-plot','lettuce-bed-walls','bedrock-anchor',
    'anchored-winch','reached-ice-bank','fuel-assembly','growing-room-service-rail','crop-canopy-supports',
    'clear-support-gap','lander-methane-port','lander-oxygen-port','harvest-potato-bed','flight-console'],
  anatomy: ['arm-shoulder','arm-with-biceps','neural-wrapping-messengers','Living lymph node','Kidney recovery tube',
    'Urinary system','water-gut-capillary','Rough edge'],
  cookbook: ['Warm shelf','Proofing shelf','afternoon-tea-kettle','Pastry bench'],
  ideas: ['Dark room'],
  mgb: ['MGB cutaway'],
};

async function collect(path) {
  const url = new URL('/' + path, self.location.origin);
  const slug = path.split('/').pop().slice(0, -3);
  const story = parseStory(await (await fetch(url)).text(), {id:path, file:path});
  const last = story.chapters.findLastIndex(chapter => chapter.hotspots.length);
  const cards = new Map();
  function capture(state) {
    const chapter = state.chapter, number = chapter + 1;
    const {image, name} = story.chapters[chapter];
    const layers = presentHotspots(story, state, chapter).map(id => {
      const h = hotspotPresentation(story, state, chapter, id);
      const fitted = story.items[id].slots.filter(slot => state.tokens[id].slots.includes(slot.accepts));
      return {h, overlays:fitted.map(slot => slot.icon?.url).filter(Boolean)};
    });
    layers.forEach(({h}, index) => {
      const key = [slug, number, h.id, h.icon?.url].join('/');
      if (cards.has(key)) return;
      const variation = slug === 'creation' && h.name === 'Variation';
      const stage = h.iconChanges ? (h.icon.url === h.iconChanges[0].icon.url ? ' · expanded' : ' · opening') : '';
      const doubtful = shortlist[slug].includes(h.id.slice(h.id.indexOf(':')+1)) || stage.endsWith('expanded');
      const setting = h.rebuffBadDrops ? 'Rebuff' : 'Neutral';
      cards.set(key, {key, slug, number, setting, title:story.title, chapter:name, name:h.name + stage,
        folder:new URL('.',url).href, image, layers, index, variation, doubtful, review:doubtful || review[slug].includes(number)});
    });
  }

  let arrival = newGame(story);
  while (arrival.chapter <= last) {
    const end = planChapter(story, arrival);
    if (story.chapters[arrival.chapter].hotspots.length) {
      let state = arrival;
      capture(state);
      for (const action of end.actions.slice(arrival.actions.length)) {
        state = act(story, state, action);
        if (action.type === 'combine') capture(state);
      }
      // The ordinary plan fills the pot first. Also show it standing empty on the heater.
      if (slug === 'mars' && arrival.chapter === 2) {
        let branch = arrival;
        while (branch.pending.length) branch = act(story, branch, {type:'dismiss'});
        capture(act(story, branch, {type:'combine', a:'id:empty-pot', hotspot:'id:heater'}));
      }
    }
    if (arrival.chapter === last || end.completed) break;
    arrival = act(story, end, {type:'advance'});
  }
  return [...cards.values()].sort((a,b) => Number(b.variation) - Number(a.variation));
}

try {
  for (const path of manuscripts) postMessage({cards:await collect(path)});
  postMessage({done:true});
} catch (error) {
  postMessage({error:String(error)});
}
