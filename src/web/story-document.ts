import {resolveRelativeFile} from '../story/relative-file.ts';

/** Story files and editor drafts are independent of game saves and resets. */
export interface DraftStorage {
  readonly length: number;
  key(index: number): string | null;
  getItem(key: string): string | null;
  setItem(key: string, value: string): void;
  removeItem(key: string): void;
}

export interface DraftRecord {
  version: 1;
  url: string;
  assetBaseURL: string;
  text: string;
  /** Older drafts and raw recovery buffers have no known publication. */
  base?: string;
  clean?: true;
  sessionId: string;
  updatedAt: number;
  revision: string;
}

export interface DraftRead {
  draft?: DraftRecord;
  /** Other tabs' latest buffers and earlier editing sessions remain recoverable. */
  recoveries: DraftRecord[];
  /** Damaged records are preserved verbatim, never silently replaced. */
  damaged: {key: string; raw: string}[];
  warning?: string;
}

export interface DraftWrite {
  record: DraftRecord;
  persisted: boolean;
  error?: string;
  warning?: string;
}

export interface StoryDocument {
  url: string;
  assetBaseURL: string;
  text: string;
  edited: boolean;
  warning?: string;
  recoveries: DraftRecord[];
}

/** FNV-1a over the full UTF-8 manuscript. */
export function fingerprint(text: string): string {
  let hash = 0xcbf29ce484222325n;
  for (const byte of new TextEncoder().encode(text)) {
    hash = BigInt.asUintN(64, (hash ^ BigInt(byte)) * 0x100000001b3n);
  }
  return hash.toString(16).padStart(16, '0');
}

export const editorText = (text: string) => text.replace(/\r\n?/g, '\n');

function storyResourceURL(input: string | URL): URL {
  const url = new URL(input);
  const bundled = url.protocol === 'msw:' && url.host === 'app';
  if ((!bundled && !['http:', 'https:'].includes(url.protocol)) || url.username || url.password) {
    throw new Error('Choose a web or bundled game URL without embedded credentials.');
  }
  return url;
}

/** Identity includes the full story URL, so equal folder names on different paths cannot collide. */
export function canonicalStoryURL(input: string | URL): string {
  const url = storyResourceURL(input);
  url.hash = '';
  return url.href;
}

export function storyQuery(path: string): string {
  return '?story=' + encodeURIComponent(path).replaceAll('%2F', '/');
}

