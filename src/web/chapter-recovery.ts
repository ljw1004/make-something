/** The catalogue reads only this header. The body belongs to the story player. */
export const progressVersion = 1;
export function preRelease(value:{version?:unknown;hash?:unknown;state?:{version?:unknown;actions?:unknown}}) {
  return value?.version === undefined && value?.state?.version === 1 &&
    Array.isArray(value.state.actions) && typeof value.hash === 'string';
}
export function resettable(raw:string|null) {
  if (!raw) return false;
  try {
    const saved = JSON.parse(raw);
    return saved?.version===progressVersion || preRelease(saved);
  } catch { return false; }
}
export function catalogueStoryStatus(raw: string | null) {
  try {
    const saved = JSON.parse(raw ?? 'null');
    return {canContinue:saved?.version===progressVersion && saved.canContinue===true};
  } catch { return {canContinue:false}; }
}
