# PROJECT_INDEX.md

**"Seven Days"** — Phase 2: PROJECT WORKSPACE & FOLDER TAXONOMY
Higgsfield AI — Soul Cinema / Cinema Studio | [LOCATION, YEAR] | "Tomorrow is the big day."

## Overview

This index documents the production workspace under
`/workspace/app/seven-days/production/`.

It reconstructs the cleanest folder taxonomy for the film and maps every previously
collected asset/prompt from `assets/` into its proper production folder. No images or
video are generated here — text documentation and folder structure only.

Pipeline rule (stills-first, low-credit): build all locked still assets and storyboards
**before** generating any video. Stills are cheap; video is expensive. This structure
enforces that order — `05_Video_Motion_Notes/` is intentionally the last folder touched.

---

## Folder taxonomy (exact names)

| # | Folder | Purpose | Source mapped from |
|---|--------|---------|--------------------|
| 01 | `01_Characters/` | Recurring character prompts + locked character reference sheets (Soul IDs / Elements) | `assets/characters/` |
| 02 | `02_Environments/` | Location prompts + locked environment style frames | `assets/environments/` |
| 03 | `03_Props/` | Hero prop / object prompts + locked prop reference stills | `assets/props_objects/` |
| 04 | `04_Storyboard_Keyframes/` | Style bible: color palette, hero keyframes, lighting & mood studies | `assets/style_frames/` |
| 05 | `05_Video_Motion_Notes/` | Video clip prompts + motion/camera/consistency notes (generated LAST) | `assets/video_clips/` |

Each folder contains:
- `README.md` — folder purpose, naming convention, contents, credit-budget note
- `*_MAPPING.md` — per-folder old→new asset mapping table
- Symlinks to source prompt `.txt` files in `assets/` (read-only references)

---

## Asset mapping: old assets/ → new production/

All collected prompt files are mapped read-only via symlinks. Edit sources in
`assets/`; production folders hold the production-facing copies and conventions.

### 01_Characters/ (from assets/characters/)

| Source | Destination | Character |
|--------|-------------|-----------|
| `placeholder_prompt.txt` | `01_Characters/placeholder_prompt.txt` | Characters (Seven Days child, plastic family, army personnel, townspeople) |

### 02_Environments/ (from assets/environments/)

| Source | Destination | Location |
|--------|-------------|----------|
| `placeholder_prompt.txt` | `02_Environments/placeholder_prompt.txt` | Environments (desert town, model home, Main Street, army base, observation bunker, open desert) |

### 03_Props/ (from assets/props_objects/)

| Source | Destination | Prop category |
|--------|-------------|---------------|
| `placeholder_prompt.txt` | `03_Props/placeholder_prompt.txt` | Props (plastic accessories, atomic-age decor, military props, era objects, big-day objects) |

### 04_Storyboard_Keyframes/ (from assets/style_frames/)

| Source | Destination | Style-frame type |
|--------|-------------|------------------|
| `placeholder_prompt.txt` | `04_Storyboard_Keyframes/placeholder_prompt.txt` | Style frames (title card, town establishing, family portrait, dinner, officer, checkpoint, bunker, atomic test, countdown graphic, material close-up) |

### 05_Video_Motion_Notes/ (from assets/video_clips/)

| Source | Destination | Scene |
|--------|-------------|-------|
| `placeholder_prompt.txt` | `05_Video_Motion_Notes/placeholder_prompt.txt` | Video clips (opening, plastic family, army base, big day) |

---

## File naming convention

All generated assets follow the pattern:

```
{NNN}_{subject}_{shot_type}_v{VERSION}{SUFFIX}.{ext}
```

| Token | Meaning | Example values |
|-------|---------|----------------|
| `{NNN}` | Zero-padded shot/keyframe sequence number | `001`, `002`, ... |
| `{subject}` | snake_case subject key | `seven_days_child`, `plastic_family`, `desert_town`, `countdown_object` |
| `{shot_type}` | shot/keyframe type | `portrait`, `closeup`, `establishing`, `hero_keyframe`, `dolly`, `pan` |
| `{VERSION}` | regeneration version | `v1`, `v2`, ... |
| `{SUFFIX}` | status marker (optional) | `_ANCHOR`, `_REF`, `_PLATE`, `_SHEET` |
| `{ext}` | file type | `.png` (stills), `.mp4` (video) |

### `_ANCHOR` suffix (credit-protected)

The `_ANCHOR` suffix marks the canonical locked asset — a character base image,
environment style frame, prop still, storyboard keyframe, or approved keep take.
Anchors are reused as Higgsfield references / Soul IDs / Elements so any single shot
can be re-generated to match months later. Once locked, an `_ANCHOR` is regenerated
only when the story demands a deliberate change. These are the credit-protected assets
that must be approved before video credits are spent.

### Examples

- `001_seven_days_child_portrait_v1_ANCHOR.png` — locked Seven Days child base portrait
- `002_desert_town_establishing_v1_ANCHOR.png` — locked town style frame
- `003_plastic_prop_lemonade_glass_v1_ANCHOR.png` — locked recurring prop
- `004_scene_1_opening_hero_keyframe_v1_ANCHOR.png` — locked storyboard keyframe
- `005_scene_1_opening_drone_v1_ANCHOR.mp4` — locked video keep take (video only)

---

## Credit budget: stills first, video last

**Stills are cheap; video is expensive.** This structure enforces a stills-first,
low-credit workflow:

1. `01_Characters` → lock character `_ANCHOR` stills (base images + reference sheets).
2. `02_Environments` → lock environment `_ANCHOR` style frames.
3. `03_Props` → lock recurring prop `_ANCHOR` stills (same lemonade glass, countdown
   graphic, test-pattern TV across cuts).
4. `04_Storyboard_Keyframes` → lock the approved style bible (8–12 style frames +
   hero keyframes). The look is frozen here.
5. `05_Video_Motion_Notes` → generate video LAST, only from locked `_ANCHOR` stills
   via image-to-video.

Video generation rules:
- Clips 4–6 seconds; low motion strength for plastic figures, higher only for
  environment (dust, flags, smoke, flash).
- Expect roughly a 10:1 reject-to-keep ratio for hero shots — cherry-pick temporally
  coherent takes.
- The `_ANCHOR` suffix on a `.mp4` marks the single approved keep take per shot;
  all other takes are `_REF` or discarded.

No image or video is generated in this phase — this index and the folder structure
are the production-ready scaffold for the stills-first pipeline.

---

## Source reference

Phase 1 autopsy (consistency architecture, visual DNA, craft rules):
`/workspace/app/seven-days/research/phase1_autopsy.md`

Collected asset prompts (source, mapped read-only into this production workspace):
`/workspace/app/seven-days/assets/`
