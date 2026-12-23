/** Keep browser gestures out of play while leaving authored readings selectable. */
export function guardGameInput(root: HTMLElement) {
  const prevent = (event: Event) => event.preventDefault();
  const outsideReading = (event: Event) => {
    const target = event.target instanceof Element ? event.target : (event.target as Node | null)?.parentElement;
    if (!target?.closest('.reading-text') || target.closest('img')) event.preventDefault();
  };
  root.addEventListener('selectstart', outsideReading);
  root.addEventListener('contextmenu', outsideReading);
  root.addEventListener('dragstart', prevent);

  // Safari exposes pinch gestures separately from pointer events.
  for (const type of ['gesturestart', 'gesturechange', 'gestureend']) {
    root.addEventListener(type, prevent, { passive: false });
  }
  for (const type of ['touchstart', 'touchmove'] as const) {
    root.addEventListener(type, event => {
      // WebKit bug 296492: tap-then-hold can show the loupe despite user-select:none.
      // Board gestures use pointer events. Leave native taps on controls and readings.
      const target = event.target;
      const boardPress = type === 'touchstart' && target instanceof Element &&
        target.closest('.viewport') && !target.closest('[data-command], .hud-stack, a[href]');
      if (event.touches.length > 1 || boardPress) event.preventDefault();
    }, { passive: false });
  }
}

type Direction = 'undo' | 'redo';

export function historyShortcut(event: KeyboardEvent): Direction | undefined {
  if (event.defaultPrevented || event.isComposing || event.altKey || event.repeat ||
      event.target instanceof Element && event.target.closest('input, textarea, select, [contenteditable]')) return;
  const mac = /Mac|iPhone|iPad/.test(navigator.platform);
  if (mac ? !event.metaKey || event.ctrlKey : !event.ctrlKey || event.metaKey) return;
  const key = event.key.toLowerCase();
  if (key === 'z') return event.shiftKey ? 'redo' : 'undo';
  if (!mac && key === 'y' && !event.shiftKey) return 'redo';
}

export const swipeSlop = 8;

/** Observe a chord without taking capture from the normal board and item gestures. */
export class HistoryTap {
  private contacts = new Map<number, PointerEvent>();
  private start = 0;
  private count = 0;
  private slop = 0;

  get active() { return this.contacts.size > 0; }
  cancel() { this.contacts.clear(); }

  down(event: PointerEvent, empty: boolean, scale: number) {
    if (event.pointerType !== 'touch' || !empty) return this.cancel();
    if (event.isPrimary) {
      this.cancel();
      this.start = event.timeStamp;
      this.count = 0;
      this.slop = swipeSlop * scale;
    } else if (!this.active || this.count !== this.contacts.size || this.count === 3) {
      // All fingers must overlap. Never restart partway through a rejected gesture.
      return this.cancel();
    }
    this.contacts.set(event.pointerId, event);
    this.count++;
  }

  track(event: PointerEvent) {
    const down = this.contacts.get(event.pointerId);
    if (!down) return;
    const moved = (point: PointerEvent) =>
      Math.hypot(point.clientX - down.clientX, point.clientY - down.clientY) >= this.slop;
    if (moved(event) || event.getCoalescedEvents?.().some(moved)) this.cancel();
  }

  up(event: PointerEvent): Direction | undefined {
    this.track(event);
    if (!this.contacts.delete(event.pointerId) || this.active || event.timeStamp - this.start > 400) return;
    if (this.count === 2) return 'undo';
    if (this.count === 3) return 'redo';
  }
}
