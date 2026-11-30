import {layoutRect, previewScale} from './device-preview.ts';
import {containsPoint} from './hotspot-view.ts';
import './tutorial.css';

type Modality = 'mouse' | 'touch' | 'pen' | 'unknown';
type Cue = {kind: 'drag'; source: HTMLElement; target: HTMLElement}
  | {kind: 'hotspot'; sources: HTMLElement[]; target: HTMLElement; receiver?: HTMLElement}
  | {kind: 'goals' | 'encyclopedia'; target: HTMLElement};
const tapRippleRadius = 26;
const dragContactRadius = 12;
const travelStart = .18;
const travelDuration = .4;
const fadeStart = .65;
const fadeEnd = .78;
interface Point {x: number; y: number}
interface Track {ghost: HTMLDivElement; path: SVGPathElement; edging: SVGPathElement; arrow: SVGPathElement}
const svgNS = 'http://www.w3.org/2000/svg';
const sources = (cue?: Cue): HTMLElement[] => cue?.kind === 'drag' ? [cue.source] : cue?.kind === 'hotspot' ? cue.sources : [];
const receiver = (cue: Cue) => cue.kind === 'hotspot' ? cue.receiver ?? cue.target : cue.target;
const opacityAt = (phase: number) => phase < .1 ? Math.max(0, phase / .1) : phase > fadeStart ? Math.max(0, (fadeEnd - phase) / (fadeEnd - fadeStart)) : 1;

/** Decorative only: no focus targets, game identities, pointer handlers or state mutations. */
export class TutorialOverlay {
  private root = document.createElement('div');
  private svg = document.createElementNS(svgNS, 'svg');
  private gesture = document.createElement('div');
  private label = document.createElement('div');
  private labelFit?: {room: number; fontSize: string; width: number; height: number};
  private tracks: Track[] = [];
  private cue?: Cue;
  private visibleKind?: Cue['kind'];
  private frame = 0;
  private epoch = 0;
  private appearance = '';
  private interacting = false;
  private motion = matchMedia('(prefers-reduced-motion: reduce)');
  private outline = document.createElementNS(svgNS, 'rect');
  private host: HTMLElement;

  constructor(host: HTMLElement, private readonly onShown: (kind: Cue['kind']) => void) {
    this.host = host;
    this.root.className = 'tutorial-overlay fixed-locations';
    this.root.setAttribute('aria-hidden', 'true'); this.root.inert = true; this.root.hidden = true;
    this.outline.setAttribute('class', 'tutorial-target'); this.outline.setAttribute('rx', '9');
    this.svg.append(this.outline);
    this.gesture.className = 'tutorial-gesture';
    this.gesture.innerHTML = `<svg viewBox="-20 -20 64 64">
      <circle class="tutorial-ripple" r="${tapRippleRadius}"/>
      <g class="tutorial-pointer">
        <circle class="tutorial-contact" r="${dragContactRadius}"/>
        <path class="tutorial-cursor" d="M0 0 0 27 7 20 13 33 19 30 13 18 23 18Z"/>
        <path class="tutorial-hand" transform="rotate(-18)" d="M-4 24V4a4 4 0 0 1 8 0v13c0-5 8-5 8 1v1c0-5 8-3 8 2v2c0-5 8-3 8 2v6c0 6-4 10-7 13H5c-4 0-7-2-9-5l-9-11c-3-4 2-8 5-5l4 4ZM4 17v8m8-6v7m8-3v5"/>
      </g>
    </svg>`;
    this.label.className = 'tutorial-label';
    this.label.id = 'tutorial-instruction';
    this.root.append(this.svg, this.gesture, this.label); host.append(this.root);
  }

  modality(pointerType: string) {
    const mode: Modality = pointerType === 'mouse' || pointerType === 'touch' || pointerType === 'pen' ? pointerType : 'unknown';
    if (this.root.dataset.modality === mode) return;
    this.root.dataset.modality = mode;
    if (this.cue) this.updateLabel(this.cue.kind);
  }

  private updateLabel(kind: Cue['kind']) {
    const mouse = this.root.dataset.modality === 'mouse';
    const labels = {
      drag: 'Drag and drop. It highlights what you can combine.',
      hotspot: 'Some combinations happen at a hotspot',
      goals: mouse ? 'Click for chapter instructions' : 'Tap for chapter instructions',
      encyclopedia: mouse ? 'Double-click for encyclopedia' : 'Double-tap for encyclopedia',
    };
    if (this.label.textContent !== labels[kind]) {
      this.label.textContent = labels[kind];
      this.labelFit = undefined;
    }
  }

