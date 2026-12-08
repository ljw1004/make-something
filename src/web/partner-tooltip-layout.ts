type Edges = Pick<DOMRect, 'left' | 'right' | 'top' | 'bottom'>;

function overlap(a: Edges, b: Edges) {
  return Math.max(0, Math.min(a.right, b.right) - Math.max(a.left, b.left)) *
    Math.max(0, Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top));
}

/** Each item offers its on-screen positions, top first. The main banner stays fixed. */
export function placePartnerTooltips<T extends Edges>([mainChoices, ...others]: T[][]): T[] {
  const main = mainChoices[0];
  const options = others.map(positions => {
    const areas = positions.map(position => overlap(position, main));
    const least = Math.min(...areas);
    return positions.filter((_, index) => areas[index] === least);
  });

  // Search the remaining top/bottom choices together. Overlap can only increase
  // as we add banners. Bound the work for unusually crowded authored boards.
  let best: T[] = [], bestArea = Infinity, bestBottoms = Infinity;
  let budget = Math.max(4096, options.length + 1);
  const placed: T[] = [];
  function search(index: number, area: number, bottoms: number) {
    if (budget-- <= 0 || area > bestArea || (area === bestArea && bottoms >= bestBottoms)) return;
    if (index === options.length) {
      best = [...placed]; bestArea = area; bestBottoms = bottoms;
      return;
    }
    for (const [side, position] of options[index].entries()) {
      const added = placed.reduce((sum, previous) => sum + overlap(previous, position), 0);
      placed.push(position);
      search(index + 1, area + added, bottoms + side);
      placed.pop();
    }
  }
  search(0, 0, 0);
  return [main, ...best];
}
