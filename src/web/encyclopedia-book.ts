import {howToPlayBody, howToPlayEntry} from './how-to-play.ts';
import type { Story } from '../story/types.ts';
import type { State } from '../engine/types.ts';
import {browserReadings} from './item-readings.ts';
import { encyclopediaEntries } from './encyclopedia.ts';
import { escape } from './markdown.ts';
import { readingBody } from './presentation.ts';

/** Stable facing pages support both a sliding mobile view and a full spread. */
export function encyclopediaBook(story: Story, state: State, selected: string | undefined, detail: boolean, asset: (path: string) => string, mouse = false): string {
  const entries = encyclopediaEntries(story, state), chapters = [...new Set(entries.map(entry => entry.chapter))];
  const entryLink = (id: string, name: string) => `<a href="#encyclopedia-detail" draggable="false" data-command="encyclopedia-read" data-reading="${escape(id)}"${id === selected ? ' aria-current="true"' : ''}>${escape(name)}</a>`;
  let body = '<p class="encyclopedia-placeholder">Choose an item from the index.</p>';
  if (selected === howToPlayEntry) {
    body = `<div class="reading-text"><p><strong>How to play</strong></p>${howToPlayBody(mouse)}</div>`;
  } else if (selected) {
    const text = browserReadings(story, state, selected).map(reading => reading.encyclopedia).filter(Boolean).join('\n\n');
    if (text) body = readingBody(text, asset);
  }
  const close = '<button class="encyclopedia-close" data-command="close" aria-label="Close" title="Close"><span aria-hidden="true">×</span></button>';
  return `<div class="encyclopedia-pages ${detail ? 'show-detail' : ''}"><div class="encyclopedia-track">
      <nav class="encyclopedia-index" aria-label="Encyclopedia index"><header class="encyclopedia-header"><h1>Index</h1>${close}</header><div class="encyclopedia-list">${entryLink(howToPlayEntry, 'How to play')}${chapters.map(chapter => `<section class="encyclopedia-chapter"><h2>${escape(chapter === null ? 'Earlier discoveries' : story.chapters[chapter]?.name ?? 'Earlier discoveries')}</h2><ul>${entries.filter(entry => entry.chapter === chapter).map(entry => `<li>${entryLink(entry.id, entry.name)}</li>`).join('')}</ul></section>`).join('')}</div></nav>
      <div class="encyclopedia-spine" aria-hidden="true"></div>
      <section class="encyclopedia-detail" id="encyclopedia-detail" aria-label="Encyclopedia entry"><header class="encyclopedia-header encyclopedia-detail-toolbar"><button data-command="encyclopedia-back"${selected ? '' : ' hidden'}><span aria-hidden="true">←</span> Index</button>${close}</header><div class="encyclopedia-reading">${body}</div></section>
    </div></div>`;
}
