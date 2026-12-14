# ENVIRONMENT_MAPPING.md

Old → new production mapping for environment prompt assets.

Source root: `assets/environments/`
Destination: `02_Environments/`

| # | Source (assets/environments/) | Destination (02_Environments/) | Link type | Notes |
|---|-------------------------------|--------------------------------|-----------|-------|
| 1 | `placeholder_prompt.txt` | `placeholder_prompt.txt` | symlink | Army-built perfect desert town, establishing |

Mapping rule: every `assets/environments/*.txt` prompt is referenced read-only from `02_Environments/` via symlink. Edit sources in `assets/`; production folder holds the production-facing copies and per-folder README/naming conventions.

Environment anchor naming examples (see 02_Environments/README.md):
- `001_desert_town_establishing_v1_ANCHOR.png`
- `002_army_base_wide_v1_ANCHOR.png`
- `003_town_interior_medium_v1.png`
- `004_desert_landscape_wide_v1_PLATE.png`
