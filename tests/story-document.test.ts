import {test} from 'node:test';
import assert from 'node:assert/strict';
import {DraftStore, fingerprint, resolveStoryURL, resolveStoryAsset, loadStoryDocument} from '../src/web/story-document.ts';
import type {DraftStorage} from '../src/web/story-document.ts';

class Storage implements DraftStorage {
  values = new Map<string, string>();
  fail?: (key: string) => boolean;
  get length() { return this.values.size; }
  key(index: number) { return [...this.values.keys()][index] ?? null; }
  getItem(key: string) { return this.values.get(key) ?? null; }
  setItem(key: string, value: string) { if (this.fail?.(key)) throw new Error('Quota exceeded'); this.values.set(key, value); }
  removeItem(key: string) { this.values.delete(key); }
}
const url = 'https://example.test/work/mars/mars.md';

test('portable story paths and artwork resolve from their own documents, rejecting remote selectors and unsafe schemes', () => {
  assert.throws(() => resolveStoryURL('https://example.test/work/index.html'));
  assert.equal(resolveStoryURL('https://example.test/work/index.html?story=mars/mars.md#ignored'), url);
  assert.equal(resolveStoryURL('https://example.test/work/mars/index.html?story=mars.md'), url);
  assert.equal(resolveStoryURL('https://example.test/work/index.html?story=mars%2Fmars.md'), url);
  assert.equal(resolveStoryURL('https://example.test/work/index.html?story=shared/another%20story.md'), 'https://example.test/work/shared/another%20story.md');
  assert.equal(resolveStoryAsset('assets/scene.webp', url), 'https://example.test/work/mars/assets/scene.webp');
  for (const path of ['/mars.md', '../mars.md', 'dir/../mars.md', 'dir/moon..map.md', 'https://example.test/work/mars.md',
    '%2Fmars.md', '%2e.mars.md', '%252e%252e/mars.md', 'dir%5cmars.md']) {
    const page = new URL('https://example.test/work/index.html');
    page.searchParams.set('story', path);
    assert.throws(() => resolveStoryURL(page), path);
    assert.throws(() => resolveStoryAsset(path, url), path);
  }
  assert.equal(resolveStoryAsset('assets/a%20b.webp', url), 'https://example.test/work/mars/assets/a%20b.webp');
  for (const selector of ['', 'mars', '../private', 'https://other.test/story.md', '//other.test/story.md', 'javascript:story.md', 'mars%5Cmars.md', 'mars/mars.md%23fragment', 'mars/mars.md%3Fquery', '%2e%2e', 'mars/mars.md&story=cookbook/cookbook.md']) {
    assert.throws(() => resolveStoryURL(`https://example.test/work/index.html?story=${selector}`));
  }
  for (const asset of ['javascript:alert(1)', 'data:text/html,hello', 'https://user:secret@example.test/a.webp']) {
    assert.throws(() => resolveStoryAsset(asset, url));
  }
});

test('the installed player resolves its own bundle and requires local artwork', () => {
  const story = resolveStoryURL('msw://app/index.html?story=stories/mars/mars.md');
  assert.equal(story, 'msw://app/stories/mars/mars.md');
  assert.equal(resolveStoryAsset('icon.png', story), 'msw://app/stories/mars/icon.png');
  for (const base of ['msw://other', 'msw://app:80', 'msw://name@app', 'file:///app']) {
    assert.throws(() => resolveStoryURL(base + '/index.html'));
  }
  assert.throws(() => resolveStoryAsset('https://other.test/icon.png', story));
  assert.throws(() => resolveStoryAsset('msw://app/icon.png', url));
});

test('stories sharing artwork keep independent drafts, while routes to the same file share a draft', () => {
  const storage = new Storage();
  const otherURL = resolveStoryURL('https://example.test/work/index.html?story=mars/alternate.md');
  const first = new DraftStore(url, {storage}), second = new DraftStore(otherURL, {storage});
  assert.equal(resolveStoryAsset('assets/scene.webp', url), resolveStoryAsset('assets/scene.webp', otherURL));
  first.save('First manuscript'); second.save('Second manuscript');
  const formerPlayerURL = resolveStoryURL('https://example.test/work/combinations.html?story=mars/mars.md');
  assert.equal(new DraftStore(formerPlayerURL, {storage}).read().draft?.text, 'First manuscript');
  const adjacentURL = resolveStoryURL('https://example.test/work/mars/index.html?story=mars.md');
  assert.equal(new DraftStore(adjacentURL, {storage}).read().draft?.text, 'First manuscript');
  first.delete();
  assert.equal(second.read().draft?.text, 'Second manuscript');
});

