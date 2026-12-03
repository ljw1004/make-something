export interface TutorialCompletion { dragDone: boolean; hotspotDone: boolean; goalsDone: boolean; encyclopediaDone: boolean; encyclopediaReminderDone: boolean }
type Advanced = Omit<TutorialCompletion, 'dragDone'>;
const initialAdvanced: Advanced = {hotspotDone: false, goalsDone: false, encyclopediaDone: false, encyclopediaReminderDone: false};
const initialCompletion: TutorialCompletion = {dragDone: false, ...initialAdvanced};
type StorageAccess = () => Pick<Storage, 'getItem' | 'setItem' | 'removeItem'>;
const advancedKey = (url: string) => `combination-tutorial-v1:${encodeURIComponent(url)}`;
const dragKey = (url: string) => `combination-tutorial-drag-v2:${encodeURIComponent(url)}`;
interface FirstReading {manuscript: string; chapter: number; item: string}
type SavedTutorials = Partial<TutorialCompletion> & {firstReading?: FirstReading; reminderReady?: boolean};
const load = (raw: string | null): SavedTutorials | null => JSON.parse(raw ?? 'null');

const tutorialKinds = ['drag', 'hotspot', 'goals', 'encyclopedia', 'encyclopedia-reminder'] as const;
export type TutorialKind = typeof tutorialKinds[number];
const shownKey = (manuscript: string, kind: TutorialKind) => `combination-tutorial-shown-v1:${encodeURIComponent(manuscript)}:${kind}`;

/** Count a visible hint independently of the action that completes the lesson. */
export function recordTutorialShown(manuscript: string, kind: TutorialKind) {
  try { localStorage.setItem(shownKey(manuscript, kind), 'true'); }
  catch { /* An unavailable display history must not interrupt the tutorial. */ }
}

export function catalogueTutorialCount(manuscripts: readonly string[]) {
  const shown = tutorialKinds.filter(kind => manuscripts.some(url => localStorage.getItem(shownKey(url, kind)) === 'true'));
  return {shown: shown.length, total: tutorialKinds.length};
}

export function resetCatalogueTutorials(catalogue: string, manuscripts: readonly string[]) {
  localStorage.removeItem(advancedKey(catalogue));
  for (const manuscript of manuscripts) {
    localStorage.removeItem(advancedKey(manuscript));
    localStorage.removeItem(dragKey(manuscript));
    for (const kind of tutorialKinds) localStorage.removeItem(shownKey(manuscript, kind));
  }
}

/** Opening drag always follows the manuscript. Only advanced lessons may be shared. */
export class TutorialProgress {
  readonly key: string;
  readonly dragKey: string;
  completion: TutorialCompletion = {...initialCompletion};
  reminderReady = false;
  private firstReading?: FirstReading;
  private readonly manuscript: string;
  private readonly storyKey: string;
  private readonly report: (message: string) => void;
  private readonly storage: StorageAccess;
  private warning = '';

  constructor(scope: {manuscript: string; catalogue?: string}, report: (message: string) => void,
    storage: StorageAccess = () => localStorage) {
    this.manuscript = scope.manuscript;
    this.report = report;
    this.storage = storage;
    this.storyKey = advancedKey(scope.manuscript);
    this.key = scope.catalogue ? advancedKey(scope.catalogue) : this.storyKey;
    this.dragKey = dragKey(scope.manuscript);
    try {
      const saved = load(storage().getItem(this.key));
      const drag = storage().getItem(this.dragKey);
      // A previous per-story drag is attributable; a shared v1 drag isn't.
      this.completion = {
        dragDone: drag === null ? load(storage().getItem(this.storyKey))?.dragDone === true : drag === 'true',
        hotspotDone: saved?.hotspotDone === true,
        goalsDone: saved?.goalsDone === true,
        encyclopediaDone: saved?.encyclopediaDone === true,
        encyclopediaReminderDone: saved?.encyclopediaReminderDone === true,
      };
      this.firstReading = saved?.firstReading;
      this.reminderReady = saved?.reminderReady === true;
    } catch { this.notify('Tutorial progress could not be restored. Tutorials will be remembered for this session.'); }
  }
  private notify(message: string) {
    if (this.warning === message) return;
    this.warning = message; this.report(message);
  }
  differentEntry(item: string) {
    return this.firstReading?.manuscript !== this.manuscript || this.firstReading.item !== item;
  }
  readEntry(item: string, chapter: number) {
    if (!this.completion.encyclopediaDone) {
      this.firstReading = {manuscript:this.manuscript, chapter, item};
      this.completion.encyclopediaDone = true;
      this.saveAdvanced({encyclopediaDone:true, firstReading:this.firstReading});
    } else if (this.differentEntry(item)) {
      this.finish('encyclopediaReminderDone');
    }
  }
  passedChapter(chapter: number) {
    if (!this.completion.encyclopediaDone || this.completion.encyclopediaReminderDone || this.reminderReady) return;
    if (this.firstReading?.manuscript === this.manuscript && this.firstReading.chapter === chapter) return;
    this.reminderReady = true;
    this.saveAdvanced({reminderReady:true});
  }
  private saveAdvanced(change: SavedTutorials) {
    try {
      const storage = this.storage();
      storage.setItem(this.key, JSON.stringify({...load(storage.getItem(this.key)), ...change}));
      this.notify('');
    } catch { this.notify('Tutorial progress could not be saved. Completed tutorials may reappear after reloading.'); }
  }
  finish(step: keyof TutorialCompletion) {
    if (this.completion[step]) return;
    this.completion[step] = true;
    if (step !== 'dragDone') { this.saveAdvanced({[step]:true}); return; }
    try {
      this.storage().setItem(this.dragKey, 'true');
      this.notify('');
    } catch { this.notify('Tutorial progress could not be saved. Completed tutorials may reappear after reloading.'); }
  }
  reset() {
    const shared = this.key !== this.storyKey;
    if (shared) this.completion.dragDone = false;
    else {
      this.completion = {...initialCompletion};
      this.firstReading = undefined; this.reminderReady = false;
    }
    try {
      const storage = this.storage();
      if (shared) {
        // A false override prevents the attributable legacy flag from returning.
        storage.setItem(this.dragKey, 'false');
      } else {
        storage.removeItem(this.storyKey);
        storage.removeItem(this.dragKey);
      }
      this.notify('');
    } catch { this.notify('Tutorial progress could not be reset in browser storage. It has been reset for this session.'); }
  }
}
