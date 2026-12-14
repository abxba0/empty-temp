# Anchor Registration Plan — Higgsfield Soul IDs / Elements (Anime Production)

**Project:** Anime Production | **Platform:** Higgsfield AI — Cinema Studio / Soul Cinema  
**Phase:** Wave 2 Sub-task 2 — anchor registration planning (stills only, zero video credits)  
**Credit budget reference:** `research/phase4_roadmap.md` — Low credit tier per phase

## Purpose

Register all approved anchor stills as persistent Higgsfield **Soul IDs / Elements** in Cinema Studio so they can be reused via character reference + style reference across storyboard composite keyframes (Part B) and later image-to-video (Phase 4/5) without re-generation.

## Scope

**11 anchors** (6 environments + 5 props):

| # | Anchor ID | Name | Folder | Credit Tier |
|---|-----------|------|--------|-------------|
| 1 | ENV_001 | [Setting] Town | `02_Environments/` | Med |
| 2 | ENV_002 | Model Home Interior | `02_Environments/` | Low |
| 3 | ENV_003 | Main Street | `02_Environments/` | Med |
| 4 | ENV_004 | Army Base | `02_Environments/` | Low |
| 5 | ENV_005 | Observation Bunker | `02_Environments/` | Low |
| 6 | ENV_006 | Open Desert | `02_Environments/` | Low |
| 7 | PROP_001 | Countdown Object | `03_Props/` | Low |
| 8 | PROP_002 | Military Signage | `03_Props/` | Low |
| 9 | PROP_003 | Starburst Clock | `03_Props/` | Low |
| 10 | PROP_004 | Plastic Accessory | `03_Props/` | Low |
| 11 | PROP_005 | Era Objects | `03_Props/` | Low |

## Prerequisites (per anchor)

Before registration, the anchor must:

1. Pass 2D QC at 1K draft per `production/02_Environments/anchor_qc_gate.md` → `status: draft_qc_passed`
2. Be upscaled to 2K (2048x2048) only after QC approval → `status: approved_2k`
3. Have prompt, seed, and reference image recorded (per `storyboard_matrix.md` PART A / craft rule 4)

## Registration Steps (Cinema Studio)

1. **Verify QC** — confirm `status: draft_qc_passed` and 2K upscale complete in the anchor YAML.
2. **Register as Element / Soul ID** — upload the approved 2K still to Higgsfield Cinema Studio as a persistent Element / Soul ID (identity locking + consistent seed).
3. **Populate `soul_id`** — set the `soul_id` field in `environment_anchors.yaml` / `prop_anchors.yaml` to the registered Soul ID (currently `null` at draft).
4. **Update status** — set `status: registered_as_element` in the anchor YAML.
5. **Lock style reference** — record the style reference applied ([YEAR]s Kodachrome/Technicolor, pastel desert palette, waxy plastic skin for family anchors) so re-generating months later matches.
6. **Mark locked** — once the element is proven reusable across composites, set `status: locked`.

## Naming Convention

**Soul ID / Element names** follow the `storyboard_matrix.md` PART A pattern:

`{ELEMENT_ID}_{Name}`

Examples:
- `ENV_001_[Setting]Town`
- `ENV_002_ModelHomeInterior`
- `ENV_003_MainStreet`
- `ENV_004_ArmyBase`
- `ENV_005_ObservationBunker`
- `ENV_006_OpenDesert`
- `PROP_001_CountdownObject`
- `PROP_002_MilitarySignage`
- `PROP_003_StarburstClock`
- `PROP_004_PlasticAccessory`
- `PROP_005_EraObjects`

**Anchor still file names** follow the per-folder README conventions:

- Environments: `{NNN}_{location}_{shot_type}_v{VERSION}_ANCHOR.{ext}`
  - e.g., `001_desert_town_establishing_v1_ANCHOR.png`
- Props: `{NNN}_{prop_category}_{object}_v{VERSION}_ANCHOR.{ext}`
  - e.g., `001_big_day_object_countdown_calendar_v1_ANCHOR.png`

The `_ANCHOR` suffix marks credit-protected, reuse-locked assets.

## Credit Budget (this phase)

- **All anchors: Low tier** per `phase4_roadmap.md` credit budget, except ENV_001 and ENV_003 (Med tier — wide establishing plates).
- **Zero video credits.** Stills only; QC and inpainting are 2D only.
- Generate each anchor once, lock as a Soul ID / Element, reuse via character reference + style reference. Do not re-generate hero shots after style lock (Phase 1 craft rule 1).
- Recommended credit cap: anchors are generated once per element; composition iterations are absorbed in the Med-tier ENV_001 / ENV_003 allowance.

## Reuse Model

- **Environments** register as style references / plates; lighting, architecture, and palette match across cuts (pastel desert for town/family; army olive for military).
- **Props** register as consistent recurring objects — the same lemonade glass, countdown graphic, starburst clock, and signage recur across storyboard keyframes.
- **Plastic family anchors** share ONE material logic (waxy/plastic skin, too-wide eyes, permanent painted smile) — they are a set, not four independent actors (Phase 1 §3.1).
- **Military / scientist anchors** keep normal human skin and army-olive palette — the only "real" humans.

## Downstream (not in this phase)

Registered anchors feed `production/04_Storyboard_Keyframes/` Part B composite keyframes (8 frames) and Phase 4/5 image-to-video. Registration here is stills-only and spends zero video credits.
