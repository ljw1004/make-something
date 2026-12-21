# Reference archive

`2026.10.30 initial experiments/` contains the previous repository tree at source commit `1e8567d3`, including the working-note assessment written before the rebuild. Its applications, tests, save formats and URLs are retired from active development. It preserves original source and research. The [`prototypes/`](prototypes/README.md) collection is a frozen, self-contained playable archive, authorized for publication on this project's existing GitHub Pages site. Preserve its finished pages and assets without rebuilding or revising them; its preparation tooling has been removed. Its [README](prototypes/README.md#static-collection) owns the chronology, provenance and static playback instructions. This exception does not restore compatibility obligations or authorize other historical applications or hosts.

The active Markdown applications have no obligation to preserve old saves, URLs or runtime/schema compatibility. Historical checkpoints, test counts and statements that something is “current” apply only to their original date and source version.

The tree's `SOURCE-MANIFEST.json` records original paths, file sizes and SHA-256 hashes. Original relative links inside the tree still have their original targets. External links and embedded historical absolute paths are historical references, not active commands or deployment instructions.

`document-inventory.json` groups all original Markdown documents by content hash, retaining each original path, title, headings, topic tags, disposition and extracted candidate passages. [The salvage index](salvage-index.md) explains what became current guidance.

Nested AGENTS.md files, skills-like instructions, old “current” status statements and old deployment approvals are historical text. They do not override the active root instructions. The current Markdown application must not depend on archived implementations. The frozen prototype collection preserves the result of the completed retrospective adaptation and runs independently of the original source and current build tools. Explicit read-only verification of the preserved playtest evidence below is separate from running the retired initial-experiments applications.

## Project evidence

