import type {Chapter, Hotspot, Story} from '../story/types.ts';
import type {Notice} from '../engine/types.ts';
import {browserItemText} from '../story/text-only.ts';

/** Partial parser output is still playable; an empty buffer has one empty surface. */
export function recoverPreviewStory(parsed: Story): Story {
  let story = parsed;
  const coordinate = (value: number | undefined) => value === undefined || !Number.isFinite(value) ? undefined : Math.max(0, value);
  const invalid = (hotspot:Hotspot) => [hotspot.x, hotspot.y].some(value => value !== undefined && (!Number.isFinite(value) || value < 0));
  for (const [id, hotspot] of Object.entries(parsed.hotspots)) {
    if (invalid(hotspot)) {
      if (story === parsed) story = { ...parsed, hotspots: { ...parsed.hotspots } };
      story.hotspots[id] = { ...hotspot, x: coordinate(hotspot.x), y: coordinate(hotspot.y) };
    }
  }
  if(parsed.chapters.some(chapter=>Object.values(chapter.hotspotDefinitions??{}).some(invalid))){
    story={...story,chapters:parsed.chapters.map(chapter=>({...chapter,hotspotDefinitions:Object.fromEntries(Object.entries(chapter.hotspotDefinitions??{}).map(([id,h])=>[id,invalid(h)?{...h,x:coordinate(h.x),y:coordinate(h.y)}:h]))}))};
  }
  if (story.chapters.length) return story;
  const empty: Chapter = {
    id: 'chapter:0', name: 'Unfinished story', intro: '', skipped: '', hotspots: [],
    items: [], goals: [], goalOperator: 'and', source: story.source,
  };
  return { ...story, chapters: [empty] };
}

/**
 * Refresh only the text of open readings. A wonder's source line can shift
 * while its declaration stays in the same place among the item's readings.
 */
export function previewNotices(before: Story, next: Story, pending: Notice[], introduction: () => string): Notice[] {
  const notices: Notice[] = [];
  for (const notice of pending) {
    if (notice.kind === 'chapter') {
      notices.push({...notice, markdown: introduction()});
    } else if (notice.item) {
      const item = notice.item;
      const index = before.items[item]?.wonders.findIndex(w => notice.key === `wonder:${item}:${w.source.line}`);
      const wonder = next.items[item]?.wonders[index];
      if (wonder && browserItemText(wonder.popup)) {
        notices.push({...notice, key: `wonder:${item}:${wonder.source.line}`, markdown: wonder.popup});
      }
    }
  }
  return notices;
}