  dragging(active: boolean) {
    if (this.interacting === active) return;
    this.interacting = active; this.epoch = performance.now();
    this.root.classList.toggle('tutorial-interacting', active);
  }

  /** The controller can fall through to a lower-priority cue when this one cannot be shown. */
  show(cue?: Cue): boolean {
    if (cue && !this.destination(cue)) return false;
    if (this.cue && this.cue.target !== cue?.target && this.cue.target.getAttribute('aria-describedby') === this.label.id) {
      this.cue.target.removeAttribute('aria-describedby');
    }
    if (this.cue?.kind === 'goals' && (cue?.kind !== 'goals' || cue.target !== this.cue.target)) {
      this.cue.target.classList.remove('tutorial-goals-target');
    }
    if (!cue) {
      this.cue = undefined; this.visibleKind = undefined; this.root.hidden = true;
      cancelAnimationFrame(this.frame); this.frame = 0; this.clearTracks();
      return false;
    }
    const elements = sources(cue), previous = sources(this.cue);
    const appearance = JSON.stringify(elements.map(source => source.innerHTML));
    const changed = this.appearance !== appearance || this.cue?.kind !== cue.kind || this.cue.target !== cue.target ||
      receiver(this.cue) !== receiver(cue) || elements.length !== previous.length || elements.some((source, index) => source !== previous[index]);
    this.appearance = appearance; this.cue = cue; this.root.dataset.tutorial = cue.kind;
    this.root.classList.toggle('tutorial-tapping', cue.kind === 'goals' || cue.kind === 'encyclopedia');
    if (changed) this.updateLabel(cue.kind);
    cue.target.setAttribute('aria-describedby', this.label.id);
    if (cue.kind === 'goals') cue.target.classList.add('tutorial-goals-target');
    if (changed) {
      this.epoch = performance.now(); this.clearTracks();
      elements.forEach(source => {
        const path = (className: string) => {
          const node = document.createElementNS(svgNS, 'path'); node.setAttribute('class', className);
          this.svg.insertBefore(node, this.outline); return node;
        };
        const ghost = document.createElement('div'); ghost.className = 'tutorial-ghost';
        const copy = document.createElement('div'); copy.className = 'tutorial-copy'; copy.innerHTML = source.innerHTML;
        for (const element of copy.querySelectorAll('*')) {
          for (const attribute of [...element.attributes]) if (/^(id|data-|aria-|tabindex|title)/.test(attribute.name)) element.removeAttribute(attribute.name);
        }
        copy.querySelectorAll('.reading-indicator,.icon-name').forEach(element => element.remove());
        ghost.append(copy); this.root.insertBefore(ghost, this.gesture);
        this.tracks.push({ghost, edging: path('tutorial-path-edge'), path: path('tutorial-path'), arrow: path('tutorial-arrow')});
      });
    }
    elements.forEach((source, index) => {
      const copy = this.tracks[index].ghost.firstElementChild as HTMLElement;
      const appearance = getComputedStyle(source);
      // Refresh responsive typography and fractional dimensions even when the content is unchanged.
      for (const property of ['width', 'height', 'padding', 'border', 'border-radius', 'background', 'box-shadow', 'font', 'line-height', 'color', 'text-align', 'overflow-wrap']) copy.style.setProperty(property, appearance.getPropertyValue(property));
      const slots = source.querySelectorAll('.slot');
      copy.querySelectorAll<HTMLElement>('.slot').forEach((slot, slotIndex) => {
        const style = getComputedStyle(slots[slotIndex]);
        for (const property of ['display', 'height', 'line-height', 'border', 'border-radius', 'margin-top', 'font-size', 'overflow', 'white-space', 'text-overflow', 'background']) slot.style.setProperty(property, style.getPropertyValue(property));
      });
    });
    if (!this.frame) this.frame = requestAnimationFrame(this.draw);
    return true;
  }

  private clearTracks() {
    this.tracks.forEach(({ghost, path, edging, arrow}) => {ghost.remove(); path.remove(); edging.remove(); arrow.remove();});
    this.tracks = [];
  }

  private rect(element: Element) { return layoutRect(element, previewScale(this.host)); }

