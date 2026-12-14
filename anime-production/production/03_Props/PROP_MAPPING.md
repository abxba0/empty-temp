# PROP_MAPPING.md

Old → new production mapping for prop/object prompt assets.

Source root: `assets/props_objects/`
Destination: `03_Props/`

| # | Source (assets/props_objects/) | Destination (03_Props/) | Link type | Notes |
|---|-------------------------------|-------------------------|-----------|-------|
| 1 | `plastic_props_prompt.txt` | `plastic_props_prompt.txt` | symlink | Plastic family accessories, household items |
| 2 | `atomic_age_decor_prompt.txt` | `atomic_age_decor_prompt.txt` | symlink | Starburst clocks, boomerang shapes, atom motifs |
| 3 | `military_props_prompt.txt` | `military_props_prompt.txt` | symlink | Army equipment, radios, crates, signage |
| 4 | `era_objects_prompt.txt` | `era_objects_prompt.txt` | symlink | [YEAR]s everyday objects, TV, rotary phone, soda fountain |
| 5 | `the_big_day_objects_prompt.txt` | `the_big_day_objects_prompt.txt` | symlink | Countdown items, test-site signage, "big day" objects |

Mapping rule: every `assets/props_objects/*.txt` prompt is referenced read-only from `03_Props/` via symlink. Edit sources in `assets/`; production folder holds the production-facing copies and per-folder README/naming conventions.

Prop anchor naming examples (see 03_Props/README.md):
- `001_plastic_prop_lemonade_glass_v1_ANCHOR.png`
- `002_big_day_object_countdown_calendar_v1_ANCHOR.png`
- `003_military_prop_restricted_area_sign_v1.png`
- `004_atomic_decor_starburst_clock_v1.png`
