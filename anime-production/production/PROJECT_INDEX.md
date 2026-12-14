# PROJECT_INDEX.md

**"Anime Production"** — Phase 2: PROJECT WORKSPACE & FOLDER TAXONOMY
Higgsfield AI — Soul Cinema / Cinema Studio | [LOCATION], [YEAR] | "[placeholder hook]"

## Overview

This index documents the production workspace under
`/workspace/app/anime-production/production/`.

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

All 22 collected prompt files are mapped read-only via symlinks. Edit sources in
`assets/`; production folders hold the production-facing copies and conventions.

### 01_Characters/ (from assets/characters/)

| Source | Destination | Character |
|--------|-------------|-----------|
| `anime_production_prompt.txt` | `01_Characters/anime_production_prompt.txt` | Anime Production (protagonist) |
| `plastic_family_prompt.txt` | `01_Characters/plastic_family_prompt.txt` | Plastic family (father, mother, sister) |
| `army_personnel_prompt.txt` | `01_Characters/army_personnel_prompt.txt` | Army soldiers / officers |
| `townspeople_prompt.txt` | `01_Characters/townspeople_prompt.txt` | Background desert-town residents |
| `character_consistency_notes.txt` | `01_Characters/character_consistency_notes.txt` | Character reference, seed, style reference |

### 02_Environments/ (from assets/environments/)

| Source | Destination | Location |
|--------|-------------|----------|
| `desert_town_prompt.txt` | `02_Environments/desert_town_prompt.txt` | Army-built perfect desert town, establishing |
| `army_base_prompt.txt` | `02_Environments/army_base_prompt.txt` | Military base / barracks / hangars |
| `town_interiors_prompt.txt` | `02_Environments/town_interiors_prompt.txt` | Plastic family home interiors |
| `desert_landscape_prompt.txt` | `02_Environments/desert_landscape_prompt.txt` | Open desert |
| `street_scene_prompt.txt` | `02_Environments/street_scene_prompt.txt` | Town Main Street |

### 03_Props/ (from assets/props_objects/)

| Source | Destination | Prop category |
|--------|-------------|---------------|
| `plastic_props_prompt.txt` | `03_Props/plastic_props_prompt.txt` | Plastic family accessories |
| `atomic_age_decor_prompt.txt` | `03_Props/atomic_age_decor_prompt.txt` | Atomic-age decor |
| `military_props_prompt.txt` | `03_Props/military_props_prompt.txt` | Military props / signage |
| `era_objects_prompt.txt` | `03_Props/era_objects_prompt.txt` | Era objects / tech |
| `the_big_day_objects_prompt.txt` | `03_Props/the_big_day_objects_prompt.txt` | Big-day / countdown objects |

### 04_Storyboard_Keyframes/ (from assets/style_frames/)

| Source | Destination | Style-frame type |
|--------|-------------|------------------|
| `color_palette_prompt.txt` | `04_Storyboard_Keyframes/color_palette_prompt.txt` | Color palette study |
| `keyframe_prompt.txt` | `04_Storyboard_Keyframes/keyframe_prompt.txt` | Hero keyframes (4 scenes) |
| `lighting_mood_prompt.txt` | `04_Storyboard_Keyframes/lighting_mood_prompt.txt` | Lighting & mood study |

### 05_Video_Motion_Notes/ (from assets/video_clips/)

| Source | Destination | Scene |
|--------|-------------|-------|
| `scene_1_opening_prompt.txt` | `05_Video_Motion_Notes/scene_1_opening_prompt.txt` | Scene 1 — Opening establishing |
| `scene_2_plastic_family_prompt.txt` | `05_Video_Motion_Notes/scene_2_plastic_family_prompt.txt` | Scene 2 — Plastic family |
| `scene_3_army_base_prompt.txt` | `05_Video_Motion_Notes/scene_3_army_base_prompt.txt` | Scene 3 — Army base |
| `scene_4_the_big_day_prompt.txt` | `05_Video_Motion_Notes/scene_4_the_big_day_prompt.txt` | Scene 4 — The big day |
| `video_consistency_notes.txt` | `05_Video_Motion_Notes/video_consistency_notes.txt` | Video consistency notes |

---

## File naming convention

All generated assets follow the pattern:

```
{NNN}_{subject}_{shot_type}_v{VERSION}{SUFFIX}.{ext}
```

| Token | Meaning | Example values |
|-------|---------|----------------|
| `{NNN}` | Zero-padded shot/keyframe sequence number | `001`, `002`, ... |
| `{subject}` | snake_case subject key | `anime_production`, `plastic_family`, `desert_town`, `lemonade_glass` |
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

- `001_anime_production_portrait_v1_ANCHOR.png` — locked Anime Production base portrait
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
`/workspace/app/anime-production/research/phase1_autopsy.md`

Collected asset prompts (source, mapped read-only into this production workspace):
`/workspace/app/anime-production/assets/`
