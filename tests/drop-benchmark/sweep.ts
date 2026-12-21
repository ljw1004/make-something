import {hotspotDefinition} from '../../src/engine/fixed-items.ts';
import {placementHints} from '../../src/engine/placement-hints.ts';
import {legalActions, type State} from '../../src/engine/game.ts';
import type {Story} from '../../src/story/types.ts';
import type {Point} from '../../src/story/coordinates.ts';
import {fitOnBoard, type BoardRect} from '../../src/web/board-geometry.ts';
import {containsPoint, overlapsHotspot} from '../../src/web/hotspot-view.ts';
import {createDropResolver} from '../../src/web/drop-target.ts';
import {rejectHotspot, slipDrop} from '../../src/web/drop-slip.ts';
import type {Board} from './boards.ts';
import {artwork, paintedGrips, placements, spacing} from './spacing.ts';

export const centre = (r: BoardRect) => ({x:r.x+r.width/2, y:r.y+r.height/2});
export const distance = (a: Point,b: Point) => Math.hypot(a.x-b.x,a.y-b.y);
const directions = [[1,0],[0,1],[-1,0],[0,-1]];

export class Results {
  private attempts = {total:0, upTo30:0, above30To50:0};

  attemptedOverlap(fraction: number) {
    this.attempts.total++;
    if (fraction<=.3) this.attempts.upTo30++;
    else if (fraction<=.5) this.attempts.above30To50++;
  }

  private rows = new Map<string, {trials:number; errors:number[]; diverted:number; blocked:number; onStation:number}>();

  add(group: string, outcome: number | 'diverted' | 'blocked', station = false) {
    const row = this.rows.get(group) ?? {trials:0,errors:[],diverted:0,blocked:0,onStation:0};
    this.rows.set(group,row);
    row.trials++;
    if (station && typeof outcome==='number' && outcome>=5) row.onStation++;
    if (typeof outcome === 'number') row.errors.push(outcome);
    else row[outcome]++;
  }

  print() {
    const table = [...this.rows].map(([group,{trials,errors,diverted,blocked,onStation}]) => {
      errors.sort((a,b)=>a-b);
      const moved = errors.filter(d=>d>=5).length;
      return {group,trials,blocked,diverted,ordinary:errors.length, '≥5px':moved, 'of which on hotspot':onStation,
        '≥5px %':errors.length ? (100*moved/errors.length).toFixed(1) : '–',
        'p95 px':errors[Math.ceil(errors.length*.95)-1]?.toFixed(1) ?? '–'};
    });
    const {total,upTo30,above30To50} = this.attempts;
    console.log(`Of ${total} attempted item drops, ${upTo30} overlapped at most 30% of the smaller drawing and ${above30To50} more overlapped up to 50%.`);
    console.table(table);
  }
}

/** Each release starts on the same board. Intent is specified before resolution.
 * Distances are from the fitted release, so edge fitting never earns a slip. */
