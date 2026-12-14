# Soul ID / Element Mapping — "Anime Production"

**Source:** `BLUEPRINT.md` Phase 3 — Asset-Locking & Storyboard Matrix (PART A: Base Elements)  
**Platform:** Higgsfield AI — Soul Cinema / Cinema Studio  
**Folder:** `production/01_Characters/`

Per BLUEPRINT.md Phase 3, recurring characters are generated once as anchor stills and locked as
persistent **Soul IDs / Elements** in Higgsfield Cinema Studio before any video credits are spent.
All entries below are **pending registration** (current status: `draft`; `soul_id: null`).

Credit tier: `Low` for all characters (stills are cheap; video is expensive).

| CHAR id | Name | Planned Element / Soul ID name | Registration status | Credit tier | Folder | Prompt source | soul_id |
|---------|------|-------------------------------|---------------------|-------------|--------|---------------|---------|
| CHAR_001 | Anime Production (Son / Protagonist) | `anime-production-anchor` | pending | Low | `01_Characters/` | `assets/characters/anime_production_prompt.txt` | null |
| CHAR_002 | Patriarch (Father) | `patriarch-anchor` | pending | Low | `01_Characters/` | `assets/characters/plastic_family_prompt.txt` | null |
| CHAR_003 | Matriarch (Mother) | `matriarch-anchor` | pending | Low | `01_Characters/` | `assets/characters/plastic_family_prompt.txt` | null |
| CHAR_004 | Daughter (Sister) | `daughter-anchor` | pending | Low | `01_Characters/` | `assets/characters/plastic_family_prompt.txt` | null |
| CHAR_005 | Army Officer | `army-officer-anchor` | pending | Low | `01_Characters/` | `assets/characters/army_personnel_prompt.txt` | null |
| CHAR_006 | MP / Guard | `mp-guard-anchor` | pending | Low | `01_Characters/` | `assets/characters/army_personnel_prompt.txt` | null |
| CHAR_007 | Scientist / Physicist | `scientist-anchor` | pending | Low | `01_Characters/` | `assets/characters/army_personnel_prompt.txt` | null |
| CHAR_008 | Townspeople / background family 1 | `townspeople-family-1-anchor` | pending | Low | `01_Characters/` | `assets/characters/townspeople_prompt.txt` | null |
| CHAR_009 | Townspeople / background family 2 | `townspeople-family-2-anchor` | pending | Low | `01_Characters/` | `assets/characters/townspeople_prompt.txt` | null |
| CHAR_010 | Townspeople / background family 3 | `townspeople-family-3-anchor` | pending | Low | `01_Characters/` | `assets/characters/townspeople_prompt.txt` | null |

## Registration notes

- **Registration status:** `pending` for all 10 characters. No Soul IDs / Elements are registered yet (asset_registry.json `soul_ids_registered: 0`). Registration happens after the anchor still is generated at 1K draft, passes QC, and is upscaled to 2K hero (BLUEPRINT.md NEXT ACTIONS steps 3–4).
- **Element name convention:** `{character-slug}-anchor`, matching the `_ANCHOR` suffix naming in `README.md` (e.g., `001_anime_production_portrait_v1_ANCHOR.png`). The Element name is a planning placeholder; confirm the exact identifier against the Cinema Studio dashboard at registration time.
- **Plastic family SET:** CHAR_001–CHAR_004 share one material logic and are registered as a set (four Elements with linked reference sheets), not four independent actors. Register all four before any family shot is animated.
- **Military / scientist:** CHAR_005–CHAR_007 are "real" humans (normal skin) and registered separately from the plastic family.
- **Background townspeople:** CHAR_008–CHAR_010 are establishing-shot scale filler, registered at Low credit tier with varied pastel palettes but shared waxy material logic.
- **Workflow (BLUEPRINT.md Phase 3 PART C):** generate anchor still on neutral background → save as Soul ID / Element → composite into storyboard scenes in Image Mode → set focal length/aperture/blocking per frame → lock Kodachrome/Technicolor style reference + [YEAR] palette → export PNG keyframes for animatic. Zero video credits used in Phase 3.

## Cross-reference

- Character definitions: `character_bible.yaml`
- Reference sheet requirements: `character_reference_sheets.md`
- Consistency rules: `character_consistency_rules.md`
- Asset registry: `production/asset_registry.json` (CHAR_001–CHAR_010, all `status: draft`, `soul_id: null`)
