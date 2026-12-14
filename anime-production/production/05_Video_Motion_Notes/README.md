# 05_Video_Motion_Notes/

Folder for **"Anime Production"** video clip prompt assets and motion/camera notes.
Phase 2: PROJECT WORKSPACE & FOLDER TAXONOMY (Higgsfield AI — Soul Cinema / Cinema Studio).

## Purpose

Holds all text-prompt assets for video clips (scenes 1–4) plus video consistency notes covering camera movement, motion strength, duration, lighting, and negative constraints. This is the LAST folder touched: video is generated only after all stills (characters, environments, props, storyboard keyframes) are locked. Video is the most credit-expensive part of the pipeline.

Source: `assets/video_clips/` — mapped via symlinks in this folder (see `VIDEO_MAPPING.md`).

## What goes inside

| Scene | Source asset (mapped) | Content |
|-------|----------------------|---------|
| Scene 1 — Opening | `scene_1_opening_prompt.txt` | Desert town establishing, drone push-in, convoy, plastic mannequins on porches |
| Scene 2 — Plastic family | `scene_2_plastic_family_prompt.txt` | Family at dining table, frozen mannequins, dolly-right, uncanny stillness |
| Scene 3 — Army base | `scene_3_army_base_prompt.txt` | Base at dusk, searchlights, soldiers in formation, "[PLACEHOLDER HOOK]" crate |
| Scene 4 — The big day | `scene_4_the_big_day_prompt.txt` | Neon dusk climax hint, Anime Production alone on Main Street, searchlights, anticipation |
| Video consistency notes | `video_consistency_notes.txt` | Unified prompt prefix, character/environment/lighting/camera consistency, Higgsfield tips |

## Naming convention (files)

Generated video assets follow the pattern below. Prompt `.txt` files are mapped read-only from `assets/video_clips/` and must NOT be edited here — edit the source in `assets/` instead.

```
{NNN}_{scene}_{shot_type}_v{VERSION}{SUFFIX}.{ext}
```

- `{NNN}` — zero-padded shot sequence number (001, 002, ...)
- `{scene}` — snake_case scene key (e.g., `scene_1_opening`, `scene_2_plastic_family`, `scene_3_army_base`, `scene_4_the_big_day`)
- `{shot_type}` — `establishing`, `medium`, `closeup`, `dolly`, `pan`, `drone`, `countdown_graphic`
- `{VERSION}` — `v1`, `v2`, ... increment per regeneration (expect ~10:1 reject-to-keep for hero shots)
- `{SUFFIX}` — optional marker:
  - `_ANCHOR` — approved keep take; the one clip locked into the cut
  - `_REF` — reference take / rejected take retained for comparison
  - `_PLATE` — image-to-video starting frame (a still from 04_Storyboard_Keyframes or 01_Characters/02_Environments)
- `{ext}` — `.mp4` for video clips (motion notes only here — no video is generated in this phase)

Examples:
- `001_scene_1_opening_drone_v1_ANCHOR.mp4` — locked opening establishing clip
- `002_scene_2_family_dolly_v1_ANCHOR.mp4` — locked family dinner clip
- `003_scene_3_base_pan_v1_ANCHOR.mp4` — locked army base clip
- `004_scene_4_big_day_drone_v1_ANCHOR.mp4` — locked climax hint clip

## Consistency rules

- 4–6 second clips; low motion strength for plastic figures (stillness = mannequin), higher motion only for environment (dust, flags, smoke, flash).
- Slow push-ins and static tripod shots; no handheld shake, no fast cuts.
- Motion strength: low to medium (1–4/10). FPS: 24. Aspect ratio: 16:9.
- Use the same unified prompt prefix, seed, and motion settings for clips in the same sequence.
- Generate style frames first (04_Storyboard_Keyframes), then use them as references for video clips.

## Credit budget note

VIDEO IS EXPENSIVE. Stills are cheap. This folder is intentionally last: no video credit is spent until every character, environment, prop, and storyboard keyframe still is locked as an `_ANCHOR`. Expect roughly a 10:1 reject-to-keep ratio for hero shots — cherry-pick temporally coherent takes and keep clips short (4–6s) to minimize credit burn and temporal drift. The `_ANCHOR` suffix marks the single approved keep take per shot; all other takes are `_REF` or discarded.
