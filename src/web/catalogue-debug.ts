import {previewDevices, selectDevice, selectedDevice} from './device-preview.ts';
import {browserDebugAvailable, debugGlyph, debugSidebarOpen, desktopDebug, rememberDebugSidebar} from './debug-control.ts';
import {standaloneDisplay} from './home-screen.ts';
import {legacyProgressKey, storyProgressKey} from './progress-keys.ts';
import {catalogueTutorialCount, resetCatalogueTutorials} from './tutorial-progress.ts';

export function mountCatalogueDebug(app: HTMLElement, frame: HTMLElement, catalogue: string, manuscripts: string[], refreshLinks: () => void) {
  const button = document.createElement('button');
  button.type = 'button';
  button.className = 'debug-button catalogue-debug';
  button.title = 'Toggle carousel debug panel';
  button.setAttribute('aria-label', button.title);
  button.setAttribute('aria-controls', 'carousel-debug-panel');
  button.setAttribute('aria-expanded', 'false');
  button.innerHTML = debugGlyph;

  const panel = document.createElement('dialog');
  panel.id = 'carousel-debug-panel';
  panel.className = 'catalogue-debug-panel';
  panel.setAttribute('aria-labelledby', 'carousel-debug-title');
  panel.innerHTML = `<form method="dialog">
    <header><h2 id="carousel-debug-title">Carousel debug</h2><button aria-label="Close debug panel">×</button></header>
    <label class="device-preview-choice">Screen dimensions <select></select></label>
    <div class="tutorial-count-row"><span role="status"></span><button type="button" class="reset-catalogue">Reset tutorials and stories</button></div>
    <p role="alert"></p>
    <footer><button autofocus>Close</button></footer>
  </form>`;
  const device = panel.querySelector('select')!;
  for (const {id, label} of previewDevices) device.add(new Option(label, id));
  device.addEventListener('change', () => selectDevice(device.value));
  const count = panel.querySelector<HTMLElement>('[role="status"]')!;
  const error = panel.querySelector<HTMLElement>('[role="alert"]')!;
  function refreshCount() {
    try {
      const {shown, total} = catalogueTutorialCount(catalogue, manuscripts);
      count.textContent = `${shown}/${total} tutorials shown`;
    } catch {
      count.textContent = 'Tutorial count unavailable';
    }
  }
  panel.querySelector('.reset-catalogue')!.addEventListener('click', () => {
    try {
      resetCatalogueTutorials(catalogue, manuscripts);
      for (const manuscript of manuscripts) {
        const legacy = legacyProgressKey(manuscript);
        if (legacy) localStorage.removeItem(legacy);
        localStorage.removeItem(storyProgressKey(manuscript));
      }
      error.textContent = '';
    } catch {
      error.textContent = 'Could not finish resetting tutorials and stories in browser storage.';
    }
    refreshLinks();
    refreshCount();
  });
  function show() {
    // A dialog must be closed before switching between modal and nonmodal presentation.
    if (panel.open) panel.close();
    panel.setAttribute('closedby', desktopDebug.matches ? 'closerequest' : 'any');
    if (desktopDebug.matches) panel.show();
    else panel.showModal();
    button.setAttribute('aria-expanded', 'true');
  }
  function open() {
    device.value = selectedDevice.id;
    app.append(panel);
    error.textContent = '';
    refreshCount();
    show();
  }
  // Only user actions change the preference. Navigation and layout also close the dialog.
  panel.addEventListener('submit', () => rememberDebugSidebar(false));
  panel.addEventListener('cancel', () => rememberDebugSidebar(false));
  button.addEventListener('click', () => {
    if (panel.open) {
      rememberDebugSidebar(false);
      panel.close();
    } else {
      if (desktopDebug.matches) rememberDebugSidebar(true);
      open();
    }
  });
  panel.addEventListener('close', () => {
    if (panel.open) return;
    panel.remove();
    button.setAttribute('aria-expanded', 'false');
    if (!app.inert) button.focus({preventScroll:true});
  });
  desktopDebug.addEventListener('change', () => {
    if (!panel.open) {
      if (!app.inert) restoreSidebar();
      return;
    }
    if (app.inert && !desktopDebug.matches) panel.close();
    else {
      if (desktopDebug.matches && !app.inert) rememberDebugSidebar(true);
      show();
    }
  });
  window.addEventListener('storage', () => { if (panel.open) refreshCount(); });
  function restoreSidebar() {
    if (!desktopDebug.matches || !browserDebugAvailable()) return;
    if (debugSidebarOpen()) {
      if (!panel.open) open();
    } else if (panel.open) panel.close();
  }
  function sync() {
    if (browserDebugAvailable()) {
      frame.append(button);
      if (!app.inert) restoreSidebar();
    } else {
      panel.close();
      button.remove();
    }
  }
  sync();
  window.addEventListener('pageshow', event => {
    if (event.persisted && !app.inert) restoreSidebar();
  });
  standaloneDisplay.addEventListener('change', sync);
  return {
    refreshCountIfOpen() { if (panel.open) refreshCount(); },
    get sidebarOpen() { return desktopDebug.matches && panel.open; },
    close: () => panel.close(),
    restoreSidebar,
  };
}
