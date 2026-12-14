# VIDEO_MAPPING.md

Old → new production mapping for video clip / motion-note prompt assets.

Source root: `assets/video_clips/`
Destination: `05_Video_Motion_Notes/`

| # | Source (assets/video_clips/) | Destination (05_Video_Motion_Notes/) | Link type | Notes |
|---|-----------------------------|--------------------------------------|-----------|-------|
| 1 | `placeholder_prompt.txt` | `placeholder_prompt.txt` | symlink | Video clips (opening, plastic family, army base, big day) |

Mapping rule: every `assets/video_clips/*.txt` prompt is referenced read-only from `05_Video_Motion_Notes/` via symlink. Edit sources in `assets/`; production folder holds the production-facing copies and per-folder README/naming conventions.

Video anchor naming examples (see 05_Video_Motion_Notes/README.md):
- `001_scene_1_opening_drone_v1_ANCHOR.mp4`
- `002_scene_2_family_dolly_v1_ANCHOR.mp4`
- `003_scene_3_base_pan_v1_ANCHOR.mp4`
- `004_scene_4_big_day_drone_v1_ANCHOR.mp4`

Credit note: video is generated LAST, only after all stills in 01_Characters, 02_Environments, 03_Props, and 04_Storyboard_Keyframes are locked as `_ANCHOR` assets.