const offline = async () => { throw new Error('Offline'); };
const serve = (text: string) => async () => new Response(text);

test('cached invalid and empty drafts survive a failed download, and explicit deletion removes all branches', async () => {
  const storage = new Storage(), draft = new DraftStore(url, {storage, sessionId: 'tab-one'});
  for (const text of ['# Incomplete\n**Goals**\n- ', '']) {
    assert.equal(draft.save(text).persisted, true);
    const store = new DraftStore(url, {storage});
    const loaded = await loadStoryDocument(url, store, offline);
    assert.match(store.compare(loaded.text).message, /could not be checked/);
    const rechecked = await loadStoryDocument(url, store, serve('Publication'));
    assert.equal(rechecked.text, text);
    assert.match(store.compare(rechecked.text).message, /unknown/);
    assert.equal(loaded.text, text); assert.equal(loaded.edited, true);
  }
  assert.equal(new DraftStore('https://example.test/other/mars/story.md', {storage}).read().draft, undefined);
  assert.equal(draft.delete().deleted, true); assert.equal(draft.read().draft, undefined); assert.equal(storage.length, 0);
});

test('an old draft with an external artwork base keeps its text and uses the manuscript directory', async () => {
  const storage = new Storage(), draft = new DraftStore(url, {storage});
  const record = draft.save('My draft').record;
  for (const key of storage.values.keys()) {
    storage.setItem(key, JSON.stringify({...record, assetBaseURL: 'https://art.test/elsewhere/story.md'}));
  }
  const loaded = await loadStoryDocument(url, new DraftStore(url, {storage}), offline);
  assert.equal(loaded.text, 'My draft');
  assert.equal(loaded.assetBaseURL, url);
});

test('concurrent editors preserve their own latest buffers and recover after a corrupted current record', () => {
  const storage = new Storage();
  const first = new DraftStore(url, {storage, sessionId: 'one', now: () => 1});
  const second = new DraftStore(url, {storage, sessionId: 'two', now: () => 1});
  first.save('First tab'); second.save('Second tab'); first.save('First tab, newer');
  let recovered = new DraftStore(url, {storage}).read();
  assert.equal(recovered.draft?.text, 'First tab, newer');
  assert(recovered.recoveries.some(record => record.text === 'Second tab'));
  storage.setItem(first.key, '{damaged');
  recovered = new DraftStore(url, {storage}).read();
  assert.equal(recovered.draft?.text, 'First tab, newer'); assert.match(recovered.warning!, /recovery/);
  second.save('Second tab, continued');
  assert.equal(storage.getItem(first.key), '{damaged');
  assert.equal(new DraftStore(url, {storage}).read().draft?.text, 'Second tab, continued');
});

test('quota errors retain the buffer in memory and never report it saved; a recovery branch survives a failed current write', () => {
  const storage = new Storage(), draft = new DraftStore(url, {storage, sessionId: 'one'});
  draft.save('Previously saved');
  storage.fail = () => true;
  const failed = draft.save('Unsaved newer edit');
  assert.equal(failed.persisted, false); assert.match(failed.error!, /only in memory/);
  assert.equal(draft.unsaved, true); assert.equal(draft.read().draft?.text, 'Unsaved newer edit');
  assert.equal(new DraftStore(url, {storage}).read().draft?.text, 'Previously saved');
  storage.fail = key => key !== draft.key;
  assert.equal(draft.save('Must not overwrite the shared slot').persisted, false);
  assert.equal(new DraftStore(url, {storage}).read().draft?.text, 'Previously saved');
  storage.fail = key => key === draft.key;
  assert.equal(draft.save('Safely in recovery').persisted, true);
  assert.equal(draft.unsaved, false);
  assert.equal(new DraftStore(url, {storage}).read().draft?.text, 'Safely in recovery');
});

