import {browserDebugAvailable} from './debug-control.ts';
import {standaloneDisplay} from './home-screen.ts';

export const previewDevices = [
  {id:'auto', label:'Auto', width:0, height:0},
  {id:'iphone', label:'iPhone 13 Pro', width:390, height:844},
  {id:'iphone-17-pro', label:'iPhone 17 Pro', width:402, height:874},
  {id:'ipad-a16-portrait', label:'iPad (A16) portrait', width:820, height:1180},
  {id:'ipad-a16-landscape', label:'iPad (A16) landscape', width:1180, height:820},
  {id:'ipad-m5-portrait', label:'iPad Pro 13″ (M5) portrait', width:1032, height:1376},
  {id:'ipad-m5-landscape', label:'iPad Pro 13″ (M5) landscape', width:1376, height:1032},
] as const;
const key = 'make-something-device-preview-v1';
const root = document.documentElement;
function deviceFor(id: string | null) {
  if (id === 'ipad-portrait') id = 'ipad-m5-portrait';
  if (id === 'ipad-landscape') id = 'ipad-m5-landscape';
  return previewDevices.find(device => device.id === id) ?? previewDevices[0];
}
export let selectedDevice = deviceFor(null);

function apply() {
  const device = selectedDevice;
  if (!device.width || !browserDebugAvailable()) {
    delete root.dataset.devicePreview;
    for (const name of ['--device-width','--device-height','--device-fit','--device-split-fit']) root.style.removeProperty(name);
    return;
  }
  root.dataset.devicePreview = device.id;
  const heightFit = Math.min(1, root.clientHeight / device.height);
  root.style.setProperty('--device-width', device.width + 'px');
  root.style.setProperty('--device-height', device.height + 'px');
  root.style.setProperty('--device-fit', String(Math.min(heightFit, root.clientWidth / device.width)));
  root.style.setProperty('--device-split-fit', String(Math.min(heightFit, root.clientWidth / 2 / device.width)));
}
export function selectDevice(id: string) {
  selectedDevice = deviceFor(id);
  try { localStorage.setItem(key, selectedDevice.id); } catch { /* Keep the selection for this visit. */ }
  apply();
}
export function initializeDevicePreview() {
  try { selectedDevice = deviceFor(localStorage.getItem(key)); } catch { /* Auto is the default. */ }
  apply();
  window.addEventListener('resize', apply);
  standaloneDisplay.addEventListener('change', apply);
}

/** Client rectangles and pointer events are in displayed pixels. The board lays out in device CSS pixels. */
export function previewScale(element: Element) {
  return root.dataset.devicePreview ? Number(getComputedStyle(element).getPropertyValue('--device-scale')) || 1 : 1;
}
export function layoutRect(element: Element, scale: number) {
  const rect = element.getBoundingClientRect();
  return scale === 1 ? rect : new DOMRect(rect.x / scale, rect.y / scale, rect.width / scale, rect.height / scale);
}
