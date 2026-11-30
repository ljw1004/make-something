import type {Diagnostic, Story} from '../story/types.ts';
import {containsPoint, hotspotRect, type HotspotMeasurement} from '../web/hotspot-view.ts';
import {activeHotspots, hotspotDefinition} from '../engine/fixed-items.ts';
import {hotspotIconVariants} from '../engine/presentation.ts';
import {scenePoint} from '../web/board-geometry.ts';
import {validCentre} from '../story/coordinates.ts';

/** Geometry is supplied by the renderer, never inferred from text length or image filenames. */
export function lintPlacementGeometry(story: Story, measurements: HotspotMeasurement[]): Diagnostic[] {
  const diagnostics: Diagnostic[] = [];
  for (const size of measurements) {
    const hotspot = {...hotspotDefinition(story,size.chapter,size.id), icon: hotspotIconVariants(story,size.chapter,size.id)[size.variant ?? 0]}, chapter = story.chapters[size.chapter];
    const scene = size.scene ?? {width:390,height:844};
    const rect = hotspotRect(hotspot, activeHotspots(story,size.chapter).indexOf(hotspot.id), size, {x:0,y:0,...scene}, scene);
    for (const [directive, destinations] of [['place', hotspot.placements ?? []], ['create', hotspot.creations ?? []]] as const) {
      for (const point of destinations) {
        if (!validCentre(point, scene.image) || containsPoint(rect, scenePoint(point,scene))) continue;
        const area = `${hotspot.name}'s hit ${rect.circular ? 'circle' : 'rectangle'} in ${chapter.name}${size.variant ? ` with icon ${hotspot.icon?.url ?? '(text)'}` : ''}`;
        const message = directive === 'place'
          ? `The prescribed centre is outside ${area}. Manual drops use ordinary placement with this hit area.`
          : `The creation centre is outside ${area}. The result can appear there when the destination is clear and on the visible board.`;
        diagnostics.push({severity: 'warning', code: `${directive}-outside-hotspot`, message, source: point.source, span: point.source.span!, stage: 'fast'});
      }
    }
  }
  return diagnostics;
}
