# Limbed vertebrates · 21 December 2026

The two right-facing ochre animals in chapter 12 were hard to tell apart. The [selected painting, C](variants/C-closer.png) shows a broad-headed animal pulling onto mud, facing left and toward the viewer. Both feet clear the rim. The upright [reptile](../../../../stories/creation/assets/icons/reptiles.webp) stays on its rock.

## Production

The [requests](requests.json) record the built-in ImageGen edits and their inputs. The [close view](close-view.png) supplied the input for the second pass because the circular crop cut through a foot and the tail. The [wider view](limbed-vertebrates.png) fixed the crop, but the player found it too murky. The [sunlit version](sunlit.png) lightened the animal and subdued the ripples. The three reference WebPs reproduced byte for byte from the [original atlas](../masters/icons-05.png) with the [revision plan](../2026.11.05-revision/icon-plan.json).

The player liked the colours but could barely see the eyes. The [four-way comparison](variants/comparison.png) shows [A, larger eyes](side-view.png), [B, brighter irises](variants/B-amber.png), [C, closer head](variants/C-closer.png) and [D, heavier lids](variants/D-lids.png). B, C and D each used A as the source.

The [single-icon plan](icon-plan.json) selects the entire opaque 1254 × 1254 square. The [exporter](../2026.11.05-revision/export-icons.py) applies the standard ivory and ochre frame and circular alpha mask. Run from the repository root to compare a temporary export with the [live WebP](../../../../stories/creation/assets/icons/limbed-vertebrates.webp).

```sh
(
set -e
production="archive/2026.11.05 creation study/production"
mkdir -p runs
scratch=$(mktemp -d runs/limbed-vertebrates.XXXXXXXX)
uv run "$production/2026.11.05-revision/export-icons.py" \
  --plan "$production/2026.12.21-limbed-vertebrates/icon-plan.json" --output "$scratch"
cmp "$scratch/limbed-vertebrates.webp" stories/creation/assets/icons/limbed-vertebrates.webp
rm "$scratch/limbed-vertebrates.webp" "$scratch/selected-exports.json"
rmdir "$scratch"
)
```

The 256 × 256 lossless WebP reproduced byte for byte. Its alpha mask matched Reptiles exactly.

## Review at 64px

Two fresh agents reviewed the wider view on 21 December at 16:58 Pacific time.

- Asked to identify each unnamed picture and describe its posture, the first reviewer saw an amphibian in the shallows, a lizard standing on rock and a fish surfacing. The low stance and splayed feet distinguished the new animal. The exact lineage remained ambiguous.
- Asked to compare style and silhouette across the creating combination and all three uses, the second reviewer recommended keeping the painting. The back and tail lose some contrast in the ripples. The planted feet and broad head carry the distinction.

Static browser comparisons covered the coastal fern forest and open grassland backgrounds, including the egg, small mammal and grazing herd branches. These checks did not measure human recognition.

Two fresh agents reviewed the sunlit revision at 17:09 Pacific time. Asked to identify the unnamed animal and its activity, the blind reviewer saw a low animal on a bank and guessed a lizard or crocodile, noting the frog-like head. The reviewer comparing it with the fish and reptile could distinguish its splayed feet on the bank and tail in the water. The brighter green draws more attention than the neighbouring animals. Keep the brighter silhouette. The chapter supplies the evolutionary context.

The grassland recipe now uses Small furred animals. The revised comparison covered the shoreline animal's creation, both remaining uses and the mammal route to Grazing herds. Detailed text checks on the live manuscript confirmed that players can make the herd or track scents first and hunt directly or at the watering place.

At 17:11 and 17:13 Pacific time, fresh reviewers checked facial details on the angled and frontal versions. The far eye could be mistaken for a bump at 64px. Turning the head forward improved separation, but the player preferred the angled pose.

At 17:16, two fresh reviewers compared A–D for eye visibility, expression and pose. At 64px the reviewer preferred C for its two distinct eyes and planted feet. At 128px the reviewer preferred A for the space around the far foot and the more natural position of the far eye. The player favoured C. Its closer crop keeps the toes and curled tail inside the frame.