export function sweep(results: Results, story: Story, state: State, board: Board, {stress,shapes}: {stress?:string; shapes?:boolean} = {}) {
  const {tiles,bounds,scale} = board;
  const items = tiles.filter(t=>t.item).map(t=>({...t,art:artwork(t.rect,t.parts),grips:shapes ? paintedGrips(t.rect,t.parts) : undefined}));
  const legal = legalActions(story,state);
  const preparations = placementHints(story,state);
  for (const a of items) {
    const resolve = createDropResolver(story,state,a.item!);
    const others = items.filter(t=>t!==a);
    const start = centre(a.rect);
    const {width,height} = a.rect;
    function trial(group: string, end: Point, grip = {x:0,y:0}, aimedAt?: string) {
      const pick = {x:start.x+grip.x, y:start.y+grip.y};
      if (distance(pick,end) <= 5*scale) return;
      if (others.some(t=>t.zIndex>a.zIndex && containsPoint(t.rect,pick))) return results.add(group,'blocked');
      const held = {x:end.x-grip.x-width/2,y:end.y-grip.y-height/2,width,height};
      const drop = resolve(end,held,tiles);
      if (drop.action || drop.usefulPlacement || drop.ambiguous.length) return results.add(group,'diverted');
      if (drop.retainsPlacement) return results.add(group,0);
      const rect = {...held,...fitOnBoard(held.x,held.y,width,height,bounds)};
      const intended = aimedAt && others.find(t=>t.item===aimedAt);
      if (intended) {
        const p = centre(rect), q = centre(intended.rect);
        results.attemptedOverlap(Math.max(0,-spacing(a.art,intended.art,p.x-q.x,p.y-q.y)));
      }
      const back = {x:pick.x-end.x,y:pick.y-end.y};
      const slip = drop.target?.hotspot && hotspotDefinition(story, drop.target.chapter, drop.target.hotspot).rebuffBadDrops
        ? rejectHotspot(held,drop.target.region,bounds,back,others.map(t=>t.rect))
        : slipDrop({rect,mask:a.mask},others,bounds,back,end);
      results.add(group, slip ? distance(rect,slip) : 0, !!drop.target);
    }
    if (!stress) {
      for (const b of tiles) {
        if (b.hotspot && preparations.some(p=>p.item===a.item && p.hotspot===b.hotspot)) continue;
        if (a.item===b.item || legal.some(action=>action.a===a.item &&
            (b.item ? action.b===b.item : action.hotspot===b.hotspot || action.b===b.hotspot))) continue;
        const target = centre(b.rect);
        const group = b.hotspot ? 'Attempt / fixed' : 'Attempt / item';
        trial(group+' / centre',target,undefined,b.item);
        for (const [x,y] of directions) {
          // Aim with the finger, compensate for the grip, or touch just inside the rim.
          trial(group+' / finger',{x:target.x-y*.1*b.rect.width,y:target.y+x*.1*b.rect.height},
            {x:x*.25*width,y:y*.25*height},b.item);
          trial(group+' / drawing',{x:target.x+(x*.12-y*.08)*b.rect.width,y:target.y+(y*.12+x*.08)*b.rect.height},
            {x:x*.22*width,y:y*.22*height},b.item);
          trial(group+' / rim',{x:target.x+x*.38*b.rect.width,y:target.y+y*.38*b.rect.height},
            {x:-y*.12*width,y:x*.12*height},b.item);
        }
      }
    }
    if (a.grips) {
      for (const b of others) {
        if (!b.grips || legal.some(action=>action.a===a.item && action.b===b.item)) continue;
        const target = centre(b.rect);
        const aim = {x:target.x+b.grips.middle.x,y:target.y+b.grips.middle.y};
        trial('Paint / middle onto middle',aim,a.grips.middle);
        // The exact samples guarantee contact before fitting. Also try an
        // imprecise approach, including releases in nearby transparent gaps.
        for (const [x,y] of directions) {
          const offset = {x:aim.x+8*x,y:aim.y+8*y};
          trial('Offset 8px / middle grip',offset,a.grips.middle);
          for (const grip of a.grips.ends) trial('Offset 8px / end grip',offset,grip);
        }
        for (const grip of a.grips.ends) {
          trial('Paint / end onto middle',aim,grip);
          for (const tip of b.grips.ends) {
            trial('Paint / end onto end',{x:target.x+tip.x,y:target.y+tip.y},grip);
          }
        }
      }
    }
    // In a crowded scene another piece can trigger a slide even when the
    // intended neighbour is clear. Count those releases separately.
    function touches(p: Point, except?: string) {
      const rect = {x:p.x-width/2,y:p.y-height/2,width,height};
      return others.some(t=>{
        if (t.item===except || !overlapsHotspot(rect,t.rect)) return false;
        const q = centre(t.rect);
        return spacing(a.art,t.art,p.x-q.x,p.y-q.y)<0;
      });
    }
    const move = stress ?? 'Rearrange';
    for (const [x,y] of directions) {
      trial(move+' / edge',{x:x ? bounds.x+(x>0 ? bounds.width : 0) : start.x,
        y:y ? bounds.y+(y>0 ? bounds.height : 0) : start.y});
    }
    // Try clear gaps, close neighbours and deliberate partial overlaps separately.
    for (const fx of [.1,.3,.5,.7,.9]) for (const fy of [.15,.32,.49,.66,.83]) {
      const x = bounds.x+fx*(bounds.width-width), y = bounds.y+fy*(bounds.height-height);
      const rect = {x,y,width,height};
      const near = touches(centre(rect));
      trial(move+(near ? ' / occupied' : ' / clear'),centre(rect));
    }
    const nearest = others.sort((b,c)=>distance(start,centre(b.rect))-distance(start,centre(c.rect)))[0];
    if (!nearest) continue;
    for (const [x,y] of directions) {
      const target = centre(nearest.rect);
      for (const {offset,label} of placements(a.art,nearest.art,x,y)) {
        const p = {x:target.x+x*offset,y:target.y+y*offset};
        // A forced edge fit would destroy the intended spacing.
        if (!containsPoint(bounds,{x:p.x-width/2,y:p.y-height/2}) ||
            !containsPoint(bounds,{x:p.x+width/2,y:p.y+height/2})) continue;
        const extra = touches(p,nearest.item);
        trial(move+' / '+label+(extra ? ' + other contact' : ''),p);
        if (a.grips && !extra) {
          // Keep the intended position identical. Only change the grip.
          for (const grip of [a.grips.middle,...a.grips.ends]) {
            trial('Park by artwork / '+label,{x:p.x+grip.x,y:p.y+grip.y},grip);
          }
          if (label==='4px gap' && overlapsHotspot({x:p.x-width/2,y:p.y-height/2,width,height},nearest.rect)) {
            trial('Gap subset / overlapping boxes',p);
          }
        }
      }
    }
  }
}