  private destination(cue: Cue, host = this.rect(this.host)): Point | undefined {
    const visible = (element: HTMLElement) => {
      const r = this.rect(element);
      return element.isConnected && r.width > 0 && r.height > 0 && r.left >= host.left && r.right <= host.right + 1 && r.top >= host.top && r.bottom <= host.bottom + 1;
    };
    if (document.hidden || ![cue.target, receiver(cue), ...sources(cue)].every(visible)) return;
    const target = this.rect(receiver(cue));
    if (cue.kind === 'drag' || cue.kind === 'hotspot') return {x: target.x + target.width / 2, y: target.y + target.height / 2};
    // An overlapping object can intercept a tap. Aim at an uncovered point.
    const points = [0.5, 0.25, 0.75, 0.1, 0.9].flatMap(x => [0.5, 0.25, 0.75].map(y => ({x: target.x + x * target.width, y: target.y + y * target.height})));
    const scale = previewScale(this.host);
    return points.find(p => cue.target.contains(document.elementFromPoint(p.x * scale, p.y * scale)));
  }

  private scene(cue: Cue, host: DOMRect) {
    // Goals live in the HUD. Items can also belong to an earlier, differently framed scene.
    const chapter = cue.target.closest('.chapter-panel');
    if (chapter) return this.rect(chapter);
    const viewport = this.host.querySelector<HTMLElement>('.viewport');
    const position = viewport ? Math.round(viewport.scrollLeft / viewport.clientWidth) : 0;
    const panel = viewport?.querySelectorAll('.chapter-panel')[position];
    return panel ? this.rect(panel) : host;
  }

  private fitLabel(room: number) {
    const style = getComputedStyle(this.label), fontSize = style.fontSize;
    if (this.labelFit?.room === room && this.labelFit.fontSize === fontSize) return this.labelFit;

    // Let the browser wrap and balance the text, then shrink the frame to the rendered lines.
    this.label.style.setProperty('--label-room', `${room}px`);
    this.label.style.removeProperty('width');
    const text = document.createRange();
    text.selectNodeContents(this.label);
    const textWidth = text.getBoundingClientRect().width / previewScale(this.host);
    const bordersAndPadding = [style.paddingLeft, style.paddingRight, style.borderLeftWidth, style.borderRightWidth]
      .reduce((total, edge) => total + parseFloat(edge), 0);
    this.label.style.width = `${Math.ceil(textWidth + bordersAndPadding)}px`;
    const {width, height} = this.rect(this.label);
    return this.labelFit = {room, fontSize, width, height};
  }

  private positionLabel(cue: Cue, host: DOMRect, scene: DOMRect, point: Point, target: DOMRect) {
    const margin = 8, gap = 9;
    const xMin = Math.max(host.left, scene.left) - host.left + margin;
    const xMax = Math.min(host.right, scene.right) - host.left - margin;
    const sceneTop = scene.top - host.top;
    const yMin = Math.max(0, sceneTop) + margin;
    const yMax = Math.min(host.height, sceneTop + scene.height) - margin;
    const {width, height} = this.fitLabel(Math.max(0, Math.floor(xMax - xMin)));
    const left = Math.max(xMin, Math.min(xMax - width, point.x - width / 2));
    let aboveClearance = cue.kind === 'hotspot' ? dragContactRadius + 2 : tapRippleRadius;
    let belowClearance = 44 + gap;
    if (cue.kind === 'drag') {
      // Large hotspot hitboxes can span much of the scene. Keep the label close to the landing point.
      const clearance = cue.target.hasAttribute('data-hotspot')
        ? (Math.max(dragContactRadius, this.rect(cue.source).height / 2) + gap) / 2
        : target.height / 2 + gap;
      aboveClearance = belowClearance = clearance;
    }
    const above = point.y - aboveClearance - height;
    const below = point.y + belowClearance;
    const placeBelow = cue.kind !== 'hotspot' && above < yMin && below + height <= yMax;
    this.label.style.visibility = cue.kind === 'drag' && above < yMin && !placeBelow ? 'hidden' : '';
    const top = Math.max(yMin, Math.min(yMax - height, placeBelow ? below : above));
    this.label.style.transform = `translate(${left}px, ${top}px)`;
  }

