import type {BoardRect} from './board-geometry.ts';

/** Measure transient badges once per render; dragging reuses the measurements. */
export class IconNames {
  private measurements = new WeakMap<HTMLElement, {label: HTMLElement; width: number; height: number; ownerWidth: number; ownerHeight: number}>();

  measure(element: HTMLElement) {
    const label = element.querySelector<HTMLElement>('.icon-name');
    if (!label) return;
    const previous = label.style.cssText;
    label.style.display = 'block'; label.style.visibility = 'hidden';
    this.measurements.set(element, {label, width: label.offsetWidth, height: parseFloat(getComputedStyle(label).height), ownerWidth: element.offsetWidth, ownerHeight: element.offsetHeight});
    label.style.cssText = previous;
  }

  headroom(element: HTMLElement) { return this.measurements.get(element)?.height ?? 0; }

  creationBounds(element: HTMLElement, bounds: BoardRect): BoardRect {
    const above = Math.min(this.headroom(element), Math.max(0, bounds.height - element.offsetHeight));
    return {...bounds, y: bounds.y + above, height: bounds.height - above};
  }

  follow(element: HTMLElement) {
    this.measurements.get(element)?.label.removeAttribute('style');
  }

  /** Position the resting badge and return its rectangle in panel coordinates. */
  position(element: HTMLElement, boardWidth: number, boardLeft = 0, boardTop = 0): BoardRect | undefined {
    const measured = this.measurements.get(element); if (!measured) return;
    // Item left is its edge; a hotspot's authored left is its centre.
    const x = parseFloat(element.style.left) - (element.dataset.hotspot ? measured.ownerWidth / 2 : 0);
    const centered = (measured.ownerWidth - measured.width) / 2;
    const left = Math.max(boardLeft - x, Math.min(boardLeft + boardWidth - x - measured.width, centered));
    measured.label.style.left = `${left}px`;
    measured.label.style.transform = 'none';
    // At the top edge the resting badge can overlap the image to stay legible.
    const y = parseFloat(element.style.top) - (element.dataset.hotspot ? measured.ownerHeight / 2 : 0);
    measured.label.style.top = y - boardTop < measured.height ? `${boardTop - y}px` : 'auto';
    measured.label.style.bottom = y - boardTop < measured.height ? 'auto' : '100%';
    return {x: x + left, y: Math.max(boardTop, y - measured.height), width: measured.width, height: measured.height};
  }
}
