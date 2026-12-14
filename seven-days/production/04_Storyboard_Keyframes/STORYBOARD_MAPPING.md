# STORYBOARD_MAPPING.md

Old → new production mapping for style-frame / storyboard keyframe prompt assets.

Source root: `assets/style_frames/`
Destination: `04_Storyboard_Keyframes/`

| # | Source (assets/style_frames/) | Destination (04_Storyboard_Keyframes/) | Link type | Notes |
|---|------------------------------|----------------------------------------|-----------|-------|
| 1 | `placeholder_prompt.txt` | `placeholder_prompt.txt` | symlink | 1950s atomic-age color palette study |

Mapping rule: every `assets/style_frames/*.txt` prompt is referenced read-only from `04_Storyboard_Keyframes/` via symlink. Edit sources in `assets/`; production folder holds the production-facing copies and per-folder README/naming conventions.

Storyboard keyframe naming examples (see 04_Storyboard_Keyframes/README.md):
- `001_scene_1_opening_hero_keyframe_v1_ANCHOR.png`
- `002_scene_2_family_hero_keyframe_v1_ANCHOR.png`
- `003_palette_color_study_v1_ANCHOR.png`
- `004_lighting_mood_study_v1_ANCHOR.png`