  private draw = (now: number) => {
    this.frame = 0;
    const cue = this.cue;
    if (!cue) return;
    const host = this.rect(this.host), scene = this.scene(cue, host);
    for (const [edge, inset] of Object.entries({
      top: scene.top - host.top, right: host.right - scene.right,
      bottom: host.bottom - scene.bottom, left: scene.left - host.left,
    })) this.root.style.setProperty(`--tutorial-clip-${edge}`, `${Math.max(0, inset)}px`);
    const destination = this.destination(cue, host);
    this.root.hidden = !destination;
    const visibleKind = destination && !this.interacting ? cue.kind : undefined;
    if (visibleKind !== this.visibleKind) {
      this.visibleKind = visibleKind;
      if (visibleKind) this.onShown(visibleKind);
    }
    if (destination) {
      const target = this.rect(cue.target);
      const end = {x: destination.x - host.x, y: destination.y - host.y};
      for (const [key, value] of Object.entries({x: target.x-host.x-4, y: target.y-host.y-4, width: target.width+8, height: target.height+8})) this.outline.setAttribute(key, String(value));
      const reduced = this.motion.matches;
      this.root.classList.toggle('tutorial-still', reduced);
      const paired = this.tracks.length === 2;
      // Two complete pickup/release gestures, retaining the first ghost until the second ends.
      const elapsed = (now - this.epoch) % (paired ? 6200 : 3400);
      const active = paired && elapsed >= 2800 ? 1 : 0;
      const phase = (elapsed - active * 2800) / 3400;
      const opacity = opacityAt(phase);
      let gesturePosition = end;
      sources(cue).forEach((element, index) => {
        const source = this.rect(element), track = this.tracks[index];
        const start = {x: source.x + source.width / 2 - host.x, y: source.y + source.height / 2 - host.y};
        const dx = end.x - start.x, dy = end.y - start.y, length = Math.max(1, Math.hypot(dx, dy));
        const bow = Math.min(36, length * .16);
        const control = {x: Math.max(12, Math.min(host.width - 12, (start.x + end.x) / 2 - dy / length * bow)), y: (start.y + end.y) / 2 + dx / length * bow};
        const point = (t: number): Point => ({x: (1-t)**2 * start.x + 2*(1-t)*t*control.x + t*t*end.x, y: (1-t)**2 * start.y + 2*(1-t)*t*control.y + t*t*end.y});
        const path = `M${start.x} ${start.y} Q${control.x} ${control.y} ${end.x} ${end.y}`;
        track.path.setAttribute('d', path); track.edging.setAttribute('d', path);
        const angle = Math.atan2(end.y - control.y, end.x - control.x), wing = 8;
        track.arrow.setAttribute('d', `M${end.x-wing*Math.cos(angle-.55)} ${end.y-wing*Math.sin(angle-.55)} L${end.x} ${end.y} L${end.x-wing*Math.cos(angle+.55)} ${end.y-wing*Math.sin(angle+.55)}`);
        const localPhase = (elapsed - index * 2800) / 3400;
        const travel = Math.max(0, Math.min(1, (localPhase - travelStart) / travelDuration));
        const position = point(travel * travel * (3 - 2 * travel));
        if (index === active) gesturePosition = position;
        const ghostOpacity = paired && index === 0
          ? Math.min(1, elapsed / 340) * (active === 1 && phase > fadeStart ? opacity : 1)
          : opacityAt(localPhase);
        track.ghost.style.transform = `translate(${position.x-source.width/2}px,${position.y-source.height/2}px)`;
        track.ghost.style.opacity = String(ghostOpacity * .48);
        const copy = track.ghost.firstElementChild as HTMLElement;
        copy.style.transform = `scale(${source.width / parseFloat(copy.style.width)},${source.height / parseFloat(copy.style.height)})`;
      });
      this.gesture.style.transform = `translate(${gesturePosition.x}px,${gesturePosition.y}px)`;
      if (!this.interacting) this.positionLabel(cue, host, scene, end, target);
      const tapping = cue.kind === 'goals' || cue.kind === 'encyclopedia';
      this.gesture.style.opacity = String(tapping ? 1 : opacity);
      this.gesture.classList.toggle('tutorial-press', !tapping && phase >= .12 && phase < .6);
      const openingDrag = cue.kind === 'drag' && !reduced && !this.interacting && phase < fadeEnd;
      this.outline.classList.toggle('tutorial-target-jiggling', openingDrag);
      let gold = false;
      if (openingDrag && phase >= travelStart) {
        // The tutorial grabs the centre of the copy, so its pointer is the drop point.
        const circular = cue.target.classList.contains('hotspot-circular');
        const diameter = Math.min(target.width, target.height);
        const width = circular ? diameter : target.width, height = circular ? diameter : target.height;
        gold = containsPoint({x: end.x - width / 2, y: end.y - height / 2, width, height, circular}, gesturePosition);
      }
      this.outline.classList.toggle('tutorial-target-gold', gold);
      this.outline.style.opacity = String(reduced || this.interacting || tapping ? .65 : .45 + opacity * (gold ? .55 : .4));
    }
    this.frame = requestAnimationFrame(this.draw);
  };
}
