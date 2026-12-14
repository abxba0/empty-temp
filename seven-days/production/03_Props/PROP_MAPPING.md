# PROP_MAPPING.md

Old → new production mapping for prop/object prompt assets.

Source root: `assets/props_objects/`
Destination: `03_Props/`

| # | Source (assets/props_objects/) | Destination (03_Props/) | Link type | Notes |
|---|-------------------------------|-------------------------|-----------|-------|
| 1 | `placeholder_prompt.txt` | `placeholder_prompt.txt` | symlink | Props (plastic accessories, atomic-age decor, military props, era objects, big-day objects) |

Mapping rule: every `assets/props_objects/*.txt` prompt is referenced read-only from `03_Props/` via symlink. Edit sources in `assets/`; production folder holds the production-facing copies and per-folder README/naming conventions.

Prop anchor naming examples (see 03_Props/README.md):
- `001_plastic_prop_lemonade_glass_v1_ANCHOR.png`
- `002_big_day_object_countdown_calendar_v1_ANCHOR.png`
- `003_military_prop_restricted_area_sign_v1.png`
- `004_atomic_decor_starburst_clock_v1.png`
