import {statSync} from 'node:fs';
import {resolve} from 'node:path';
import sharp from 'sharp';
import {resolveRelativeFile} from '../story/relative-file.ts';

// Keep small WebP previews inside each edition's HTML. Reuse them across Vite
// requests until the corresponding artwork changes.
export function catalogueThumbnails(root: string) {
  const cache = new Map<string, {mtime: number; data: Promise<string>}>();
  return (reference: string, manuscript = 'index.html') => {
    let url: URL;
    try { url = resolveRelativeFile(reference, new URL(manuscript, 'https://catalogue.invalid/')); }
    catch { return; }
    const path = resolve(root, decodeURIComponent(url.pathname.slice(1)));
    const file = statSync(path, {throwIfNoEntry: false});
    if (!file?.isFile()) return;
    const cached = cache.get(path);
    if (cached?.mtime === file.mtimeMs) return cached.data;
    const data = sharp(path).resize({width: 192, withoutEnlargement: true}).webp({quality: 76})
      .toBuffer().then(buffer => 'data:image/webp;base64,' + buffer.toString('base64'));
    cache.set(path, {mtime: file.mtimeMs, data});
    return data;
  };
}
