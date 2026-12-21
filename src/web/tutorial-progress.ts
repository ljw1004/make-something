import {storyProgressKey} from './progress-keys.ts';

export interface TutorialCompletion { hotspotDone: boolean; encyclopediaDone: boolean }
const initialCompletion: TutorialCompletion = {hotspotDone:false, encyclopediaDone:false};
type Store = Pick<Storage, 'getItem' | 'setItem' | 'removeItem' | 'key' | 'length'>;
const advancedKey = (url: string) => `combination-tutorial-v1:${encodeURIComponent(url)}`;
const openingKey = (url: string) => `combination-tutorial-opening-v1:${encodeURIComponent(url)}`;
const goalsOpenedKey = (catalogue: string) => `combination-tutorial-options-v1:${encodeURIComponent(catalogue)}`;
const sessionGoalsOpened = new Set<string>();
const oldDragPrefix = 'combination-tutorial-drag-v2:';
const carouselKinds = ['browse', 'start'] as const;
const tutorialKinds = ['drag', 'explore', 'remaining-goals', 'hotspot', 'encyclopedia', 'options'] as const;
export type TutorialKind = typeof tutorialKinds[number];
export function isTutorialKind(value: unknown): value is TutorialKind {
  return tutorialKinds.some(kind => kind === value);
}
const shownKey = (manuscript: string, kind: string) => `combination-tutorial-shown-v1:${encodeURIComponent(manuscript)}:${kind}`;

function loadAdvanced(store: Store, key: string): TutorialCompletion {
  const saved = JSON.parse(store.getItem(key) ?? 'null');
  return {hotspotDone:saved?.hotspotDone === true, encyclopediaDone:saved?.encyclopediaDone === true};
}

/** Use recorded accomplishments, never synthetic combinations in a checkpoint's action history. */
function previousOpeningCount(store: Store, catalogue: string, manuscript: string) {
  const root = new URL('./', catalogue).href;
  const stories = new Set([manuscript]);
  for (let i = 0; i < store.length; i++) {
    const key = store.key(i);
    for (const prefix of [oldDragPrefix, 'combination-progress-v2:']) {
      if (key?.startsWith(prefix + encodeURIComponent(root))) stories.add(decodeURIComponent(key.slice(prefix.length)));
    }
  }
  let count = 0;
  for (const url of stories) {
    const drag = store.getItem(oldDragPrefix + encodeURIComponent(url));
    const completed = drag === 'true' || (drag === null && JSON.parse(store.getItem(advancedKey(url)) ?? 'null')?.dragDone === true);
    const saved = JSON.parse(store.getItem(storyProgressKey(url)) ?? 'null')?.openingCombinations;
    count += saved === 2 ? 2 : Number(completed || saved === 1);
    if (count >= 2) return 2;
  }
  return count;
}

const browseKey = (catalogue: string) => `combination-tutorial-browse-v1:${encodeURIComponent(catalogue)}`;
const sessionBrowsed = new Set<string>();

export function recordCoverChange(catalogue: string) {
  try { localStorage.setItem(browseKey(catalogue), 'true'); }
  catch { sessionBrowsed.add(catalogue); }
}

export function hasChangedCover(catalogue: string) {
  if (sessionBrowsed.has(catalogue)) return true;
  try { return localStorage.getItem(browseKey(catalogue)) === 'true'; }
  catch { return false; }
}

const entryKey = (catalogue: string) => `combination-tutorial-entry-v1:${encodeURIComponent(catalogue)}`;
const sessionEntries = new Set<string>();

export function recordStoryEntry(catalogue: string) {
  try { localStorage.setItem(entryKey(catalogue), 'entered'); }
  catch { sessionEntries.add(catalogue); }
}

/** A saved first chapter already means entry, even when its cover still says Start. */
export function hasEnteredStory(catalogue: string) {
  if (sessionEntries.has(catalogue)) return true;
  try {
    const status = localStorage.getItem(entryKey(catalogue));
    if (status !== null) return status === 'entered';
    if (!(Number(localStorage.getItem(openingKey(catalogue))) > 0)) return false;
    recordStoryEntry(catalogue);
    return true;
  } catch { return false; }
}

const sessionShown = new Set<string>();

/** Return true on the first appearance, so a restored reminder stays quiet. */
export function recordTutorialShown(scope: string, kind: TutorialKind | typeof carouselKinds[number]) {
  const key = shownKey(scope, kind);
  try {
    if (localStorage.getItem(key) === 'true') return false;
    localStorage.setItem(key, 'true');
  } catch {
    if (sessionShown.has(key)) return false;
    sessionShown.add(key);
  }
  return true;
}

export function catalogueTutorialCount(catalogue: string, manuscripts: readonly string[]) {
  const wasShown = (key: string) => sessionShown.has(key) || localStorage.getItem(key) === 'true';
  const shown = tutorialKinds.filter(kind => manuscripts.some(url => wasShown(shownKey(url, kind))));
  const carousel = carouselKinds.filter(kind => wasShown(shownKey(catalogue, kind)));
  return {shown: shown.length + carousel.length, total: tutorialKinds.length + carouselKinds.length};
}