test('network loading handles unavailable files and HTML fallbacks, and retains redirected artwork bases in drafts', async () => {
  const storage = new Storage(), draft = new DraftStore(url, {storage});
  const fetcher = async () => {
    const response = new Response('# Published story', {headers: {'content-type': 'text/markdown'}});
    Object.defineProperty(response, 'url', {value: 'https://example.test/released/mars/story.md'});
    return response;
  };
  const loaded = await loadStoryDocument(url, draft, fetcher);
  assert.equal(loaded.assetBaseURL, 'https://example.test/released/mars/story.md');
  assert.equal(loaded.edited, false);
  draft.save('# Edited story');
  assert.equal((await loadStoryDocument(url, new DraftStore(url, {storage}), offline)).assetBaseURL, loaded.assetBaseURL);
  draft.delete();
  await assert.rejects(loadStoryDocument(url, draft, async () => new Response('', {status: 404})), /HTTP 404/);
  await assert.rejects(loadStoryDocument(url, draft, async () => new Response('<!doctype html>', {headers: {'content-type': 'text/html'}})), /HTML page/);
});

test('restoring a recovery preserves the current buffer even after further edits, and refuses to discard unsaved work', () => {
  const storage = new Storage(), draft = new DraftStore(url, {storage, sessionId: 'editing'});
  draft.save('Current work worth keeping');
  const restored = draft.replace('Earlier recovered version');
  assert.equal(restored.replaced, true); assert.equal(restored.persisted, true);
  draft.save('Earlier recovered version, improved');
  const read = new DraftStore(url, {storage}).read();
  assert.equal(read.draft?.text, 'Earlier recovered version, improved');
  assert(read.recoveries.some(record => record.text === 'Current work worth keeping'));
  storage.fail = () => true;
  draft.save('New work only in memory');
  const blocked = draft.replace('Something else');
  assert.equal(blocked.replaced, false); assert.equal(blocked.persisted, false);
  assert.equal(draft.read().draft?.text, 'New work only in memory');
});

test('draft bases normalize line endings alone, preserve each copy and let later downloads replace clean text', async () => {
  const storage = new Storage();
  const tab = () => new DraftStore(url, {storage});
  const first = tab();
  await loadStoryDocument(url, first, serve('A\r\n'));
  const copy = first.save('A \n').record;
  assert.equal(copy.base, fingerprint('A\n'));
  assert.deepEqual(first.compare(copy.text), {edited: true, message: ''});
  const second = tab();
  assert.equal((await loadStoryDocument(url, second, serve('B'))).text, copy.text);
  assert.match(second.compare(copy.text).message, /changed since editing/);
  assert.equal(second.save('B').record.clean, true);
  assert.deepEqual(second.compare('B'), {edited: false, message: ''});
  const after = tab();
  const next = await loadStoryDocument(url, after, serve('C'));
  assert.equal(next.text, 'C');
  assert.equal(next.edited, false);
  assert.equal(after.save('My C').record.base, fingerprint('C'));
  const original = after.read().recoveries.find(item => item.revision === copy.revision)!;
  assert.equal(after.replace(copy.text, original).record.base, fingerprint('A\n'));
  assert.match(after.compare(copy.text).message, /changed since editing/);
  assert.ok(after.read().recoveries.some(record => record.text === 'My C' && record.base === fingerprint('C')));
});

test('a publication catching up to a draft clears it on load and refresh without promoting an earlier copy', async () => {
  for (const refresh of [true, false]) {
    const storage = new Storage(), tab = () => new DraftStore(url, {storage});
    const first = tab();
    await loadStoryDocument(url, first, serve('A'));
    first.save('Older work');
    const second = tab();
    await loadStoryDocument(url, second, serve('A'));
    second.save('New work\n');
    const third = tab();
    if (refresh) {
      await loadStoryDocument(url, third, serve('B'));
      assert.match(third.compare('New work\n').message, /changed since editing/);
      third.refreshPublication({assetBaseURL: url, text: 'New work\r\n'}, 'New work\n');
    } else {
      const result = await loadStoryDocument(url, third, serve('New work\r\n'));
      assert.equal(result.edited, false);
      assert.equal(result.text, 'New work\r\n');
    }
    assert.deepEqual(third.compare('New work\n'), {edited: false, message: ''});
    assert.equal(tab().read().draft?.clean, true);
    assert.equal((await loadStoryDocument(url, tab(), serve('Updated'))).text, 'Updated');
    assert.ok(tab().read().recoveries.some(record => record.text === 'Older work'));
  }
});

test('publication fingerprints use all bytes of supplementary characters', () => {
  assert.notEqual(fingerprint('🧰'), fingerprint('🧱'));
});
