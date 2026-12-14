# 04_Storyboard_Keyframes/

Folder for **"Anime Production"** storyboard keyframes and style-frame assets.
Phase 2: PROJECT WORKSPACE & FOLDER TAXONOMY (Higgsfield AI — Soul Cinema / Cinema Studio).

## Purpose

Holds the approved style bible: 8–12 style frames and hero keyframes that establish the film's visual identity (color, lighting, grain, character look, era texture) BEFORE any video is generated. This is the stills-first gate: the look is locked here, then image-to-video builds motion from these keyframes.

Source: `assets/style_frames/` — mapped via symlinks in this folder (see `STORYBOARD_MAPPING.md`).

## What goes inside

| Style-frame type | Source asset (mapped) | Role |
|------------------|----------------------|------|
| Color palette | `color_palette_prompt.txt` | Pastel pink, mint, mustard, desert sand, army olive — narrow gamut to limit color drift |
| Hero keyframes | `keyframe_prompt.txt` | Four hero keyframes: Anime Production, plastic family dinner, army base at dusk, desert town wide shot |
| Lighting & mood | `lighting_mood_prompt.txt` | Golden hour, harsh desert sun, neon dusk, film grain / Kodachrome look |

## Naming convention (files)

Generated storyboard/keyframe assets follow the pattern below. Prompt `.txt` files are mapped read-only from `assets/style_frames/` and must NOT be edited here — edit the source in `assets/` instead.

```
{NNN}_{scene}_{keyframe_type}_v{VERSION}{SUFFIX}.{ext}
```

- `{NNN}` — zero-padded keyframe sequence number (001, 002, ...)
- `{scene}` — snake_case scene key (e.g., `scene_1_opening`, `scene_2_family`, `scene_3_base`, `scene_4_big_day`, `palette`, `lighting`)
- `{keyframe_type}` — `style_frame`, `hero_keyframe`, `color_study`, `lighting_study`, `mood_board`
- `{VERSION}` — `v1`, `v2`, ... increment per regeneration
- `{SUFFIX}` — optional marker:
  - `_ANCHOR` — canonical approved style frame / keyframe in the style bible. Locked reference for all I2V shots derived from it.
  - `_REF` — style reference applied to video generations
  - `_PLATE` — starting frame for image-to-video (temporal consistency)
- `{ext}` — `.png` for stills

Examples:
- `001_scene_1_opening_hero_keyframe_v1_ANCHOR.png` — locked desert town establishing keyframe
- `002_scene_2_family_hero_keyframe_v1_ANCHOR.png` — locked plastic family dinner keyframe
- `003_palette_color_study_v1_ANCHOR.png` — locked color palette reference
- `004_lighting_mood_study_v1_ANCHOR.png` — locked lighting/mood reference

## Consistency rules

- Build the approved style bible (8–12 style frames) and character bible first. Use image-to-video for every character shot — never text-to-video for recurring characters.
- Every hero shot records its seed and reference images so it can be re-generated to match.
- Use keyframes as Higgsfield image-to-video starting frames for temporal consistency across clips.

## Credit budget note

Storyboard keyframes/style frames are cheap stills; the video derived from them is expensive. The entire look is locked in this folder before a single video credit is spent. Re-generating video after a style change wastes credits and breaks continuity — that is why `_ANCHOR` keyframes are credit-protected.
