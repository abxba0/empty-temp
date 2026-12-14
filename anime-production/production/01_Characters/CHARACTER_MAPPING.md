# CHARACTER_MAPPING.md

Old → new production mapping for character prompt assets.

Source root: `assets/characters/`
Destination: `01_Characters/`

| # | Source (assets/characters/) | Destination (01_Characters/) | Link type | Notes |
|---|-----------------------------|------------------------------|-----------|-------|
| 1 | `anime_production_prompt.txt` | `anime_production_prompt.txt` | symlink | Protagonist — Anime Production, plastic-family style |
| 2 | `plastic_family_prompt.txt` | `plastic_family_prompt.txt` | symlink | Father, mother, sister mannequins |
| 3 | `army_personnel_prompt.txt` | `army_personnel_prompt.txt` | symlink | Soldiers/officers, olive drab, normal skin |
| 4 | `townspeople_prompt.txt` | `townspeople_prompt.txt` | symlink | Background residents, plastic aesthetic |
| 5 | `character_consistency_notes.txt` | `character_consistency_notes.txt` | symlink | Character reference, seed locking, style reference |

Mapping rule: every `assets/characters/*.txt` prompt is referenced read-only from `01_Characters/` via symlink. Edit sources in `assets/`; production folder holds the production-facing copies and per-folder README/naming conventions.

Character anchor naming examples (see 01_Characters/README.md):
- `001_anime_production_portrait_v1_ANCHOR.png`
- `002_plastic_family_group_v1_ANCHOR.png`
- `003_army_officer_portrait_v1.png`
- `004_anime_production_closeup_v2.png`
