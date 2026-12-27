import titleImage from './collection-title.png?inline';
import {layoutRect, previewScale} from './device-preview.ts';

const controlsFade = 250;

export async function openCollection(frame: HTMLElement, slides: HTMLElement[], current: number,
  deviceTiming: boolean, reduced: MediaQueryList, refreshContrast: (preview?: HTMLImageElement) => void) {
  const carousel = frame.parentElement!;
  const heading = carousel.querySelector('h1')!;
  const art = slides[current].querySelector<HTMLImageElement>('.carousel-art');
  if (!art || !heading.dataset.icon) return;

  if (art.dataset.thumbnail) {
    // Keep the same crop visible if the network outlasts the opening.
    art.style.backgroundImage = `url("${art.dataset.thumbnail}")`;
  }
  const collection = document.createElement('div');
  collection.className = 'collection-opening';
  collection.setAttribute('aria-hidden', 'true');
  const backdrop = document.createElement('div');
  backdrop.className = 'collection-backdrop';
  const icon = new Image();
  icon.src = heading.dataset.icon;
  const title = new Image();
  title.className = 'collection-title';
  title.alt = ''; // The catalogue h1 supplies the accessible name.
  title.src = titleImage;
  const row = document.createElement('div');
  row.className = 'collection-covers';
  const tiles = slides.map(slide => {
    const tile = new Image();
    tile.src = slide.querySelector<HTMLImageElement>('.carousel-art')?.dataset.thumbnail ?? heading.dataset.icon!;
    row.append(tile);
    return tile;
  });
  collection.append(backdrop, icon, title, row);
  frame.before(collection);
  const animations: Animation[] = [];
  const controller = new AbortController();
  const finish = () => {
    controller.abort();
    for (const animation of animations) animation.cancel();
    collection.remove();
  };
  // Swipes can interrupt the opening. Never let a tap hit a hidden control.
  const options = {capture:true, signal:controller.signal};
  for (const event of ['pointerdown', 'focusin', 'click']) carousel.addEventListener(event, finish, options);
  window.addEventListener('pagehide', finish, options);
  window.addEventListener('resize', finish, options);
  reduced.addEventListener('change', finish, options);

  try {
    // WebKit can report load before the cover is ready to draw.
    let decoded = false;
    void art.decode().then(() => {
      decoded = true;
      art.style.removeProperty('background-image');
    }).catch(() => {});
    const scale = previewScale(carousel);
    const destination = layoutRect(frame, scale);
    if (!destination.width || !destination.height) return;
    // Fit one strip in carousel order while preserving the final cover crop.
    const ratio = destination.width / destination.height;
    const {width, height} = layoutRect(row, scale);
    const tileWidth = Math.min(width / (tiles.length + .1 * (tiles.length - 1)), height * ratio);
    row.style.flex = 'none';
    row.style.setProperty('--tile', tileWidth + 'px');
    row.style.setProperty('--ratio', String(ratio));
    await Promise.all([icon, title, ...tiles].map(image => image.decode()));
    if (!collection.isConnected) return;
    // Choose the panel colours at full size before the zoom freezes its geometry.
    refreshContrast(!decoded && art.dataset.thumbnail ? tiles[current] : undefined);
    collection.classList.add('ready');
    if (reduced.matches) {
      await new Promise(resolve => setTimeout(resolve, 250));
      return;
    }

    // Both layers describe one camera move. The real, full-size frame starts
    // over its thumbnail and the surrounding artwork takes the inverse trip.
    const tile = layoutRect(tiles[current], scale);
    const s = tile.width / destination.width;
    if (!s) return;
    const dx = tile.x + tile.width / 2 - destination.x - destination.width / 2;
    const dy = tile.y + tile.height / 2 - destination.y - destination.height / 2;
    tiles[current].style.visibility = 'hidden';
    collection.classList.add('zooming');
    const total = deviceTiming ? 1000 : 500;
    const motion = {duration:total, fill:'both'} as const;
    // Keep the first 350 ms gentle, then build speed gradually. The cubic
    // segments match velocity and acceleration at each join, and both
    // fall to zero at the end. Use the same curve for the row and frame.
    const camera = (transform: (progress: number) => string) => deviceTiming ? [
      {transform:transform(0), easing:'cubic-bezier(.374734,.168543,.705359,.472717)'},
      {transform:transform(.021789), offset:.35, easing:'cubic-bezier(.333333,.037143,.666667,.097197)'},
      {transform:transform(.371730), offset:.70, easing:'cubic-bezier(.333333,.332238,.666667,.859418)'},
      {transform:transform(.969445), offset:.92, easing:'cubic-bezier(.333333,1,.666667,1)'},
      {transform:transform(1)},
    ] : [
      {transform:transform(0), easing:'cubic-bezier(.9,0,.28,1)'},
      {transform:transform(1)},
    ];
    const zoom = frame.animate(camera(t =>
      `translate(${dx*(1-t)}px, ${dy*(1-t)}px) scale(${s + (1-s)*t})`), motion);
    animations.push(zoom,
      collection.animate(camera(t =>
        `translate(${-dx*t/s}px, ${-dy*t/s}px) scale(${1 + (1/s-1)*t})`), motion));
    // Keep the title at full strength while it travels out of view.
    const fadeDelay = deviceTiming ? 500 : 0;
    for (const layer of deviceTiming ? [backdrop, row] : [collection]) {
      animations.push(layer.animate({opacity:[1, 0]}, {delay:fadeDelay, duration:total - fadeDelay, easing:'ease-in', fill:'both'}));
    }
    if (deviceTiming) {
      animations.push(icon.animate({opacity:[1, 0]}, {delay:300, duration:500, easing:'ease-in-out', fill:'both'}));
    }
    for (const control of frame.querySelectorAll('.is-settled > :not(.carousel-art), .catalogue-debug')) {
      animations.push(control.animate({opacity:[0, 1]}, {delay:total - controlsFade, duration:controlsFade, fill:'both'}));
    }
    await zoom.finished;
  } catch {
    // A cancelled animation or unavailable preview must never block browsing.
  } finally {
    finish();
  }
}
