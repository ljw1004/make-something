// Offline projections of the bench artwork. Run with node layout.mjs [bench ...].
import { execFileSync } from 'node:child_process'
import { readFileSync } from 'node:fs'
import { arrivalLayout, coveredFraction } from '../../../src/web/arrival-layout.ts'
import { viewportBoard, placeCreation } from '../../../src/web/board-geometry.ts'
import { iconDimensions } from '../../../src/web/hotspot-view.ts'

const catalogue = JSON.parse(execFileSync(process.execPath, [import.meta.dirname + '/catalog.mjs']))
const selection = process.argv.slice(2).map(Number)
const screens = [[390,844], [768,1024], [820,1180], [1032,1376]]

function dimensions(file) {
  const data = readFileSync(new URL('../../../stories/2cv/' + file, import.meta.url))
  if (file.endsWith('.png')) return iconDimensions(data.readUInt32BE(16), data.readUInt32BE(20))
  if (data.toString('ascii', 12, 16) === 'VP8X')
    return iconDimensions(1 + data.readUIntLE(24, 3), 1 + data.readUIntLE(27, 3))
  throw Error('Unknown image header ' + file)
}

// Estimate .icon-name wrapping at half an em per character inside the 132px badge.
function badge(label, scale) {
  let lines = 1, count = 0
  for (const word of label.split(' ')) {
    if ((count + word.length) * 6 * scale > 118) { lines++; count = 0 }
    count += word.length + 1
  }
  return 8 + lines * 14.4 * scale
}

// A free square can slide up and left until it meets a board item or the tile edge.
// Only later items in the projected stack can intercept the pickup.
function pickup(t, neighbours, side) {
  const xs = [t.x, ...neighbours.map(r => r.x + r.width)]
  const ys = [t.y, ...neighbours.map(r => r.y + r.height)]
  return xs.some(x => x >= t.x && x + side <= t.x + t.width + 1e-6 &&
    ys.some(y => y >= t.y && y + side <= t.y + t.height + 1e-6 &&
      !coveredFraction({x, y, width: side, height: side}, neighbours)))
}

console.log('bench viewport crowded | opening and post-fit: max cover (item@recipe) / no 44px square / below goals line | longest centre drag (px)')
for (const [index, row] of catalogue.entries()) {
  const bench = index + 1
  if (selection.length && !selection.includes(bench)) continue
  const sizes = {}
  const source = id => parseInt(row.returns[id]?.split('/').at(-1)) || bench
  const ids = Object.keys(row.files).filter(id => /^[a-i]$/.test(id)).sort((a,b) => source(a)-source(b) || a.localeCompare(b))
  for (const [width, height] of screens) {
    const {bounds, scene, scale, itemScale, labelScale} = viewportBoard(width, height)
    // The yard is 780 x 1688. Assume no safe insets, 20px bottom gap and
    // one line per goal chain (20, 35 and 37 have one, the other benches two).
    const font = width === 390 ? 16 : 18
    const goalsTop = bounds.height - (20 + ([20,35,37].includes(bench) ? 44 : 25 + 2.6 * font)) / scale
    function tile(id) {
      const size = sizes[id] ??= dimensions(row.files[id])
      const position = row.starts[id]
      const start = position && {x: position.x / 780, y: position.y / 1688}
      const fit = Math.min(itemScale, bounds.width / size.width, bounds.height / size.height)
      return {id, start, width: size.width * fit, height: size.height * fit, headroom: badge(row.labels[id], labelScale),
        x: 0, y: 0, fresh: source(id) === bench, fromChapter: source(id)}
    }
    const tiles = ids.map(tile)
    const {positions, crowded} = arrivalLayout(tiles, {bounds, scene, goalsTop, previousChapter: index, hotspots: [], checkpoint: true})
    const opening = tiles.map(t => ({...t, ...positions.get(t.id)}))
    // Project checkpoint stacking by source chapter and supply order.
    // A new result comes to the front. Player moves can change this order.
    function stats() {
      let cover = 0, target = '-'
      const small = new Set(), low = new Set()
      return {
        inspect(board, join = '') {
          board.forEach((t,i) => {
            const above = board.slice(i + 1)
            const covered = coveredFraction(t, above)
            if (covered > cover) { cover = covered; target = t.id + join }
            if (!pickup(t, above, 44 / scale)) small.add(t.id)
            if (t.y + t.height > goalsTop) low.add(t.id)
          })
        },
        report: () => [Math.round(cover * 100) + '%' + (cover ? target : ''), [...small].join('') || '-', [...low].join('') || '-'].join(' ')
      }
    }
    let reach = 0, longest = '-'
    const initial = stats(), created = stats()
    initial.inspect(opening)
    // Sample first joins with the second input as receiver. Follow every order
    // on the final bench, where each component is fitted once to the same car.
    function joins(board) {
      for (const [a,b,c] of row.recipes) {
        const part = board.find(t => t.id === a), receiver = board.find(t => t.id === b)
        if (!part || !receiver) continue
        const delta = (axis, size) => part[axis] - receiver[axis] + (part[size] - receiver[size]) / 2
        const distance = scale * Math.hypot(delta('x','width'), delta('y','height'))
        if (distance > reach) { reach = distance; longest = a + b }
        const result = tile(c)
        const area = {...bounds, y: bounds.y + result.headroom, height: bounds.height - result.headroom}
        const position = placeCreation(receiver, result, true, area)
        const next = [...board.filter(t => t !== part && t !== receiver), {...result, ...position}]
        created.inspect(next, '@' + a + b + c)
        if (bench === 37) joins(next)
      }
    }
    joins(opening)
    console.log(bench, width + 'x' + height, crowded, '|', initial.report(), '|', created.report(), '|', longest, Math.round(reach))
  }
}
