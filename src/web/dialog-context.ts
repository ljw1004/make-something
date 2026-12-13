export type DialogContext = {kind: 'pending' | 'entry' | 'error'}
  | {kind: 'chapter'; chapter: number}
  | {kind: 'confirm'; chapter: number; restart: 'chapter' | 'story'; scrollTop: number}
  | {kind: 'encyclopedia'; chapter?: number; item?: string; detail?: boolean};

export type CarouselResume = {kind: 'board'} | {kind: 'entry'; scrollTop: number}
  | {kind: 'chapter'; chapter: number; scrollTop: number}
  | {kind: 'pending'; key: string; scrollTop: number};

export function restoreCarouselResume(value: unknown, pendingKey?: string, visited?: readonly number[]): CarouselResume | undefined {
  if (!value || typeof value !== 'object' || !('kind' in value)) return;
  if (value.kind === 'board' && pendingKey === undefined) return {kind: 'board'};
  const scrollTop = 'scrollTop' in value && typeof value.scrollTop === 'number' && Number.isFinite(value.scrollTop)
    ? Math.max(0, value.scrollTop) : 0;
  if (value.kind === 'pending' && pendingKey !== undefined && 'key' in value && value.key === pendingKey) {
    return {kind: 'pending', key: pendingKey, scrollTop};
  }
  if (pendingKey !== undefined) return;
  if (value.kind === 'entry') return {kind:'entry', scrollTop};
  if (value.kind === 'chapter' && 'chapter' in value && typeof value.chapter === 'number' &&
      Number.isSafeInteger(value.chapter) && value.chapter >= 0 && (!visited || visited.includes(value.chapter))) {
    return {kind:'chapter', chapter:value.chapter, scrollTop};
  }
}
