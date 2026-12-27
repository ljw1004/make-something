/** The head script runs before the player module and bounds the wait even if a font stalls. */
export const playerFontsReady = document.documentElement.classList.contains('fonts-pending')
  ? new Promise<void>(resolve => document.addEventListener('player-fonts-settled', () => resolve(), {once:true}))
  : Promise.resolve();

// Only request an emphasis face when a story uses it. Reveal the whole
// passage together so it never has gaps where styled words will go.
const started = new Set<string>();
export function prepareEmphasis(container: Element) {
  if (!document.fonts) return;
  for (const [selector, variant, style] of [
    ['em', 'italic', 'italic'], ['strong', 'bold', 'bold'], ['strong em, em strong', 'bolditalic', 'bold italic'],
  ]) {
    if (started.has(variant) || !container.querySelector(selector)) continue;
    started.add(variant);
    const sheet = document.getElementById('pagella-' + variant);
    if (!sheet) continue;
    const root = document.documentElement;
    const pending = variant + '-pending';
    root.classList.add(pending);
    const reveal = (loaded: boolean) => {
      clearTimeout(limit);
      if (!loaded) {
        sheet.remove();
        root.classList.add(variant + '-failed');
      }
      root.classList.remove(pending);
    };
    const limit = window.setTimeout(() => reveal(false), 2000);
    document.fonts.load(style + ' 16px "MSW Pagella"').then(faces => reveal(faces.length > 0), () => reveal(false));
  }
}
