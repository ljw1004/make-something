// Use the game's own identities and recipe order, including fitted instruments.
import { readFileSync } from "node:fs";
import { parseStory } from "../../../../src/story/parser.ts";

const manuscript = readFileSync(new URL("../../../../contrib/mechanic-mgb/mgb.md", import.meta.url), "utf8");
const story = parseStory(manuscript, { id: "car" });
const entries = Object.entries(story.items);
// The default icon is a stable link to the model, independent of editorial names.
const labels = Object.fromEntries(entries.map(([id, item]) => [id, item.name]));
const icons = Object.fromEntries(entries.map(([id, item]) => [id, item.icon.url]));
const slots = Object.fromEntries(
  entries.filter(([, item]) => item.slots.length)
    .map(([id, item]) => [id, item.slots.map(slot => slot.accepts)]),
);
const declared = {};
const chapters = story.chapters.map((chapter, index) => {
  const items = [...new Set(chapter.items.map(item => item.id))];
  for (const id of items) declared[id] ??= index + 1;
  const recipes = story.recipes
    .filter(recipe => items.includes(recipe.result.id) && !recipe.installation)
    .map(recipe => [recipe.a.ref.id, recipe.b.ref.id, recipe.result.id]);
  const inputs = new Set([
    ...recipes.flatMap(([a, b]) => [a, b]),
    ...items.flatMap(id => slots[id] ?? []),
  ]);
  const returns = [...inputs].filter(id => declared[id] < index + 1);
  return { title: chapter.name, items, returns, recipes };
});
console.log(JSON.stringify({ icons, labels, declared, chapters, slots }));
