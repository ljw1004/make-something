import {placePartnerTooltips} from './partner-tooltip-layout.ts';
import {layoutRect, previewScale} from './device-preview.ts';
import {containsPoint} from './hotspot-view.ts';
import {openBook} from './encyclopedia.ts';
import {dragContactRadius, tutorialGesture} from './tutorial-gesture.ts';

type Modality = 'mouse' | 'touch' | 'pen' | 'unknown';
export type TutorialCue = {kind: 'drag'; source: HTMLElement; target: HTMLElement}
  | {kind: 'hotspot'; sources: HTMLElement[]; target: HTMLElement; receiver?: HTMLElement}
  | {kind: 'remaining-goals' | 'options'; target: HTMLElement; partners?: never}
  | {kind: 'encyclopedia'; target: HTMLElement}
  | {kind: 'explore'; target: HTMLElement; partners?: HTMLElement[]};
type BoardCue = Extract<TutorialCue, {kind:'explore' | 'remaining-goals' | 'options'}>;
const isBoardCue = (cue: TutorialCue): cue is BoardCue =>
  cue.kind === 'explore' || cue.kind === 'remaining-goals' || cue.kind === 'options';
const nameGap = 6;
const travelStart = .18;
const travelDuration = .4;
const fadeStart = .65;
const fadeEnd = .78;
interface Point {x: number; y: number}
interface Track {ghost: HTMLDivElement; path: SVGPathElement; edging: SVGPathElement; arrow: SVGPathElement; arrowEdge: SVGPathElement}
const svgNS = 'http://www.w3.org/2000/svg';
const sources = (cue?: TutorialCue): HTMLElement[] => cue?.kind === 'drag' ? [cue.source] : cue?.kind === 'hotspot' ? cue.sources : [];
const namedItems = (cue?: TutorialCue): HTMLElement[] =>
  cue?.kind === 'drag' ? [cue.source, cue.target] : cue?.kind === 'encyclopedia' ? [cue.target] : [];
const instructionOwner = (cue: TutorialCue) => cue.kind === 'drag' ? cue.source : cue.target;
const receiver = (cue: TutorialCue) => cue.kind === 'hotspot' ? cue.receiver ?? cue.target : cue.target;
const opacityAt = (phase: number) => phase < .1 ? Math.max(0, phase / .1) : phase > fadeStart ? Math.max(0, (fadeEnd - phase) / (fadeEnd - fadeStart)) : 1;

/** Decorative only: no focus targets, game identities, pointer handlers or state mutations. */
export class TutorialOverlay {
  private root = document.createElement('div');
  private svg = document.createElementNS(svgNS, 'svg');
  private gesture = document.createElement('div');
  private label = document.createElement('div');
  private labelFits = new WeakMap<HTMLElement, {text: string | null; room: number; fontSize: string; width: number; height: number}>();
  private extraPartners: {label: HTMLElement; outline: SVGRectElement}[] = [];
  private partnerLayout?: {geometry: string; positions: DOMRect[]};
  private tracks: Track[] = [];
  private cue?: TutorialCue;
  private visibleKind?: TutorialCue['kind'];
  private frame = 0;
  private epoch = 0;
  private appearance = '';
  private interacting = false;
  private motion = matchMedia('(prefers-reduced-motion: reduce)');
  private outline = document.createElementNS(svgNS, 'rect');
  private host: HTMLElement;

  constructor(host: HTMLElement, private readonly onShown: (kind: TutorialCue['kind']) => boolean) {
    this.host = host;
    this.root.className = 'tutorial-overlay fixed-locations';
    this.root.setAttribute('aria-hidden', 'true'); this.root.inert = true; this.root.hidden = true;
    this.outline.setAttribute('class', 'tutorial-target'); this.outline.setAttribute('rx', '9');
    this.svg.append(this.outline);
    this.gesture.className = 'tutorial-gesture';
    this.gesture.innerHTML = tutorialGesture;
    this.label.className = 'tutorial-label';
    this.label.id = 'tutorial-instruction';
    this.root.append(this.svg, this.gesture, this.label); host.append(this.root);
  }

