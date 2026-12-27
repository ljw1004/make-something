# Creation study

This is Creation's single archive, named for its first completed study on **5 November 2026**. Later work stays here as dated records and production passes. The [live manuscript](../../stories/creation/creation.md) and its [single design brief](../../stories/creation/design-brief.md) own the current story and intent.

**[Supplied inspiration images](inspiration/README.md)** — all eleven originals are preserved here, including the Ravilious landscape and style studies, Pluscarden Abbey, Blake, Burne-Jones and manuscript illustrations. They match the earlier checkout byte for byte; the collection index records provenance and links every file.

## Development record

The later [shared square-icon pass](<../2026.11.06 app icon/2026.11.06-shared-icons/README.md>) extends the accepted mosaic into a full opaque square for catalogue and home-screen use. Its selected master and exact request remain with that shared app/story work; the original circular master is preserved in the story-icon archive.

On 10 November, the user selected [the simpler light-and-wave icon](production/2026.11.10-icons/README.md) for the catalogue and home screen. The detailed circular mosaic now illustrates Song of creation at 144px diameter; its original 1254px circular and square masters remain unchanged in their archives.

| Date | Work and retained material |
|---|---|
| 5 November 2026 | [First edition](2026.11.05-first-edition.md): scientific/artistic [research](research.md), [working notes](2026.11.05-first-edition-notes.md), 202 combinations, six fast/detailed campaigns and [original production sources](production/README.md). |
| 5 November 2026 | [Accepted revision](2026.11.05-revision.md): [working notes](2026.11.05-revision-notes.md), 187 combinations across 26 chapters, [revised artwork production](production/2026.11.05-revision/README.md), supplied inspiration and the [promotion record](promotion.md). |
| 6 November 2026 | [Approved night sky](production/2026.11.06-night-sky/README.md): final painting, photographic composition settings, exact retained request, accumulated review criteria and export. |
| 6 November 2026 | [Encyclopedia](2026.11.06-encyclopedia.md): source revisions, editorial selection, 183 nonfiction entries, artwork credits and review outcomes. |
| 6 November 2026 | [Advancing glacier](production/2026.11.06-glacier/README.md): selected master, final request, export, scientific sources and review criteria. |
| 6 November 2026 | [Catalogue-icon comparison](production/2026.11.06-catalogue-icon/README.md): requested Ravilious-style alternatives; the user retained the mosaic from the shared [story-icon project](<../2026.11.06 story icons/README.md>). |
| 10 November 2026 | [Simpler identity and Song of creation](production/2026.11.10-icons/README.md): selected light-and-wave master, closer-composition comparison, exact requests, original-mosaic preservation and item reuse. |
| 10 November 2026 | [Richer ending colour](production/2026.11.10-ending-colour/README.md): accepted saturation preview, full-resolution master, exact request and matching full-page export geometry. |
| 1 December 2026 | [Opening nebula](production/2026.12.01-opening-nebula/README.md) retains the astronomical candidates, Sun-in-void comparisons and requests. Chamaeleon I became the live cover and Chapter 1 backdrop. |
| 2 December 2026 | [Woodland eye](production/2026.12.02-woodland-eye/README.md) retains the grey mouse lemur painting, requests and earlier primate and gecko comparisons for the chapter 13 change. |
| 2 December 2026 | [Discovery icon studies](production/2026.12.02-discovery/README.md) show the chapter 23 sequence, three candidates and the selected over-the-shoulder transformation of Lunar hypothesis. |
| 8 December 2026 | [Tides and the intertidal shore](production/2026.12.08-tidal-flats/README.md) pairs the planetary tidal bulges with a rocky shore at low water and records the earlier sand-flat painting. |
| 9 December 2026 | [Creation ancestry artwork](production/2026.12.09-ancestry/README.md) pairs the five revised icons with their earlier paintings and records their sources and export geometry. |
| 14 December 2026 | [Five learnt-consistency icons](production/2026.12.14-learnt-consistency/README.md) preserve the paintings, requests and recovery of the shared circular frame. |
| 21 December 2026 | [Limbed vertebrates](production/2026.12.21-limbed-vertebrates/README.md) shows the forefeet braced on mud and the tail in water. The record includes the new painting, framing and recognition check. |
| 27 December 2026 | [Cave registration](production/2026.12.27-cave-registration/export.mjs) aligns the dark ledge and adds the deer and stars to one lit cave. |

The original and revised campaigns share [playtests/](playtests/) and [art-review/](art-review/), retaining their existing timestamped directories. [Original runner instructions](tools/README.md) and [revision runner instructions](tools/2026.11.05-revision/README.md) describe their respective historical versions. The retained [revision manuscript](creation.md) and adjacent `assets/` are the completed 5 November study reference; edit the live story for subsequent changes.

## Preservation and provenance

Consolidated on 6 November 2026 from the former Creation study, revision, sky, encyclopedia and glacier archives, plus the Creation-only icon comparison. All retained files were inventoried before relocation. Artwork, inspiration, frozen playtest reports, source prompts and historical production records are preserved; navigation links and the supported sky/glacier export locations were updated. The original production paths remain in place for the revision's source-art references.

Historical `projects/creation-study` paths, request input paths, source hashes and commands describe their original checkouts. Resolve them through the dated records rather than treating them as current regeneration instructions. The icon comparison's original `archive/2026.11.06 story icons/creation-ravilious-experiment/` inputs now live in `production/2026.11.06-catalogue-icon/`; its inspiration inputs now live in `inspiration/`. Exact requests remain unchanged. The shared mosaic master remains in the story-icon archive.

The [night-sky reference record](production/2026.11.06-night-sky/review-brief.md) distinguishes the supplied conversation attachments, which had no retained local originals or URLs, from the eleven checked-in inspiration files. Its survey downloads and intermediate composition inputs were deliberately discarded during that earlier work; this consolidation does not recover those materials. The final artwork and its photographic attribution are retained.

Reports retain their original evidence limits and are not continuous human playthroughs or replayable sessions. Unresolved work stays in the [backlog](../../projects/backlog.md). Future additions follow the [archive policy](../README.md#project-evidence).

## 27 December 2026 cave registration

Run `node "archive/2026.11.05 creation study/production/2026.12.27-cave-registration/export.mjs"` from the repository root to rebuild the four live `c25-*.webp` files under `stories/creation/assets/`. The inputs are the frozen 5 November exports in this study’s [assets](assets/). The [original layout](production/2026.11.05-revision/scene-state-layout.json) supplies the common crop and floor fade. The new exporter records the registration mesh and pigment masks. All three 1560 × 3376 hotspots remain centred at (390, 844) on the 780 × 1688 background.

The torch ledge in the dark painting extended beyond the lit ledge. The later paintings also shifted the torch, rock and antlers slightly. The exporter maps the dark contours onto their lit positions and uses one lit image beneath both pigment additions. Lossless encoding after a shared WebP prefilter keeps the surrounding scene identical. This adds 4.6 MB to the four exports combined.

Reviewed all four states at 390 × 844. Decoded comparisons at 1×, 2× and 4× confined the change from deer to stars to the eleven dot masks. Creation lint reported zero errors and fourteen warnings about item fates, placement and the fixed analysis limit.
