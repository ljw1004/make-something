# Playtester feedback

## Decisions from the two playtests

We want players to see what they could make, form an idea and enjoy finding out whether it works. The [first player](#first-feedback) enjoyed learning about cooking from scratch. The [second player](#second-feedback) found a way to finish Breakfast without noticing what they were trying to make. Neither discovered the other stories.

These are the changes we agreed to make. The collection opening, alternating arrow cues, partner hints on pickup or press and chapter introduction checklists are implemented. The linked sections of [UX](../../docs/ux.md) own the interaction details.

### Make the result of a drop clear

The first player couldn't tell which ingredients had worked after several drops onto equipment. Even a visible slide can leave a rejected ingredient looking as though it belongs there.

When a fixed hotspot rejects an ingredient, move it clear of the equipment. Preserve useful placements. Apples or apple juice can legitimately sit on the hob waiting for the other ingredient. Keep the existing slide between movable items. [Drop feedback](../../docs/ux.md#work-surface-and-dragging)

### Let players look before asking for help

People can move the mouse wherever their attention goes without consciously searching for a hint. In the [Breakfast recording](https://youtu.be/1TooWxQNrlE?t=10237), simply looking around revealed working pairs. The player kept scanning even after the chapter arrow appeared.

Keep names and the encyclopedia cue on hover. Reveal compatible partners when the player picks up an item or presses a fixed hotspot, on both desktop and touch. Keep the gold outline over a useful destination. Pickup itself provides help, with no extra hint button. [Partner highlighting](../../docs/ux.md#work-surface-and-dragging)

### Put the task in the chapter introduction

The player missed the goals while concentrating on the ingredients. Show the chapter’s opening goals in the introduction, usually one or two and all three in Breakfast. On **Begin**, move that same checklist down to its place on the board. Show only one copy throughout. Adapt the opening tutorial so the player can act on a goal and learn how to explore by picking something up. [Goals and readings](../../docs/ux.md#goals-and-readings) · [Tutorials](../../docs/ux.md#contextual-tutorials)

The [chapter opening review](chapter-openings.md) records which cuts and captions were adopted and where the original wording stays.

### Show the whole collection

On each fresh catalogue launch, show **Make Something Worthwhile** with thumbnails of all available stories. As the title fades, zoom into the selected cover, initially the first story and subsequently the remembered selection. The player lands in the existing carousel without an extra menu or compulsory gesture. Generate the opening entirely from the Markdown catalogue, with no bespoke illustration, fixed lineup or story-specific code.

On first use, pulse the left and right arrows together, alternating with the **Start** arrow. Stop the horizontal cue after the first cover change and the Start cue after entering a story. Keep the horizontal cue across launches if the player has only played Cookbook without browsing. The opening shows the breadth of the collection. The arrows show how to browse it.

Keep the current distinction between a fresh launch and resuming the app. On a warm resume, keep the screen the player left. Skip the opening animation on Home and direct story links. [Catalogue and launch behaviour](../../docs/ux.md#catalogue-and-story-identity)

### Scope and open details

Keep Cookbook first as an accessible introduction. Leave the recipes, chapter structure and difficulty alone. These decisions draw on the two reports we have. We can proceed without recruiting another round of players.

The [remaining choices](../backlog.md#playtester-feedback) include whether a rejected ingredient slides just clear of the hotspot or returns all the way to its starting point and whether to describe Cookbook as *A good place to start* in its own catalogue copy.

## First feedback

https://www.reddit.com/r/aigamedev/comments/1yp6gbh/comment/19uemqvsyk7b5/

Fun game and I learned more about scratch cooking, which I liked. One feedback item: if an ingredient doesn't interact with another (or the equipment area) maybe have it snap back or give a wobble? Apple compote I tried throwing a few things into the equipment (don't remember what it was called) and I'm not sure what actually worked since the ingredients were all overlayed there.

### My response

Last week I spent about four hours trying to make the "slide off" effect when you drag something and the combination doesn't work, trying to make it robust and dependable and intuitive. It looks solidly like I failed! I'll tinker more on it.

## Second feedback

https://www.reddit.com/r/playmygame/comments/1yku9ec/comment/19ue5zswcu8jn/?context=3

[ They played it through on video: https://youtu.be/1TooWxQNrlE?t=10172 ]

I get that doodle god gets boring and you just sit there combining everything into everything until you get something. This feels like the complete opposite extreme where the game literally tells you what to combine and you just hover over everything until there's nothing else highlighting. I think there needs to be a middle ground, perhaps you have access to the whole kitchen and combine to make the cookbook. That premise is actually really interesting and worth developing further.

### My response

Thank you for the comments. It was good to see. And like they say, the customer is always right in matters of taste.

I had put "Cookbook" as the first story thinking it was the easiest way to get started for novices. You already knew what you were doing and I think you'd have found the other stories (especially Creation) more difficult, available swiping through the title card.

I see you didn't notice the "goals" section of the tutorial because you were focus on combining things, and the tutorial about goals just disappeared too quickly. My hope was that people would see the goal, reason about how to accomplish it, and resort to hovering over when they got stuck. On iPhone+iPad where you can't hover, then you need to actually pick things up to see what they combine with, and this takes more physical effort than just hovering with a mouse, so you're incentivized to think goal-first, and only resort to exhaustive trial when you can't figure out from the goals.

(My goal was for it to be educational, for people to learn how to cook, or in Creation to learn about the history of Earth's paleontology and geology and evolution, for a goal-first approach to the game. I put in the highlight because I never wanted people to feel stuck. If you play the other games e.g. Theology then it really is a heavy duty brain workout if you read the stuff.)

I'll have to rethink how I structure this. If people go straight to playing just by hovering over everything, without engaging with the goals, then I've not succeeded in my vision.

I have two concrete ideas: (1) I could make the "these are your goals" tutorial be more in-your-face, not so easy to skim over. (2) I could make web behave like touch, in that you don't see hover targets until you actually pick something up.

As for the idea of abandoning potential targets entirely? Or putting it behind a "hint" mechanism? I guess I could do that. I was worried that doing so would increase the friction just too high. I'll experiment with it.

Once again, sincere thanks for trying it out, and I really appreciate you writing out your feedback.

### They replied

Hey, happy to provide feedback. I'm sorry if it's quite shallow, with so many games in the queue, I'm trying to get through a lot of them really fast so my feedback is very surface level initial thoughts. I do tend to skip over things because of the more hasty approach I'm taking.

I think the vision you have is good, it's hard to convey that to the audience in this kind of medium and that's where a lot of developers do get stuck. But persistence and refinement will get you there.

I did like it overall, everything as far as I remember felt smooth and I didn't run into any technical issues so you have a really strong foundation there. It's a really good job overall, for me it just felt too easy and that probably is because I didn't even pay attention to the goals. Going into it thinking 'doodle god' I just started throwing everything together! haha!

Great job though and I really hope you keep working on it. - If you ever change things up and want another review, you can always submit it to my form again!
