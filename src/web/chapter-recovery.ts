/** Older sessions stored only a flag. Use the chapter's action history when available. */
export function chapterCombinationCount(state: {actions?: unknown}, saved?: {combinations?: unknown; combined?: unknown}): number {
  const count = saved?.combinations;
  if (typeof count === 'number' && Number.isSafeInteger(count) && count >= 0) return count;
  if (saved?.combined === false) return 0;
  let recorded = 0;
  if (Array.isArray(state.actions)) {
    for (const action of state.actions) {
      if (action?.type === 'advance') recorded = 0;
      if (action?.type === 'combine') recorded++;
    }
  }
  return Math.max(recorded, Number(saved?.combined === true));
}

/** Inspect the saved snapshot without loading the manuscript or validating its game replay. */
export function catalogueStoryStatus(raw: string | null) {
  const fresh = {canContinue:false, earlierEntry:false};
  try {
    const saved = JSON.parse(raw ?? 'null');
    const state = saved?.state;
    if (!state || !Number.isInteger(state.chapter) || state.chapter < 0) return fresh;
    return {
      canContinue: state.completed === true || state.chapter > 0 || chapterCombinationCount(state, saved?.chapterSession) > 0,
      // New saves track real entry separately, so a debug checkpoint cannot teach Start.
      earlierEntry: saved.entryTracked !== true,
    };
  } catch { return fresh; }
}