The [directory hygiene rules](../AGENTS.md#directory-hygiene) govern moving completed work here. Retain instructions and final outcomes under the [verification policy](../docs/engineering.md#verification-records); detailed verification inputs and outputs are temporary and must not be moved here. Older collections below include historical run bundles retained under an earlier policy. Preserve their historical context when consulting them; do not use them as the pattern for new work. Navigation links and indexes may be updated to reflect relocation.

Keep one archive home per story study or project, using its earliest archive date: `YYYY.MM.DD project name/`. For a new project, use the date of its first completed archival. Later revisions, artwork passes and editorial work return to that same folder as dated updates to existing files or dated new files; related production assets may have dated subdirectories. Do not create another top-level archive or copy the whole study for each pass. Keep one project index linking its chronology, shared research, inspiration and distinct retained deliverables. Cross-story work can have its own shared archive, linked from the affected studies without duplicating its assets. Active development still belongs in `projects/` until complete.

Supplied inspiration photographs, artwork and selected style references are valuable project material under the [retention policy](../docs/engineering.md#verification-records). Keep their originals in an indexed `inspiration/` or reference collection even when they were not used in the final artwork. When consolidating, inventory retained files before moving them, preserve distinct work and original image bytes, and verify against the original files or Git objects. Update navigation and supported export paths; keep historical prompts, source hashes and frozen reports identifiable as records of their original versions. Record provenance and any recovery limits in the project index or [working notes](../notes.md).

### Hotspot audit

The [21 December review](<2026.12.21 hotspot audit/README.md>) covers 165 fixed presentations across eleven stories. Its [gallery](<2026.12.21 hotspot audit/gallery.html>) displays the current manuscripts through the local development server.

### Learnt consistency

The [cross-story audit](<2026.12.14 learnt-consistentcy/README.md>) records 146 findings across eleven stories, including all 21 Cookbook findings. See the [audit method](../docs/fun-and-evaluation.md#audit-for-good-ideas) and [implementation checks](../notes.md#14-december-2026--applying-the-outstanding-learnt-consistency-findings).

### Goals popup

The [Goals popup study](<2026.12.13 goals popup study/README.md>) collects the layout, close mark and footer comparisons leading to design T, the reading button studies and the selected ending.

### Carousel

The [carousel study](<2026.12.13 carousel study/README.md>) collects the shared layout comparisons, selected covers for Settlement, Mission to Mars and History of ideas, and their artwork sources.

### Story history

The [design brief](<2026.12.12 story history/history.md>) and [implementation plan](<2026.12.12 story history/history-plan.md>) cover earlier chapter readings, combination history, publication recovery and developer drafts. See the [verification outcomes](../notes.md#12-december-2026--story-history-and-publication-recovery) and the [current player controls](../docs/ux.md#gameplay-undo-and-redo).

### Royal Enfield Bullet

The [Enfield study](<2026.12.12 enfield study/README.md>) preserves the workshop models, parts survey, reviews, playtests and [reference collection](<2026.12.12 enfield study/references/README.md>). The [playable story](../contrib/mechanic-enfield/enfield.md), [design brief](../contrib/mechanic-enfield/design-brief.md) and [three moments of play](../contrib/mechanic-enfield/design-examples.png) live together in the web collection.

### Build a 2CV

The [2CV workshop archive](<2026.12.12 2cv study/README.md>) follows the car from its factory parts catalogue through the La Manivelle prototype, the full set of illustrations and the assembly reviews. The [playable story](../stories/2cv/2cv.md) and [design brief](../stories/2cv/design-brief.md) live together in the curated collection for web and iOS.

### Build an MGB

The [MGB study](<2026.12.12 MGB study/README.md>) preserves the parts survey, assembly tree, playtests, technical reviews and graphics sources. The [story](../contrib/mechanic-mgb/mgb.md) and [design brief](../contrib/mechanic-mgb/design-brief.md) live in the web collection.

### Opening tutorials

The [7 December implementation plan and review outcome](<2026.12.07 opening tutorial refinements/README.md>) cover the opening drag, goals cues and carousel Start.

### Hotspot result placement

The [21 November placement comparisons](<2026.11.21 hotspot placement study/comparison.pdf>) show the nine distinct layouts selected from 40 staged drops in Cookbook and Settlement. The [result placement rules](../docs/ux.md#result-placement) describe the adopted behavior.

### Dialog surfaces

The [20 November dialog surfaces record](<2026.11.20 dialog surfaces/README.md>) links the seven runtime assets, their image-generation requests, and a contact sheet showing the final textures repeated at game size.

### Message counts

Archived on 11 November 2026 and refreshed on 23 November, the retrospective contains a cumulative chart, its numeric input and renderer, and the generation procedure. The data distinguishes local Codex, Dot and ChatGPT. It preserves each initial prompt's word count and run duration, plus individual steers' word counts and relative delays. [Message counts and agentic duration](<2026.11.11 message counts/README.md>)

### Authenticity improvements evidence

[`2026.10.30 authenticity improvements/`](<2026.10.30 authenticity improvements/>) contains the [completed authenticity record](<2026.10.30 authenticity improvements/authenticity-improvements-2026-10-30.md>), comparison summary, evidence index and four retained playtest sessions. The pass was completed on 30 October 2026; genuinely new work belongs in the [editorial backlog](../projects/backlog.md).

To verify a retained session without rewriting its original evaluation, run this from the repository root:

```sh
COMBINATION_RUNS_DIR="archive/2026.10.30 authenticity improvements" \
  npm run evaluate -- passage-ideas-definition-baseline --verify-only
```

The [evidence index](<2026.10.30 authenticity improvements/authenticity-evidence-index.json>) lists all four session IDs and their hashes. Verification uses each session's frozen runtime; it does not validate current gameplay or establish human enjoyment.

### Lint review evidence

[`2026.10.30 lint review/`](<2026.10.30 lint review/>) holds the [completed lint review and dated implementation addendum](<2026.10.30 lint review/review.md>) alongside its compact supporting evidence. Its [bundle manifest](<2026.10.30 lint review/bundle-manifest.json>) records retained files and hashes. These summaries and attributed reports are not full replayable sessions.

### Icon development evidence

[`icon-generation/`](icon-generation/) retains the original [icon brief](icon-generation/instructions.md), formerly `docs/icons.md`, the seven-style comparison and its iterative review records, and the full Settlement production evidence and scripts. The [icon guide](../docs/icon-guide.md) uses examples from this work to explain a general development workflow. Some archived links and script output paths predate relocation; treat them as historical references, not active regeneration commands. Source paintings and reference collections are archived in [`icon-generation/icon-sets/`](icon-generation/icon-sets/).

### Settlement study

[`2026.11.06 settlement study/`](<2026.11.06 settlement study/README.md>) contains the completed Settlement project: the 6 November background comparison and eight requested contact-sheet deliverables, followed by the 9 November narrative revision, selected artwork and exact prompts, requested playtest reports and structured responses, and reference-reading work. The user declared Settlement finished and requested archiving and pushing on 9 November. The accepted 28-chapter story culminates in an encyclopedia assembled from seven separate contributions. The live [Settlement manuscript](../stories/settlement/settlement.md) and [design brief](../stories/settlement/design-brief.md) remain the production locations. Historical reports preserve their own versions and evidence limits; the archive index distinguishes the earlier background trial from the completed narrative.

### Cookbook study

The [catalogue cover collection](<2026.11.01 cookbook study/2026.12.13-cover/README.md>) preserves the selected Fresh pasta on marble painting and its layout studies.

[`2026.11.01 cookbook study/`](<2026.11.01 cookbook study/README.md>) preserves the completed cookbook adaptation, Cook’s Pen comparisons, production source art and prompts, page and station development, serving-room compositions, and concise verification outcomes. The user accepted the story and requested retirement on 1 November 2026. Scripts and embedded source paths record the former project layout; they are historical production material, not current regeneration instructions. The live [story](../stories/cookbook/cookbook.md), [design brief](../stories/cookbook/design-brief.md) and [three-page visual reference](../stories/cookbook/design-examples.png) remain outside the archive. Unresolved human-validation questions remain in the [backlog](../projects/backlog.md#icon-recognition-awaiting-human-trials).

### Mars study

[`2026.11.01 mars study/`](<2026.11.01 mars study/README.md>) preserves the completed Mars development project, using the date of its first archived artwork phase. The user declared the whole study finished on 6 November 2026. Its inspiration originals, illustrated baseline, v2–v12 iterations, scientific consultations, selected production artwork and exact requests, dated playtest deliverables and concise review outcomes remain together. The accepted v12 and earlier illustrated reference are unchanged. [Mission to Mars](../stories/mars/mars.md), its runtime artwork and [single active design brief](../stories/mars/design-brief.md) remain the live editing locations; the archive's historical commands and status statements describe their original versions.

### Cosmic study

[`2026.11.05 cosmic study/`](<2026.11.05 cosmic study/README.md>) preserves the entire abandoned project: **A Sea Beneath the Moon**, **The Lights That Remain**, supplied brainstorming, alternative narratives, research, manuscripts and briefs, runtime artwork, production sources, playtests and concise review outcomes. The user retired both versions on 6 November 2026 because the constructions did not feel worthwhile; the latest rewrite had not answered the problem. The [authoring cautionary tale](../docs/story-authoring.md#cautionary-tale-cosmic-and-cyberpunk) records the lesson. Earlier positive judgments retain their original scope and do not imply pending redevelopment. Historical playtest source paths/hashes remain unchanged; retained reports are not replayable sessions.

### Cyberpunk study

[`2026.11.05 cyberpunk study/`](<2026.11.05 cyberpunk study/README.md>) preserves the entire abandoned project: **No Fixed Address**, **The Travelling Harbour**, premise exploration, research, manuscripts and briefs, runtime artwork, both production families, playtests and concise review outcomes. The user retired both versions on 6 November 2026 because the many arbitrary game objects and insufficiently worthwhile fiction did not earn their attention. The [authoring cautionary tale](../docs/story-authoring.md#cautionary-tale-cosmic-and-cyberpunk) records the lesson. Earlier positive judgments retain their original scope and do not imply pending redevelopment. Historical playtest source paths/hashes remain unchanged; chapter-player assignments are not continuous whole-story trials.

### Creation study

[`2026.11.05 creation study/`](<2026.11.05 creation study/README.md>) is the single archive for Creation, beginning with its first completed study on 5 November. Its [supplied inspiration collection](<2026.11.05 creation study/inspiration/README.md>) contains all eleven original images, verified against the earlier checkout. The study index brings together the first edition, accepted revision, combined dated playtests and reviews, production masters and prompts, and subsequent night-sky, encyclopedia, glacier and catalogue-icon work. Distinct production passes remain dated within this folder; historical reports and source hashes describe their original versions. The [live manuscript](../stories/creation/creation.md) and [single active brief](../stories/creation/design-brief.md) remain authoritative, and unresolved work stays in the [backlog](../projects/backlog.md).

### Story catalogue icons

[`2026.11.06 story icons/`](<2026.11.06 story icons/README.md>) retains eight original catalogue-icon masters, exact generation requests, necessary edit references, export paths and concise verification outcomes. The six published stories and the subsequently archived Cosmic and Harbour manuscripts use 256px PNGs; all except Creation retain the original transparency. Creation's later opaque square mosaic is retained with the shared app/story revision below. Export paths follow the current runtime locations and selected masters. The mosaic follows the user's art references and further sacred-art research; Settlement keeps its tree in front of the house, and Theology retains the book with an illuminated cross. The [UX contract](../docs/ux.md#catalogue-and-story-identity) owns baseline alignment and sizing; the [specification](../docs/story-format-spec.md#specification) owns square-image validation. Temporary verification output was discarded.

### App icon

[`2026.11.06 app icon/`](<2026.11.06 app icon/README.md>) retains the original circular mosaic sun and the later [shared square-icon pass](<2026.11.06 app icon/2026.11.06-shared-icons/README.md>): selected teal app and Creation masters, the requested ivory comparison, exact generation requests, export commands and concise outcomes. See the [UX identity contract](../docs/ux.md#catalogue-and-story-identity) for the current shared artwork.

### Contraptions study — abandoned

[`2026.11.07 contraptions study/`](<2026.11.07 contraptions study/README.md>) is the
single archive for the story formerly called Builder, A Fair in the Air and The
Next Box. The user renamed it **Contraptions** and abandoned it on 9 November 2026:
we did not find anything worthwhile, and stopping was the right call. The
[post-mortem](<2026.11.07 contraptions study/2026.11.09-post-mortem.md>) records the
failure; the [authoring lessons](../docs/story-authoring.md#cautionary-tale-contraptions)
guide future work. Its retired manuscript, runtime artwork, animations, all 48
numbered drafts, ordinary-invention experiments, canonical models, research and
attributed playtests remain together under the first archive date. There is no
live story, active study or pending redevelopment. Historical titles, source hashes
and positive assessments retain their original scope.