export function resetCatalogueTutorials(catalogue: string, manuscripts: readonly string[]) {
  sessionBrowsed.delete(catalogue);
  localStorage.removeItem(browseKey(catalogue));
  sessionGoalsOpened.delete(goalsOpenedKey(catalogue));
  localStorage.removeItem(goalsOpenedKey(catalogue));
  sessionEntries.delete(catalogue);
  localStorage.setItem(entryKey(catalogue), 'new');
  const clearShown = (scope: string, kind: string) => {
    const key = shownKey(scope, kind);
    sessionShown.delete(key);
    localStorage.removeItem(key);
  };
  for (const kind of carouselKinds) clearShown(catalogue, kind);
  localStorage.setItem(openingKey(catalogue), '0');
  localStorage.removeItem(advancedKey(catalogue));
  for (const manuscript of manuscripts) {
    localStorage.removeItem(advancedKey(manuscript));
    localStorage.removeItem(oldDragPrefix + encodeURIComponent(manuscript));
    for (const kind of [...tutorialKinds, 'goals', 'encyclopedia-reminder']) clearShown(manuscript, kind);
  }
}

export class TutorialProgress {
  private readonly key: string;
  private readonly openingKey: string;
  private readonly goalsKey: string;
  goalsOpened: boolean;
  combinations = 0;
  completion = {...initialCompletion};
  private warning = '';

  private readonly sharedAdvanced: boolean;
  private readonly report: (message: string) => void;
  private readonly storage: () => Store;

  constructor(scope: {manuscript: string; catalogue: string; fromCarousel?: boolean},
    report: (message: string) => void, storage: () => Store = () => localStorage) {
    this.sharedAdvanced = !!scope.fromCarousel; this.report = report; this.storage = storage;
    this.goalsKey = goalsOpenedKey(scope.catalogue);
    this.goalsOpened = sessionGoalsOpened.has(this.goalsKey);
    this.openingKey = openingKey(scope.catalogue);
    this.key = advancedKey(scope.fromCarousel ? scope.catalogue : scope.manuscript);
    try {
      const store = storage();
      this.goalsOpened ||= store.getItem(this.goalsKey) === 'true';
      this.completion = loadAdvanced(store, this.key);
      const count = store.getItem(this.openingKey);
      this.combinations = count === null ? previousOpeningCount(store, scope.catalogue, scope.manuscript) : this.validCount(count);
      if (count === null && this.combinations) store.setItem(this.openingKey, String(this.combinations));
    } catch { this.notify('Tutorial progress could not be restored. Tutorials will be remembered for this session.'); }
  }

  private validCount(raw: string | null) { return raw === '2' ? 2 : raw === '1' ? 1 : 0; }

  refresh(event: StorageEvent) {
    if (event.key !== this.goalsKey && event.key !== this.openingKey && event.key !== this.key && event.key !== null) return false;
    // Another tab may already have advanced further than this queued notification.
    try {
      const store = this.storage();
      this.combinations = this.validCount(store.getItem(this.openingKey));
      this.goalsOpened = sessionGoalsOpened.has(this.goalsKey) || store.getItem(this.goalsKey) === 'true';
      this.completion = loadAdvanced(store, this.key);
    } catch { this.notify('Tutorial progress could not be restored. Tutorials will be remembered for this session.'); }
    return true;
  }

  private notify(message: string) {
    if (this.warning === message) return;
    this.warning = message; this.report(message);
  }

  /** Return true only for the action that reaches the shared second combination. */
  combined(): boolean {
    if (this.combinations >= 2) return false;
    let previous = this.combinations;
    try {
      const store = this.storage();
      previous = Math.max(previous, this.validCount(store.getItem(this.openingKey)));
      this.combinations = Math.min(2, previous + 1);
      store.setItem(this.openingKey, String(this.combinations));
      this.notify('');
    } catch {
      this.combinations = Math.min(2, previous + 1);
      this.notify('Tutorial progress could not be saved. Completed tutorials may reappear after reloading.');
    }
    return previous === 1;
  }

  openedGoals() {
    if (this.goalsOpened) return;
    this.goalsOpened = true;
    try { this.storage().setItem(this.goalsKey, 'true'); this.notify(''); }
    catch {
      sessionGoalsOpened.add(this.goalsKey);
      this.notify('Tutorial progress could not be saved. Completed tutorials may reappear after reloading.');
    }
  }

  finish(step: keyof TutorialCompletion) {
    if (this.completion[step]) return;
    this.completion[step] = true;
    try {
      const store = this.storage();
      store.setItem(this.key, JSON.stringify({...JSON.parse(store.getItem(this.key) ?? '{}'), [step]:true}));
      this.notify('');
    } catch { this.notify('Tutorial progress could not be saved. Completed tutorials may reappear after reloading.'); }
  }

  reset() {
    if (this.sharedAdvanced) return;
    this.completion = {...initialCompletion};
    try { this.storage().removeItem(this.key); this.notify(''); }
    catch { this.notify('Tutorial progress could not be reset in browser storage. It has been reset for this session.'); }
  }
}