export function resolveStoryURL(pageURL: string | URL): string {
  const page = storyResourceURL(pageURL);
  const selectors = page.searchParams.getAll('story');
  const path = selectors[0];
  if (selectors.length !== 1 || !/\.md$/i.test(path) || /[?#]/.test(path)) {
    throw new Error('Choose one relative Markdown file, for example ?story=stories/theology/theology.md.');
  }
  return resolveRelativeFile(path, page).href;
}

export function resolveStoryAsset(reference: string, storyURL: string): string {
  return resolveRelativeFile(reference, storyResourceURL(storyURL)).href;
}

function browserStorage(): DraftStorage | undefined {
  try { return globalThis.localStorage; } catch { return undefined; }
}

function editorSessionId(): string {
  // randomUUID requires a secure context; the portable player also works on an
  // ordinary HTTP development server. This ID is a namespace, not a credential.
  if (globalThis.crypto?.randomUUID) return globalThis.crypto.randomUUID();
  if (globalThis.crypto?.getRandomValues) return [...globalThis.crypto.getRandomValues(new Uint32Array(4))].join('-');
  return `${Date.now().toString(36)}-${Math.random().toString(36).slice(2)}`;
}

function parseRecord(raw: string, url: string): DraftRecord | undefined {
  try {
    const value = JSON.parse(raw) as Partial<DraftRecord>;
    if (value?.version !== 1 || value.url !== url || typeof value.text !== 'string' ||
      typeof value.sessionId !== 'string' || typeof value.revision !== 'string' ||
      !Number.isFinite(value.updatedAt) || typeof value.assetBaseURL !== 'string' ||
      value.base !== undefined && typeof value.base !== 'string' ||
      value.clean !== undefined && (value.clean !== true || !value.base)) return;
    const base = storyResourceURL(value.assetBaseURL), manuscript = new URL(url);
    if (base.protocol !== manuscript.protocol || base.host !== manuscript.host) value.assetBaseURL = url;
    return value as DraftRecord;
  } catch { return; }
}

/**
 * Every edit writes synchronously before preview work. Each live editor owns a
 * separate recovery branch, so a second tab cannot destroy its latest buffer.
 * Storage failures leave the newest buffer in memory and are reported explicitly.
 */
export class DraftStore {
  readonly url: string;
  readonly key: string;
  readonly sessionId: string;
  private storage?: DraftStorage;
  private now: () => number;
  private memory?: DraftRecord;
  private lastWrite?: DraftWrite;
  private assetBaseURL: string;
  private published?: {text: string; hash: string};
  private base?: string;
  private verified = false;
  private sequence = 0;
  private branchKey: string;

  constructor(url: string, options: {storage?: DraftStorage | null; sessionId?: string; now?: () => number} = {}) {
    this.url = canonicalStoryURL(url);
    this.assetBaseURL = this.url;
    this.key = `combination-draft-v1:${encodeURIComponent(this.url)}`;
    this.sessionId = options.sessionId ?? editorSessionId();
    this.branchKey = `${this.key}:session:${this.sessionId}`;
    this.storage = options.storage === null ? undefined : options.storage ?? browserStorage();
    this.now = options.now ?? Date.now;
  }

  get unsaved(): boolean { return this.lastWrite?.persisted === false; }

  affectsStorageKey(key: string | null): boolean {
    return key === null || key === this.key || key.startsWith(`${this.key}:`);
  }

  /** Keep the comparison independent of storage warnings and of preview state. */
  compare(text: string) {
    const edited = editorText(text) !== this.published?.text;
    const message = !this.verified ? 'The published story could not be checked. Your text is unchanged.'
      : !edited ? ''
      : !this.base ? 'The original publication for this draft is unknown. Changes cannot be verified.'
      : this.base !== this.published?.hash ? 'The published story changed since editing began. Your local edits are kept.'
      : '';
    return {edited, message};
  }

  /** Preserve a selected copy's base until its text matches the publication. */
  setPublication(publication: Publication | undefined, draft?: Pick<DraftRecord, 'base' | 'assetBaseURL'>) {
    this.verified = !!publication;
    if (publication) {
      const text = editorText(publication.text);
      this.published = {text, hash: fingerprint(text)};
    }
    this.base = draft ? draft.base : this.published?.hash;
    this.assetBaseURL = draft?.assetBaseURL ?? publication?.assetBaseURL ?? this.url;
  }

  refreshPublication(publication: Publication | undefined, text: string): DraftWrite | undefined {
    const wasEdited = this.compare(text).edited;
    this.setPublication(publication, {base: this.base, assetBaseURL: this.assetBaseURL});
    if (wasEdited && !this.compare(text).edited) {
      this.base = this.published!.hash;
      // A different tab may now own the most recent buffer. Don't promote this
      // tab's older copy above it just because a network request finished.
      if (this.read().draft?.text === text) return this.save(text);
    }
  }

  private keys(): string[] {
    if (!this.storage) throw new Error('Browser storage is unavailable.');
    const keys = [this.key];
    for (let i = 0; i < this.storage.length; i++) {
      const key = this.storage.key(i);
      if (key && key.startsWith(`${this.key}:`)) keys.push(key);
    }
    return keys;
  }

  read(): DraftRead {
    const records: DraftRecord[] = [], damaged: DraftRead['damaged'] = [];
    let warning: string | undefined;
    try {
      for (const key of this.keys()) {
        const raw = this.storage!.getItem(key);
        if (raw === null) continue;
        const record = parseRecord(raw, this.url);
        if (record) records.push(record);
        else damaged.push({key, raw});
      }
      if (damaged.length) warning = 'Some saved draft data could not be read. It has been kept for recovery.';
    } catch {
      warning = 'Browser draft storage could not be read. Keep a copy of your Markdown before leaving this page.';
    }
    if (this.memory) records.unshift(this.memory);
    records.sort((a, b) => b.updatedAt - a.updatedAt);
    const unique = records.filter((record, index) => records.findIndex(other => other.revision === record.revision) === index);
    return {draft: unique[0], recoveries: unique.slice(1), damaged, warning};
  }

  save(text: string): DraftWrite {
    const previous = this.read();
    const clean = !this.compare(text).edited;
    if (clean) this.base = this.published!.hash;
    const record: DraftRecord = {
      version: 1, url: this.url, assetBaseURL: this.assetBaseURL, text,
      base: this.base, ...(clean ? {clean: true} : {}),
      sessionId: this.sessionId, updatedAt: Math.max(this.now(), (previous.draft?.updatedAt ?? 0) + 1),
      revision: `${this.sessionId}:${++this.sequence}`,
    };
    // Never make saving depend on parsing, preview rendering or a network request.
    this.memory = record;
    let branchSaved = false;
    if (previous.damaged.some(entry => entry.key === this.branchKey)) {
      this.branchKey = `${this.key}:session:${this.sessionId}:${this.sequence}`;
    }
    try { this.storage?.setItem(this.branchKey, JSON.stringify(record)); branchSaved = !!this.storage; } catch { /* Retain the new buffer in memory. */ }
    // A damaged current record is evidence, not permission to overwrite it.
    const damagedCurrent = previous.damaged.some(entry => entry.key === this.key);
    if (branchSaved && !damagedCurrent) {
      try { this.storage!.setItem(this.key, JSON.stringify(record)); } catch { /* Reload scans the successfully saved branch. */ }
    }
    // Never replace the shared slot without a separate durable copy: another
    // tab could otherwise overwrite the only saved copy of this buffer.
    const persisted = branchSaved;
    this.lastWrite = {
      record, persisted,
      ...(!persisted ? {error: 'This edit is only in memory: browser storage could not save it. Select and copy the Markdown before leaving this page.'} : {}),
      ...(persisted && previous.damaged.length ? {warning: 'Your edit was saved separately; unreadable older draft data has been preserved for recovery.'} : {}),
    };
    return this.lastWrite;
  }

  /** Restore another buffer without overwriting the current tab's only copy. */
  replace(text: string, copy?: DraftRecord, current = (this.memory ?? this.read().draft)?.text): DraftWrite & {replaced: boolean} {
    if (current !== undefined) {
      const preserved = this.save(current);
      if (!preserved.persisted) return {...preserved, replaced: false};
    }
    this.base = copy?.base;
    this.assetBaseURL = copy?.assetBaseURL ?? this.url;
    // The old branch becomes an immutable recovery point for this editor.
    // Do not prune another tab's branch: it may be changed between reads.
    this.branchKey = `${this.key}:session:${this.sessionId}:restore:${this.sequence + 1}`;
    return {...this.save(text), replaced: true};
  }

  /** Only call after the user explicitly chooses to delete this story's draft. */
  delete(): {deleted: boolean; error?: string} {
    try {
      for (const key of this.keys()) this.storage!.removeItem(key);
      this.memory = undefined;
      this.lastWrite = undefined;
      return {deleted: true};
    } catch {
      return {deleted: false, error: 'The saved draft could not be fully deleted. Browser storage is unavailable.'};
    }
  }
}

export interface Publication { text: string; assetBaseURL: string }

export async function downloadPublication(canonical: string, fetcher: typeof fetch = globalThis.fetch): Promise<Publication> {
  let response: Response;
  try { response = await fetcher(canonical, {mode: canonical.startsWith('msw:') ? 'cors' : 'same-origin', credentials: 'same-origin', cache: 'no-cache'}); }
  catch (error) {
    if ((error as Error).name === 'AbortError') throw error;
    throw new Error(`Could not load the story at ${canonical}. Check that the Markdown file is available on this server.`);
  }
  if (!response.ok) throw new Error(`Could not load the story at ${canonical} (HTTP ${response.status}).`);
  if (/text\/html/i.test(response.headers.get('content-type') ?? '')) {
    throw new Error(`No Markdown story was found at ${canonical}; the server returned an HTML page.`);
  }
  const assetBaseURL = canonicalStoryURL(response.url || canonical);
  return {text: await response.text(), assetBaseURL};
}

/** Always revalidate. Even an empty or invalid draft survives a failed download. */
export async function loadStoryDocument(url: string, drafts: DraftStore, fetcher: typeof fetch = globalThis.fetch): Promise<StoryDocument> {
  const canonical = canonicalStoryURL(url);
  if (drafts.url !== canonical) throw new Error('The draft store belongs to a different story URL.');
  let publication: Publication | undefined;
  try { publication = await downloadPublication(canonical, fetcher); }
  catch (error) {
    if ((error as Error).name === 'AbortError' || !drafts.read().draft) throw error;
  }
  const {draft, recoveries, warning} = drafts.read();
  const cleanCopy = draft?.clean && draft.base === fingerprint(editorText(draft.text));
  const local = publication && cleanCopy ? undefined : draft;
  drafts.setPublication(publication, local);
  const edited = !publication || !!local && drafts.compare(local.text).edited;
  // Persist equality as the newest revision. An older Saved copy must never
  // take over when the publication changes again.
  const clean = local && !edited ? drafts.save(local.text) : undefined;
  if (clean && publication) drafts.setPublication(publication);
  const {text, assetBaseURL} = edited ? local! : publication!;
  return {url: canonical, assetBaseURL, text, edited, warning: clean?.error ?? warning, recoveries};
}
