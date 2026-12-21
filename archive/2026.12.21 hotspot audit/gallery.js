import {sceneSize, scenePoint} from '../../src/web/board-geometry.ts';
import {hotspotRect, iconDimensions} from '../../src/web/hotspot-view.ts';

const $ = selector => document.querySelector(selector);
const main = $('main'), viewer = $('dialog'), scope = $('#scope'), story = $('#story');
const exportButton = $('#export'), entries = [], storage = 'hotspot-gallery-v1';
const choices = JSON.parse(localStorage.getItem(storage) || '{}');
const images = new Map();
let done = false;

function size(url) {
  if (!images.has(url)) {
    const img = new Image();
    img.src = url;
    images.set(url, img.decode().then(() => ({width:img.naturalWidth,height:img.naturalHeight})));
  }
  return images.get(url);
}

function position(element, rect, panel) {
  const {x,y,width,height} = rect;
  Object.assign(element.style, {left:x / 3.9 + '%', top:100 * (y-panel.top) / panel.height + '%',
    width:width / 3.9 + '%', height:100 * height / panel.height + '%'});
}

async function layout(card) {
  const background = card.folder + card.image;
  const scene = sceneSize(await size(background));
  const layers = await Promise.all(card.layers.map(async ({h,overlays}, index) => {
    const paths = h.icon ? [h.icon.url,...overlays].map(path => card.folder + path) : [];
    const intrinsic = paths.length && await size(paths[0]);
    const artSize = intrinsic ? iconDimensions(intrinsic.width,intrinsic.height,true) : {width:108,height:76};
    const box = h.hitbox ? scenePoint({x:h.hitbox.width,y:h.hitbox.height},scene) : null;
    const bounds = {x:0,y:0,...scene};
    const area = hotspotRect(h,index,box ? {width:box.x,height:box.y} : artSize,bounds,scene);
    const art = hotspotRect({...h,hitbox:undefined},index,artSize,bounds,scene);
    return {paths,art,area,name:h.name};
  }));
  return {background,scene,layers,area:layers[card.index].area};
}

function paint(button, geometry, full = false) {
  const {background,scene,layers,area} = geometry;
  const height = full ? scene.height : Math.min(scene.height,Math.max(300,area.height + 36));
  const top = Math.max(0,Math.min(scene.height-height,area.y+(area.height-height)/2));
  const panel = {height,top};
  button.style.aspectRatio = '390 / ' + height;
  button.replaceChildren();
  const add = (path,rect,name) => {
    const element = document.createElement(path ? 'img' : 'span');
    if (path) { element.src = path; element.alt = ''; }
    else element.textContent = name;
    position(element,rect,panel);
    button.append(element);
  };
  add(background,{x:0,y:0,...scene});
  for (const {paths,art,name} of layers) {
    if (!paths.length) add(null,art,name);
    for (const path of paths) add(path,art);
  }
  const outline = document.createElement('i');
  if (area.circular) outline.style.borderRadius = '50%';
  button.append(outline);
  return percent => {
    const width = area.width*percent/100, height = area.height*percent/100;
    position(outline,{x:area.x+(area.width-width)/2,y:area.y+(area.height-height)/2,width,height},panel);
    return Math.round(width)+' × '+Math.round(height);
  };
}

async function show({node,card}) {
  const scene = node.querySelector('.scene'), slider = node.querySelector('input');
  const geometry = await layout(card);
  const resize = paint(scene,geometry);
  const update = () => {
    node.querySelector('b').textContent = resize(slider.value);
    node.querySelector('.dim').textContent = slider.value === '100' ? 'Original area' : slider.value+'% per side';
  };
  update();
  slider.oninput = update;
  scene.onclick = () => {
    viewer.style.setProperty('--ratio',390/geometry.scene.height);
    const dimensions = paint(viewer.querySelector('button'),geometry,true)(slider.value);
    viewer.querySelector('p').textContent = card.name+' · '+dimensions;
    viewer.showModal();
  };
}

const observer = new IntersectionObserver(records => {
  for (const record of records) if (record.isIntersecting) {
    observer.unobserve(record.target);
    const entry = entries.find(e => e.node === record.target);
    show(entry).catch(error => { entry.node.querySelector('.scene').textContent = error.message; });
  }
},{rootMargin:'500px'});

function summary() {
  exportButton.disabled = !done;
  exportButton.textContent = done ? 'Export decisions ('+entries.length+')' : 'Export decisions';
  $('#count').textContent = main.childElementCount + ' views' + (done ? '' : ' · loading…');
}

function addCard(card) {
  const node = $('template').content.firstElementChild.cloneNode(true);
  node.querySelector('small').textContent = card.title+' · '+card.number+' · '+card.chapter;
  node.querySelector('h2').textContent = card.name;
  node.querySelector('.scene').setAttribute('aria-label','Full scene for '+card.name);
  const slider = node.querySelector('input'), select = node.querySelector('select');
  slider.setAttribute('aria-label','Adjust receiving area for '+card.name);
  select.setAttribute('aria-label','Drop decision for '+card.name);
  const preset = choices[card.key];
  slider.value = preset?.scale ?? 100;
  const setting = card.setting;
  select.value = preset?.choice === 'Undecided' ? '' : preset?.choice || setting;
  select.title = 'Manuscript · '+setting;
  select.classList.toggle('chosen',!!select.value);
  function save() {
    const scale = Number(slider.value);
    const choice = select.value || 'Undecided';
    if (choice === setting && scale === 100) delete choices[card.key];
    else choices[card.key] = {scale,choice};
    select.classList.toggle('chosen',!!select.value);
    localStorage.setItem(storage,JSON.stringify(choices));
    summary();
  }
  select.onchange = slider.onchange = save;
  node.querySelector('.controls button').onclick = () => {
    slider.value = 100;
    slider.dispatchEvent(new Event('input'));
    save();
  };
  entries.push({card,node});
  observer.observe(node);
}

function filter() {
  const matches = entries.filter(({card}) => (!story.value || card.slug === story.value) &&
    (scope.value === 'all' || (scope.value === 'edited' ? choices[card.key] : card[scope.value])));
  main.replaceChildren(...matches.map(e => e.node));
  summary();
}

scope.onchange = story.onchange = () => {
  if (scope.value === 'variation') story.value = '';
  story.disabled = scope.value === 'variation';
  filter();
  window.scrollTo(0,0);
};
$('#lines').onchange = e => document.body.classList.toggle('hide',!e.target.checked);
viewer.onclick = () => viewer.close();
exportButton.onclick = () => {
  const rows = entries.map(({card,node}) => {
    const choice = node.querySelector('select').value, scale = node.querySelector('input').value;
    return '- '+card.title+' '+card.number+' · '+card.name+' — '+(choice || 'Undecided')+', '+scale+'% per side';
  });
  const link = document.createElement('a');
  link.href = URL.createObjectURL(new Blob(['# Hotspot review\n\n'+rows.join('\n')+'\n'],{type:'text/markdown'}));
  link.download = 'hotspot-review.md';
  link.click();
  setTimeout(() => URL.revokeObjectURL(link.href),1000);
};

const worker = new Worker(new URL('./scenes.js',import.meta.url),{type:'module'});
worker.onmessage = ({data}) => {
  if (data.error) { $('#count').textContent = data.error; return; }
  if (data.done) { done = true; worker.terminate(); summary(); return; }
  const {cards} = data;
  story.add(new Option(cards[0].title,cards[0].slug));
  cards.forEach(addCard);
  filter();
};