  modality(pointerType: string) {
    const mode: Modality = pointerType === 'mouse' || pointerType === 'touch' || pointerType === 'pen' ? pointerType : 'unknown';
    if (this.root.dataset.modality === mode) return;
    this.root.dataset.modality = mode;
    if (this.cue) this.updateLabel(this.cue);
  }

  private updateLabel(cue: TutorialCue) {
    const mouse = this.root.dataset.modality === 'mouse';
    let text: string;
    switch (cue.kind) {
      case 'drag': text = 'Pick up an item, and combine it with another'; break;
      case 'hotspot': text = 'Some combinations happen at a hotspot'; break;
      case 'encyclopedia': {
        const gesture = mouse ? 'Double-click' : 'Double-tap';
        if (this.label.textContent !== `${gesture} for Encyclopedia`) {
          this.label.innerHTML = `${gesture} for <span class="tutorial-book-word">${openBook}Encyclopedia</span>`;
        }
        return;
      }
      case 'options': text = mouse ? 'Click here for options' : 'Tap here for options'; break;
      case 'remaining-goals': text = 'Complete remaining goals'; break;
      case 'explore':
        if (!cue.partners) text = 'Choose a goal. Pick up something that might help.';
        else if (!cue.partners.length) text = "This one can't combine yet: try another";
        else text = 'The outline means you can combine it here';
    }
    if (this.label.textContent !== text) this.label.textContent = text;
  }

  dragging(active: boolean) {
    if (this.interacting === active) return;
    this.interacting = active; this.epoch = performance.now();
    this.root.classList.toggle('tutorial-interacting', active);
    for (const element of namedItems(this.cue)) element.classList.toggle('tutorial-named', !active);
  }

