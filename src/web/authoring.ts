import type { Diagnostic } from '../story/types.ts';
import { debugSidebarOpen, rememberDebugSidebar } from './debug-control.ts';
import { createStoryEditor, type StoryEditor } from './editor.ts';
import { DraftStore, downloadPublication, type DraftWrite, type Publication, editorText, resolveStoryAsset, type StoryDocument } from './story-document.ts';

interface Callbacks {
  onText(text: string): void;
  onLayout(): void;
  onDraft(edited: boolean): void;
  onCheckpoint(line: number): void;
  currentChapterLine(): number | undefined;
}

/** Draft durability is independent of parser, linter, preview and game progress. */
export class AuthoringSession {
  private readonly lifecycle = new AbortController();
  readonly store: DraftStore;
  readonly url: string;
  text: string;
  assetBaseURL: string;
  edited: boolean;
  isOpen = false;
  private available = false;
  private editor?: StoryEditor;
  private diagnostics: Diagnostic[] = [];
  private saveMessage: string;
  private saveKind: 'saved' | 'error' | 'info';
  private previewMessage = '';
  private changeRevision = 0;
  private request = 0;
  private pendingPublication?: Publication;
  private otherTab = '';

  constructor(document: StoryDocument, store: DraftStore, private parent: HTMLElement, private callbacks: Callbacks) {
    this.url = document.url;
    this.store = store;
    this.text = document.text;
    this.assetBaseURL = document.assetBaseURL;
    this.edited = document.edited;
    this.saveMessage = document.warning ?? '';
    this.saveKind = document.warning ? 'error' : this.edited ? 'saved' : 'info';
    window.addEventListener('beforeunload', event => {
      if (this.store.unsaved) { event.preventDefault(); event.returnValue = ''; }
    }, {signal: this.lifecycle.signal});
    window.addEventListener('focus', () => {
      if (this.isOpen) void this.refreshPublication();
    }, {signal: this.lifecycle.signal});
    window.addEventListener('storage', event => {
      if (!this.store.affectsStorageKey(event.key)) return;
      this.refreshRecoveries();
      const latest = this.store.read().draft;
      this.otherTab = latest && editorText(latest.text) !== editorText(this.text)
        ? 'Another tab saved a different draft. Use Saved copies to compare.' : '';
      this.updateStatus();
    }, {signal: this.lifecycle.signal});
  }

  dispose() {
    this.lifecycle.abort();
    this.editor?.destroy();
  }

  /** Responsive hiding preserves the desktop session and its open preference. */
  setAvailable(available: boolean) {
    this.available = available;
    this.updateVisibility();
  }

  private updateVisibility() {
    const open = this.available && debugSidebarOpen();
    if (open === this.isOpen) return;
    if (!open) {
      this.isOpen = false;
      this.editor?.setOpen(false);
      this.parent.classList.remove('editor-open');
      this.callbacks.onLayout();
      return;
    }
    const chapterLine = this.callbacks.currentChapterLine();
    if (!this.editor) {
      this.editor = createStoryEditor({
        parent: this.parent, text: this.text,
        resolveAsset: reference => resolveStoryAsset(reference, this.assetBaseURL),
        onChange: text => this.change(text),
        onClose: () => this.toggle(),
        onCheckpoint: line => this.callbacks.onCheckpoint(line),
        onDelete: () => { void this.deleteDraft(); },
      });
      this.editor.setDiagnostics(this.diagnostics);
      this.updateStatus();
      this.editor.setPreviewStatus(this.previewMessage);
      this.refreshRecoveries();
    }
    this.isOpen = true;
    this.parent.classList.add('editor-open');
    this.editor.setOpen(true, chapterLine);
    void this.refreshPublication();
    this.callbacks.onLayout();
    // Best effort: browsers may refuse persistence; saves still report their actual result.
    void navigator.storage?.persist?.().catch(() => false);
  }

  toggle() {
    rememberDebugSidebar(!this.isOpen);
    this.updateVisibility();
  }

  revealCurrentChapter() {
    if (!this.isOpen) return;
    const line = this.callbacks.currentChapterLine();
    if (line !== undefined) this.editor?.revealChapter(line);
  }

