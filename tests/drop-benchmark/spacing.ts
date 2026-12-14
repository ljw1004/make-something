import type {BoardRect} from '../../src/web/board-geometry.ts';

/** Use the player's composite alpha samples. Measure distances between occupied
 * samples independently of the slip rule being benchmarked. */
export function artwork(rect: BoardRect, mask: BoardRect[]) {
  const {width,height} = rect;
  const parts = mask.map(p=>({
    left:(p.x-.5)*width, right:(p.x+p.width-.5)*width,
    top:(p.y-.5)*height, bottom:(p.y+p.height-.5)*height,
  }));
  const area = parts.reduce((sum,p)=>sum+(p.right-p.left)*(p.bottom-p.top),0);
  return {parts,area,width,height};
}
type Art = ReturnType<typeof artwork>;

/** Signed spacing with A centred at (dx,dy) relative to B.
 * Positive values are clear distance in CSS pixels. Negative values are
 * overlap as a fraction of the smaller painted area. */
export function spacing(a: Art, b: Art, dx: number, dy: number) {
  let nearestSquared = Infinity, overlap = 0;
  for (const u of a.parts) for (const v of b.parts) {
    const w = Math.min(u.right+dx,v.right)-Math.max(u.left+dx,v.left);
    const h = Math.min(u.bottom+dy,v.bottom)-Math.max(u.top+dy,v.top);
    if (w>0 && h>0) overlap += w*h;
    else if (!overlap) nearestSquared = Math.min(nearestSquared,Math.min(w,0)**2+Math.min(h,0)**2);
  }
  return overlap ? -overlap/Math.min(a.area,b.area) : Math.sqrt(nearestSquared);
}

/** Approach from outside along a cardinal axis. Bracket each crossing
 * separately because a cutout can make the overlap non-monotonic. */
export function* placements(a: Art, b: Art, x: number, y: number) {
  if (!a.area || !b.area) return;
  const measure = (d: number) => spacing(a,b,x*d,y*d);
  const limit = (x ? a.width+b.width : a.height+b.height)/2+5;
  const goals = [4,-.1,-.25,-.4];
  let next = 0;
  for (let d=limit; d>0 && next<goals.length; d-=2) {
    const inner = Math.max(0,d-2), value = measure(inner);
    while (next<goals.length && value<=goals[next]) {
      const goal = goals[next++];
      let lo = inner, hi = d;
      for (let i=0;i<16;i++) {
        const mid = (lo+hi)/2;
        if (measure(mid)>goal) hi=mid;
        else lo=mid;
      }
      yield {offset:(lo+hi)/2, label:goal>0 ? '4px gap' : `${-100*goal}% overlap`};
    }
  }
}

/** Offsets from tile centre. Sample near each end of the long axis and at
 * midspan. On a bent or hollow drawing use the nearest painted mask cell. */
export function paintedGrips(rect: BoardRect, mask: BoardRect[]) {
  const {width,height} = rect;
  const horizontal = width >= height;
  const points = [-.35,0,.35].map(offset=>{
    let best = Infinity, point = {x:0,y:0};
    // The 32×32 mask stores runs. Clamp the requested cell to each run
    // instead of expanding every painted sample.
    for (const part of mask) {
      const clamp = (v: number, start: number, length: number) =>
        Math.max(start+1/64,Math.min(start+length-1/64,(Math.floor((v+.5)*32)+.5)/32))-.5;
      const x = clamp(horizontal ? offset : 0,part.x,part.width);
      const y = clamp(horizontal ? 0 : offset,part.y,part.height);
      const cost = horizontal ? ((x-offset)*width)**2+(y*height)**2 : (x*width)**2+((y-offset)*height)**2;
      if (cost < best) { best = cost; point = {x:x*width,y:y*height}; }
    }
    return point;
  });
  return {middle:points[1], ends:[points[0],points[2]]};
}