  /** The controller can fall through to a lower-priority cue when this one cannot be shown. */
  show(cue?: TutorialCue): boolean {
    if (cue && !this.destination(cue)) return false;
    const oldOwner = this.cue && instructionOwner(this.cue), owner = cue && instructionOwner(cue);
    if (oldOwner && oldOwner !== owner && oldOwner.getAttribute('aria-describedby') === this.label.id) {
      oldOwner.removeAttribute('aria-describedby');
    }
    const names = namedItems(cue);
    for (const element of namedItems(this.cue)) {
      if (!names.includes(element)) {
        element.classList.remove('tutorial-named', 'tutorial-reading', 'tutorial-below', 'tutorial-spaced');
        element.style.removeProperty('--plate-left');
        element.style.removeProperty('--plate-top');
      }
    }
    for (const element of names) {
      element.classList.toggle('tutorial-named', !this.interacting);
      element.classList.toggle('tutorial-reading', cue?.kind === 'encyclopedia');
    }
    this.setPartnerCount(cue?.kind === 'explore' ? cue.partners?.length ?? 0 : 0);
    if (!cue) {
      this.root.classList.remove('tutorial-new-reminder');
      this.cue = undefined; this.visibleKind = undefined; this.root.hidden = true;
      cancelAnimationFrame(this.frame); this.frame = 0; this.clearTracks();
      return false;
    }
    const elements = sources(cue), previous = sources(this.cue);
    const appearance = JSON.stringify(elements.map(source => source.innerHTML));
    const changed = this.appearance !== appearance || this.cue?.kind !== cue.kind || this.cue.target !== cue.target ||
      receiver(this.cue) !== receiver(cue) || elements.length !== previous.length || elements.some((source, index) => source !== previous[index]);
    this.appearance = appearance; this.cue = cue; this.root.dataset.tutorial = cue.kind;
    this.root.classList.toggle('tutorial-tapping', cue.kind === 'encyclopedia');
    this.root.classList.toggle('tutorial-empty-pickup', cue.kind === 'explore' && cue.partners?.length === 0);
    if (changed && isBoardCue(cue)) {
      this.outline.classList.remove('tutorial-target-jiggling', 'tutorial-target-gold');
      this.outline.style.removeProperty('opacity');
    }
    this.updateLabel(cue);
    instructionOwner(cue).setAttribute('aria-describedby', this.label.id);
    this.root.classList.toggle('tutorial-idle-pickup', cue.kind === 'explore' && !cue.partners);
    if (changed) {
      this.epoch = performance.now(); this.clearTracks();
      this.label.classList.remove('tutorial-joined', 'tutorial-below');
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
        this.tracks.push({ghost, edging: path('tutorial-path-edge'), path: path('tutorial-path'),
          arrowEdge: path('tutorial-arrow-edge'), arrow: path('tutorial-arrow')});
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

  private setPartnerCount(count: number) {
    this.outline.classList.toggle('tutorial-partner-target', count > 0);
    // The first target uses the overlay's existing outline and label.
    const extra = Math.max(0, count - 1);
    for (const {outline, label} of this.extraPartners.splice(extra)) { outline.remove(); label.remove(); }
    while (this.extraPartners.length < extra) {
      const outline = document.createElementNS(svgNS, 'rect');
      outline.setAttribute('class', 'tutorial-target tutorial-partner-target'); outline.setAttribute('rx', '9');
      const label = document.createElement('div');
      label.className = 'tutorial-label'; label.textContent = 'or here';
      this.svg.append(outline); this.root.append(label);
      this.extraPartners.push({outline, label});
    }
  }

  private clearTracks() {
    for (const {ghost, edging, path, arrowEdge, arrow} of this.tracks) {
      ghost.remove(); edging.remove(); path.remove(); arrowEdge.remove(); arrow.remove();
    }
    this.tracks = [];
  }

  private rect(element: Element) { return layoutRect(element, previewScale(this.host)); }

  private destination(cue: TutorialCue, host = this.rect(this.host)): Point | undefined {
    const visible = (element: HTMLElement) => {
      const r = this.rect(element);
      return element.isConnected && r.width > 0 && r.height > 0 && r.left >= host.left && r.right <= host.right + 1 && r.top >= host.top && r.bottom <= host.bottom + 1;
    };
    if (document.hidden || !cue.target.isConnected) return;
    if (cue.kind !== 'explore' && cue.kind !== 'remaining-goals' && ![cue.target, receiver(cue), ...sources(cue)].every(visible)) return;
    const target = this.rect(receiver(cue));
    if (!target.width || !target.height) return;
    if (cue.kind !== 'encyclopedia') return {x: target.x + target.width / 2, y: target.y + target.height / 2};
    // An overlapping object can intercept a tap. Aim at an uncovered point.
    const points = [0.5, 0.25, 0.75, 0.1, 0.9].flatMap(x => [0.5, 0.25, 0.75].map(y => ({x: target.x + x * target.width, y: target.y + y * target.height})));
    const scale = previewScale(this.host);
    return points.find(p => cue.target.contains(document.elementFromPoint(p.x * scale, p.y * scale)));
  }

  private scene(cue: TutorialCue, host: DOMRect) {
    const anchor = cue.kind === 'explore' ? cue.partners?.[0] ?? cue.target : cue.target;
    const chapter = anchor.closest('.chapter-panel') ?? anchor.closest('.scene-page')?.querySelector('.scene-panel');
    if (chapter) return this.rect(chapter);
    const viewport = this.host.querySelector<HTMLElement>('.viewport');
    const position = viewport ? Math.round(viewport.scrollLeft / viewport.clientWidth) : 0;
    const panel = viewport?.querySelectorAll('.chapter-panel')[position];
    return panel ? this.rect(panel) : host;
  }

  private fitLabel(label: HTMLElement, room: number) {
    const style = getComputedStyle(label), fontSize = style.fontSize;
    const previous = this.labelFits.get(label);
    if (previous?.room === room && previous.fontSize === fontSize && previous.text === label.textContent) return previous;

    // Let the browser wrap and balance the text, then shrink the frame to the rendered lines.
    label.style.setProperty('--label-room', `${room}px`);
    label.style.removeProperty('width');
    if (this.cue?.kind !== 'drag') {
      const text = document.createRange();
      text.selectNodeContents(label);
      const textWidth = text.getBoundingClientRect().width / previewScale(this.host);
      const bordersAndPadding = [style.paddingLeft, style.paddingRight, style.borderLeftWidth, style.borderRightWidth]
        .reduce((total, edge) => total + parseFloat(edge), 0);
      label.style.width = `${Math.ceil(textWidth + bordersAndPadding)}px`;
    }
    const {width, height} = this.rect(label);
    const fit = {text: label.textContent, room, fontSize, width, height};
    this.labelFits.set(label, fit);
    return fit;
  }

  /** Keep the live name and its gameplay lettering. Only the tutorial moves its backing. */
  private positionName(item: HTMLElement, bounds: DOMRect, host: DOMRect, scene: DOMRect, below = false) {
    const name = item.querySelector('.icon-name');
    if (!name) return;
    const {width, height} = this.rect(name);
    const left = Math.max(host.left, scene.left), right = Math.min(host.right, scene.right);
    const x = Math.max(left, Math.min(right - width, bounds.left + (bounds.width - width) / 2));
    const y = below ? bounds.bottom + nameGap : Math.max(host.top, scene.top, bounds.top - height - nameGap);
    item.style.setProperty('--plate-left', `${x - bounds.left}px`);
    item.style.setProperty('--plate-top', `${y - bounds.top}px`);
    return new DOMRect(x, y, width, height);
  }

  private positionLabel(cue: TutorialCue, host: DOMRect, scene: DOMRect, point: Point, target: DOMRect) {
    const label = this.label;
    const margin = 8, gap = cue.kind === 'options' ? 4 : 9;
    const xMin = Math.max(host.left, scene.left) - host.left + margin;
    const xMax = Math.min(host.right, scene.right) - host.left - margin;
    const sceneTop = scene.top - host.top;
    const yMin = Math.max(0, sceneTop) + margin;
    const yMax = Math.min(host.height, sceneTop + scene.height) - margin;
    const {width, height} = this.fitLabel(label, Math.max(0, Math.floor(xMax - xMin)));
    const leftFor = (center: number) => Math.max(xMin, Math.min(xMax - width, center - width / 2));
    let left = leftFor(point.x), top: number;
    if (cue.kind === 'drag' || cue.kind === 'encyclopedia') {
      const item = instructionOwner(cue);
      const bounds = this.rect(item);
      const destination = cue.kind === 'drag' && this.positionName(cue.target, target, host, scene);
      const badge = item.querySelector('.icon-name');
      const nameHeight = badge ? this.rect(badge).height + nameGap : 0;
      const roomAbove = bounds.top - host.top - yMin, roomBelow = yMax - (bounds.bottom - host.top);
      // Keep an upward demonstration clear, and leave a gap above a neighbouring name
      // so only the source appears joined to the instruction.
      const below = roomBelow >= height + nameHeight &&
        (roomAbove < height + nameHeight || (cue.kind === 'drag' && target.bottom <= bounds.top));
      const spaced = !!(badge && destination && !below && roomAbove >= height + 35 + nameGap &&
        Math.abs(bounds.top - target.top) < 6 && Math.abs(destination.x + destination.width / 2 -
          (bounds.x + bounds.width / 2)) < (width + destination.width) / 2);
      item.classList.toggle('tutorial-spaced', spaced);
      item.classList.toggle('tutorial-below', below);
      const name = this.positionName(item, bounds, host, scene, below);
      const text = cue.kind === 'encyclopedia' && item.querySelector('.item-label');
      const anchor = name ?? (text ? this.rect(text) : bounds);
      const centerX = anchor.left + anchor.width / 2 - host.left;
      left = leftFor(centerX);
      top = (below ? anchor.bottom : anchor.top - height) - host.top;
      label.classList.toggle('tutorial-joined', !!name);
      label.classList.toggle('tutorial-below', below);
      if (name) {
        label.style.setProperty('--plate-center', `${centerX - left}px`);
        label.style.setProperty('--plate-rule', `${Math.min(47, name.width - 4)}px`);
      }
    } else {
      const offset = isBoardCue(cue) ? target.height / 2 + gap : dragContactRadius + 2;
      top = point.y - offset - height;
      if (isBoardCue(cue) && top < yMin && point.y + offset + height <= yMax) top = point.y + offset;
    }
    label.style.visibility = cue.kind === 'drag' && top < yMin ? 'hidden' : '';
    label.style.transform = `translate(${left}px, ${Math.max(yMin, Math.min(yMax - height, top))}px)`;
  }

  private positionOutline(outline: SVGRectElement, target: DOMRect, host: DOMRect) {
    for (const [key, value] of Object.entries({x: target.x-host.x-4, y: target.y-host.y-4, width: target.width+8, height: target.height+8})) outline.setAttribute(key, String(value));
  }

  private drawBoardCue(cue: BoardCue, host: DOMRect, scene: DOMRect) {
    if (!cue.partners) {
      const bounds = this.rect(cue.target);
      this.positionOutline(this.outline, bounds, host);
      this.positionLabel(cue, host, scene, {x:bounds.x + bounds.width / 2 - host.x, y:bounds.y + bounds.height / 2 - host.y}, bounds);
      return;
    }
    const targets = cue.partners.length ? cue.partners : [cue.target];
    const ordered = targets.map(element => {
      const name = element.querySelector('.icon-name');
      return {bounds:this.rect(element), badge:name && this.rect(name)};
    }).sort((a,b) => a.bounds.top - b.bounds.top || a.bounds.left - b.bounds.left);
    // Compare the whole first row to its highest item so a staircase cannot extend the row.
    const rowBottom = ordered[0].bounds.top + (ordered[0].badge?.height || 22) / 2;
    let first = 0;
    for (let i = 1; i < ordered.length && ordered[i].bounds.top <= rowBottom; i++) {
      if (ordered[i].bounds.left < ordered[first].bounds.left) first = i;
    }
    ordered.unshift(...ordered.splice(first, 1));

    const left = Math.max(host.left, scene.left) + 8, right = Math.min(host.right, scene.right) - 8;
    const top = Math.max(host.top, scene.top) + 8, bottom = Math.min(host.bottom, scene.bottom) - 8;
    const labels = [this.label, ...this.extraPartners.map(partner => partner.label)];
    const choices = ordered.map(({bounds, badge}, i) => {
      const outline = i ? this.extraPartners[i-1].outline : this.outline;
      this.positionOutline(outline, bounds, host);
      const {width, height} = this.fitLabel(labels[i], Math.max(0, Math.floor(right - left)));
      const x = Math.max(left, Math.min(right - width, bounds.x + (bounds.width - width) / 2));
      const above = (badge?.height ? badge.top : bounds.top) - height;
      const below = bounds.bottom + 4; // Match the inset used in positionOutline.
      const sides = [above, below].filter(y => y >= top && y + height <= bottom);
      if (!sides.length) {
        // Neither side fits completely: use the nearer edge of the visible scene.
        sides.push(top - above <= below + height - bottom ? top : bottom - height);
      }
      return sides.map(y => new DOMRect(x - host.x, y - host.y, width, height));
    });
    // Animation frames track moving targets. Solve again only when their choices change.
    const geometry = choices.map(pair => pair.map(r => [r.x,r.y,r.width,r.height].join(',')).join('/')).join('|');
    if (this.partnerLayout?.geometry !== geometry) {
      this.partnerLayout = {geometry, positions:placePartnerTooltips(choices)};
    }
    this.partnerLayout.positions.forEach(({x,y}, i) => {
      labels[i].style.visibility = '';
      labels[i].style.transform = `translate(${x}px, ${y}px)`;
    });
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
    const visibleKind = destination && (!this.interacting || isBoardCue(cue)) ? cue.kind : undefined;
    if (visibleKind !== this.visibleKind) {
      this.visibleKind = visibleKind;
      const first = visibleKind && this.onShown(visibleKind);
      this.root.classList.toggle('tutorial-new-reminder', visibleKind === 'remaining-goals' && !!first);
    }
    if (destination && isBoardCue(cue)) {
      this.drawBoardCue(cue, host, scene);
    } else if (destination) {
      const target = this.rect(cue.target);
      const end = {x: destination.x - host.x, y: destination.y - host.y};
      this.positionOutline(this.outline, target, host);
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
        const arrow = `M${end.x-wing*Math.cos(angle-.55)} ${end.y-wing*Math.sin(angle-.55)} L${end.x} ${end.y} L${end.x-wing*Math.cos(angle+.55)} ${end.y-wing*Math.sin(angle+.55)}`;
        track.arrowEdge.setAttribute('d', arrow); track.arrow.setAttribute('d', arrow);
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
      const tapping = cue.kind !== 'drag' && cue.kind !== 'hotspot';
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