  private updateStatus(write?: DraftWrite) {
    if (write) {
      this.saveMessage = write.error ?? write.warning ?? '';
      this.saveKind = write.persisted ? 'saved' : 'error';
    }
    const {edited, message} = this.store.compare(this.text);
    this.edited = edited;
    this.editor?.setEdited(edited);
    this.editor?.setStatus([this.saveMessage, message, this.otherTab].filter(Boolean).join(' '), this.saveKind);
    this.callbacks.onDraft(edited);
  }

  private usePendingPublication() {
    if (this.pendingPublication) {
      this.store.refreshPublication(this.pendingPublication, this.text);
      this.pendingPublication = undefined;
    }
  }

  private change(text: string, replacement?: DraftWrite) {
    // The durable write happens synchronously in CodeMirror's input transaction.
    this.usePendingPublication();
    const saved = replacement ?? this.store.save(text);
    this.text = text;
    this.changeRevision++;
    if (replacement) {
      this.otherTab = '';
      this.assetBaseURL = replacement.record.assetBaseURL;
      this.editor?.setText(text);
    }
    this.callbacks.onText(text);
    this.updateStatus(saved);
    this.refreshRecoveries();
  }

  private async refreshPublication() {
    const request = ++this.request;
    const publication = await downloadPublication(this.url).catch(() => undefined);
    if (!this.isOpen || request !== this.request || this.lifecycle.signal.aborted) return;
    // Compare the open buffer at response time, including intervening edits.
    if (publication && !this.edited && editorText(this.text) !== editorText(publication.text)) {
      // Keep the running published game on its own revision until re-entry.
      // If the developer starts editing, compare against the new download.
      this.pendingPublication = publication;
      return;
    }
    if (publication) this.pendingPublication = undefined;
    this.updateStatus(this.store.refreshPublication(publication, this.text));
  }

  setDiagnostics(diagnostics: Diagnostic[], phase: 'fast' | 'complete' = 'complete') {
    this.diagnostics = phase === 'fast'
      ? [...diagnostics, ...this.diagnostics.filter(diagnostic => diagnostic.stage === 'deep')]
      : diagnostics;
    this.editor?.setDiagnostics(diagnostics, phase);
  }

  setPreviewStatus(message: string) {
    this.previewMessage = message;
    this.editor?.setPreviewStatus(message);
  }

  private refreshRecoveries() {
    const saved = this.store.read();
    const current = editorText(this.text);
    const copies = [saved.draft, ...saved.recoveries].filter(record => record !== undefined)
      .filter(record => editorText(record.text) !== current);
    this.editor?.setRecoveries([
      ...copies.map(record => ({ id: record.revision, text: record.text, label: `Saved ${new Date(record.updatedAt).toLocaleString()}` })),
      ...saved.damaged.map(record => ({ id: record.key, text: record.raw, label: 'Unreadable saved record — raw recovery data' })),
    ], (text, id) => {
      this.usePendingPublication();
      const replacement = this.store.replace(text, copies.find(copy => copy.revision === id), this.text);
      if (!replacement.replaced) {
        this.editor?.setStatus(replacement.error ?? 'Keep a copy of the current buffer before replacing it.', 'error');
        return;
      }
      this.change(text, replacement);
    });
  }

  private async deleteDraft() {
    try {
      const revision = this.changeRevision;
      const savedRevision = this.store.read().draft?.revision;
      // Retrieve the original first; a failed request must not destroy the draft.
      const original = await downloadPublication(this.url);
      if (this.lifecycle.signal.aborted) return;
      if (revision !== this.changeRevision || savedRevision !== this.store.read().draft?.revision) {
        this.editor?.setStatus('Deletion cancelled: the draft changed while the original story was loading. Your edits are kept.', 'info');
        return;
      }
      const deleted = this.store.delete();
      if (!deleted.deleted) throw new Error(deleted.error);
      this.text = original.text;
      this.changeRevision++;
      this.assetBaseURL = original.assetBaseURL;
      this.request++;
      this.otherTab = '';
      this.pendingPublication = undefined;
      this.store.setPublication(original);
      this.editor?.setText(this.text);
      this.saveMessage = '';
      this.saveKind = 'info';
      this.callbacks.onText(this.text);
      this.updateStatus();
      this.refreshRecoveries();
    } catch (error) {
      this.editor?.setStatus(`${(error as Error).message} Your current text is still open.`, 'error');
    }
  }
}
