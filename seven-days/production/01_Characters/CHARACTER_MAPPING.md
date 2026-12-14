# CHARACTER_MAPPING.md

Old → new production mapping for character prompt assets.

Source root: `assets/characters/`
Destination: `01_Characters/`

| # | Source (assets/characters/) | Destination (01_Characters/) | Link type | Notes |
|---|-----------------------------|------------------------------|-----------|-------|
| 1 | `placeholder_prompt.txt` | `placeholder_prompt.txt` | symlink | Characters (Seven Days child, plastic family, army personnel, townspeople) |

Mapping rule: every `assets/characters/*.txt` prompt is referenced read-only from `01_Characters/` via symlink. Edit sources in `assets/`; production folder holds the production-facing copies and per-folder README/naming conventions.

Character anchor naming examples (see 01_Characters/README.md):
- `001_seven_days_child_portrait_v1_ANCHOR.png`
- `002_plastic_family_group_v1_ANCHOR.png`
- `003_army_officer_portrait_v1.png`
- `004_seven_days_child_closeup_v2.png`
