// The manuscript owns item identity, route order, labels and artwork filenames.
import { readFileSync } from 'node:fs'
import { parseStory } from '../../../src/story/parser.ts'

const text = readFileSync(new URL('../../../stories/2cv/2cv.md', import.meta.url), 'utf8')
const story = parseStory(text, { id: '2cv' })
// The last turn must change the view of the car already in the player's hand.
const final = story.chapters.at(-1)
const car = story.items[story.chapters.at(-2).goals.at(-1).conditions[0].item.id]
const drive = car.presentations.find(p => 'id:' + p.chapter.value === final.id)
if (story.chapters.length !== 38 || final.goals.length !== 1 || final.goals[0].conditions.length !== 1 ||
    final.goals[0].conditions[0].item.id !== car.id || final.items.length || final.hotspots.length ||
    car.icon.url !== 'assets/items/37-8.webp' || drive?.icon?.url !== 'assets/items/38-road.webp')
  throw Error('The field must carry forward the movable 1952 Citroën 2CV')
const rows = story.chapters.slice(0, -1).map((chapter, index) => {
  const items = new Set(chapter.items.map(item => item.id))
  const rules = story.recipes.filter(rule => items.has(rule.result.id))
  const local = new Map()
  const labels = {}
  const files = {}
  const starts = {}
  const returns = {}
  const discoveries = []
  const recipes = rules.map(rule => {
    const ids = [rule.a.ref.id, rule.b.ref.id, rule.result.id]
    return ids.map(id => {
      if (local.has(id)) return local.get(id)
      const item = story.items[id]
      const changes = item.presentations.filter(p => 'id:' + p.chapter.value === chapter.id)
      const name = changes.find(p => p.name)?.name ?? item.name
      const file = (changes.find(p => p.icon)?.icon ?? item.icon).url
      const match = /^assets\/items\/(\d+)-([a-z0-9])\.(png|webp)$/.exec(file)
      if (!match || Number(match[1]) !== index + 1 || match[2] in labels)
        throw Error(`Unexpected view for ${name} in ${chapter.name}: ${file}`)
      const key = match[2]
      if (file !== item.icon.url) returns[key] = item.icon.url
      else if (item.wonders.some(w => w.popup.trim())) discoveries.push(key)
      local.set(id, key)
      labels[key] = name
      files[key] = file
      if (item.icon.position) starts[key] = item.icon.position
      return key
    }).join('')
  })
  const goals = chapter.goals.map(goal => {
    const key = local.get(goal.conditions[0].item.id)
    if (!key || goal.conditions.length !== 1) throw Error(`Check goal in ${chapter.name}: ${goal.text}`)
    return key
  })
  return {title: chapter.name, labels, recipes, files, starts, goals, returns, discoveries}
})
console.log(JSON.stringify(rows))
