/** Legacy movement flags are not evidence of a combination in this chapter. */
export function hasChapterCombination(state: {actions?: unknown}, saved?: {combined?: unknown}): boolean {
  if (typeof saved?.combined === 'boolean') return saved.combined;
  if (!Array.isArray(state.actions)) return false;
  const arrival = state.actions.findLastIndex(action => action?.type === 'advance');
  return state.actions.slice(arrival + 1).some(action => action?.type === 'combine');
}

/** Inspect the saved snapshot without loading the manuscript or validating its game replay. */
export function catalogueStoryStatus(raw: string | null) {
  const fresh = {canContinue:false, earlierEntry:false};
  try {
    const saved = JSON.parse(raw ?? 'null');
    const state = saved?.state;
    if (!state || !Number.isInteger(state.chapter) || state.chapter < 0) return fresh;
    return {
      canContinue: state.completed === true || state.chapter > 0 || hasChapterCombination(state, saved?.chapterSession),
      // New saves track real entry separately, so a debug checkpoint cannot teach Start.
      earlierEntry: saved.entryTracked !== true,
    };
  } catch { return fresh; }
}
