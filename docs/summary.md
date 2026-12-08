[attachments: (1) gameplay trailer 30s, (2) graph of prompts and words that I sent]

# Can AI make a game fun?

Can AI experience fun? No, obviously not. *But what if AI could measure and optimize for fun even without understanding it?* Rather than telling the AI "make the game fun, make no mistakes", I instead gave it a way to measure (a plausible proxy for) how much fun humans would have with the game.

Soren Johnson (lead designer of Civ4) gives us the formula [fun = interesting decisions / time played](https://www.designer-notes.com/8-things-not-to-do-part-i/). I got AI to measure "interesting decisions", hence measure (a proxy for) fun, and I had it keep iterating on game and level design until it scored high enough on this Soren-meter.

Here's the result: [Make Something Worthwhile](https://ljw1004.github.io/make-something/)

With this introduction, I'm inviting you to critique this game and tell me it's not fun, that the Soren-meter is useless! My chief defense is that my kids found it compelling enough to play through three times in a row, and they're my target audience...

By the way, the game (and prompts, harnesses, prototypes) is all [open source](https://github.com/ljw1004/make-something). It's a mechanically simple game, just dragging and dropping without 3D or simulation or complex controls. The challenge was to create engaging gameplay through the choice of things to combine, how they combine, and what goals you're trying to achieve.


## 1. Doodle God, but fun?
*Prototypes until I hit upon a fun gameplay loop.*

It started with me lying in bed one night, chatting with Codex Dot about why I never got into Doodle God or Alchemy Lab. Those games have you drag+drop to combine the basic elements Earth, Air, Fire, Water into more and more advanced things. But I never found them fun because after the first minute it's just random guessing about what can combine. I remembered Sid Meier explaining that a random guess is not an interesting decision. So I gave Dot a single prompt: *"Read Sid Meier on game design, and read about Doodle God. Then make a prototype combination game with interesting decisions."*

[Prototype #1: After the Rain](https://ljw1004.github.io/make-something/archive/prototypes/board.html?experiment=flood)

It was unplayable! *"That's far too confusing. Make something where I can understand the choices."*

[Prototype #2: The Bell Orchard](https://ljw1004.github.io/make-something/archive/prototypes/story.html?game=bell2)

This wasn't in any sense a game. *"Try going back to Doodle God, but remove the random guessing."*

[Prototype #3: Hands-on table](https://ljw1004.github.io/make-something/archive/prototypes/board.html?experiment=hands)

*"That's okay, but I hate the sidebar. Can we have the items just all on the board?"*

[Prototype #5: Elements](https://ljw1004.github.io/make-something/archive/prototypes/board.html?mode=elements)

*"This isn't working. A game has to be a challenge. Let's guide the user with goals, objectives. Forget about the graphics for now."*

[Prototype #6: Cooking](https://ljw1004.github.io/make-something/archive/prototypes/campaign.html?world=food)

Now this was interesting! Codex Dot had the idea to break the game up into chapters, each with its own goals, to keep the challenges small and understandable. I didn't understand until later just how important this idea was. *"Okay, I like the chapter idea. We might have something here. Could you put in some background art?"*

[Prototype #8: A River Worth Returning](https://ljw1004.github.io/make-something/archive/prototypes/campaign.html?world=elements-basket-continuity-v10)

All of this was the brainstorming phase, idle chat on my phone with Codex Dot over several days. It put the results up on private OpenAI-hosted websites, so I could play the prototypes on my phone's browser.

## 2. A formula for fun?
*Iterate with AI playtesters until the measured "fun" score gets high enough*

Back to Soren Johnson and his formula for fun. I had ChatGPT research all it could find about what significant game designers and authors have said about fun.
- [Sid Meier](https://www.gdcvault.com/play/1015756/interesting) (Civ): decisions must be informed and consequential. (But decision density is a design lens, not a calibrated fun score.)
- [Daniel Cook](https://www.gamedeveloper.com/design/the-chemistry-of-game-design) (Triple Town) - fun is learning a skill you can use again.
- [Greg Costikyan](https://worrydream.com/refs/Costikyan_2002_-_I_Have_No_Words_and_I_Must_Design.pdf) (tabletop RPG Paranoia) - fun is overcoming obstacles in pursuit of a goal you care about.
- ... ChatGPT found 16 different essays, chapters, and talks, and in its own AI-ish sort of way it wrote copious documents to digest them all: [research](https://github.com/ljw1004/make-something/blob/main/archive/2026.10.30%20initial%20experiments/docs/research.md), [what are "interesting decisions"](https://github.com/ljw1004/make-something/blob/main/archive/2026.10.30%20initial%20experiments/docs/interesting-decisions-research.md), [how to evaluate](https://github.com/ljw1004/make-something/blob/main/archive/2026.10.30%20initial%20experiments/docs/evaluation.md)

I had Codex write a text-only version of my game UI, so that an AI playtester could crunch through it fast and cheaply. I also made it so the playtester could jump into any of the 218 levels immediately, and be quickly brought up to speed on what would have happened to get to that point.
- [High-level text game](https://ljw1004.github.io/make-something/simulator.html) -- simulates the high-level decisions that a player makes
- [Low-level text game](https://ljw1004.github.io/make-something/simulator.html?mode=detailed) -- simulates the low-level clicks+drags that a player makes

Then I had Codex write a [test harness for fun evaluation](https://github.com/ljw1004/make-something/blob/main/docs/fun-and-evaluation.md). For each of the 218 levels, it had three AI playtesters play through the level and it recorded what steps they took, and the AI playtesters filled out a survey at the end. I used Terra models (cheap ones), and they were told *"You are motivated by 'oddly-satisfying', the satisfaction of putting pieces together. You like meaningful gameplay decisions and want to see how the story unfolds. You like exercising your brain."* Astra (expensive model) graded each of my levels based on three things:
1. **Is the user making interesting decisions? [number: average count of interesting decisions out of all decisions]** Sid Meier defined an interesting decision as one that's informed, and where there isn't a single obviously best answer. I recorded which choice each AI playtester made and had it report alternatives it considered. If each AI playtester made the exact same choice with no alternatives, or if the AI's explanation showed it didn't have a clue, then the grader figured it wasn't interesting.
2. **Is it compelling? Does it hook you in? [number: counts of high/medium/low evals]** Each AI playtester self-reported at the end whether it was eager to continue with the game, as high/medium/low.
3. **Is it worthwhile? [number: number of worthwhile parts]** Greg Costikyan said that fun relates to a goal you care about. I had each AI playtester self-report at the end of the level, most worthwhile parts? Least? Any surprises?

Here's what the AI grader's report looked like: [playtest report](https://github.com/ljw1004/make-something/blob/main/projects/anatomy-study/playtests/2026.11.14_00.43.25/report.md). I had the main AI iterate on level design, see if it could identify good patterns in the highly rated levels or bad patterns in the poorly rated levels, and then take the ten lowest-rated levels by the numbers and try to improve them. I insisted that changes had to be measured by repeated playtests, and if the change didn't work, then the AI should undo it and record the failure and try something else.

*Did it work? Yes.* Although I can *recognize* when I'm having fun, I really don't have the insight to know how to *create* fun. My hope was that these numerical measures would be a good enough proxy for how much fun I or other humans would have, so that AI could search the "fun" space and come up with good results. And it did work: I've replayed this game lots of times now, and I still want to reply. My kids love it.

So what did the AI playtesters and grader discover about fun? Honestly, I can't tell you, and I don't even know what kinds of changes the AI made based on its grading. I did contribute, by spotting continuity errors and awkward writing, by giving narrative structure, and by abandoning attempts that had good fun scores but didn't feel satisfying. But when it came to the mechanics, the gameplay, choosing what ought to combine with what, the AI came up with combinations I wouldn't have thought of. I've played it through many times and still find it fun. Ask me which combinations did that, or how much credit the Soren-meter deserves, and I don't know. I got to be the happy beneficiary of something I still can't quite put my finger on.

## 3. Where did I have to step in?

All this represents about 125k words of prompts that I typed in over ~2000 separate prompts (average 67 words per prompt). That's a huge amount of prompting, the length of a sizeable novel. The AI did 265 hours of work, mostly under an hour at a time but sometimes 6h+.

Clearly I spent lots of time iterating back and forth with it, mostly on (1) story and level design, (2) game engine and UX, and also just a bit on (3) art. *If the AI was the main architect of "gameplay through fun combinations", then what contribution did I make?*

**Story and level design.** The AI contributed a lot of genuinely good ideas, good sets of combinations, ones that I'd have been too overwhelmed to come up with myself. I contributed story arcs, decisions about what material to cut or rework, continuity errors (I tried and failed to have it spot them itself), and common sense.

The AI also developed stories and levels that just didn't "click" with me despite scoring decently enough on the Soren-meter. I wrote them up as [cautionary tales](https://github.com/ljw1004/make-something/blob/main/docs/story-authoring.md#require-a-worthwhile-hook). I had prompted the AI, "Come up with a set of levels based on putting together Meccano / Kiwi Crates since that's all about combining things", and "Come up with a cyberpunk story". It came up with levels that were mechanically fun to play, but they didn't feel *worthwhile* to me, not educational or edifying or moving, or just plain confusing in the way that AI tends to descend into its own jargon, so I scrapped them.

**Game engine and UX.** The AI contributed all the code and tests; I didn't look at any code myself. On the engineering front I contributed "let's step back and rethink this" moments about a new markdown-like file format for level specification. On the UX front, there were a thousand little things that the AI just didn't spot about how a good UI should behave.

I also had AI build a debug/editor mode of the game, which you get by clicking the "bug" icon at the top right. It shows a text editor alongside the game with things like go-to-def and hover tooltips, so you can edit the markdown-format level and see the game updated live. I used this to iterate myself on combinations or text that the AI wasn't getting right.

**Art.** I'm not good at art. For each story, I delayed art until the text-only gameplay was fun. Then I had ChatGPT come up with 10 candidate art styles and I picked the one I liked best. Then I had Codex/imagegen come up with the ~300 different icons that each story needed, and told it to iterate until the icons were clearly legible and distinct to a separate subagent who went in blind. All of this is in the game's [art bible](https://github.com/ljw1004/make-something/blob/main/docs/icon-guide.md). Afterwards I manually prompted+iterated on the ones that looked bad, and this was slow and irritating work.

## 4. What did I get out of this?

*It's strange playing levels that AI created, so I get to experience them as a player not as an author!*
- *Theology* (15 levels). This covers Christian theology from St Augustine in 421 AD to the Council of Trent in 1563 AD. I didn't know much about this, about the theory of grace, the Cathar heresy, all of that... it's all material that AI dug up and put together in response to my prompt *"Make a game about developments in Christian theology"*. It was really enjoyable to play through and learn it all. (I still had lots of work to redirect its writing style, its presentation style, but that's not the same as coming up with content.) *History of Ideas* (58 levels) was the same.
- *Cookbook* (38 levels). This is the one that got my daughters hooked at first. I learnt some cooking techniques that I'd never known before, e.g. butter and water to make choux pastry.
- *Creation* (26 levels). This one I've played over and over again, and I find it moving. It's about geology, paleontology, evolution, ice ages, asteroid impact, the development of language.

Going back to Doodle God, it's a successful commercial game, designed for a broad casual audience and supported by in-app purchases. I wanted something else: I wanted a game that was educational, that demanded the user's attention, that *respected* the user's mental abilities. I don't think the economics would ever have let me create such a niche game unless I had AI to help me.

Anyway, this writeup puts me in the mood to go play the *Creation* levels again...