# Anchor Registration Plan — {{soul_id_system}} / Elements ({{project_name}})

**Project:** {{project_name}} | **Platform:** {{platform}}  
**Phase:** {{phase}} — anchor registration planning (stills only, zero video credits)  
**Credit budget reference:** {{credit_budget_reference}}

## Purpose

Register all approved anchor stills as persistent {{soul_id_system}} / **Elements** in {{platform}} so they
can be reused via {{reference_method}} across storyboard composite keyframes and later image-to-video
without re-generation.

## Scope

{{total_anchors}} anchors ({{environment_count}} environments + {{prop_count}} props):

| # | Anchor ID | Name | Folder | Credit Tier |
|---|-----------|------|--------|-------------|
{{anchor_rows}}

Little Boy example rows:
| 1 | ENV_001 | Desert Town | `02_Environments/` | Med |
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

1. Pass 2D QC at {{qc_draft_resolution}} draft per `{{qc_gate_file}}` → `status: {{status_qc_passed}}`
2. Be upscaled to {{qc_upscale_resolution}} only after QC approval → `status: {{status_approved_2k}}`
3. Have prompt, seed, and reference image recorded (per `storyboard_matrix.md` PART A / craft rules)

## Registration Steps ({{platform}})

1. **Verify QC** — confirm `status: {{status_qc_passed}}` and {{qc_upscale_resolution}} upscale complete in the anchor YAML.
2. **Register as Element / {{soul_id_system}}** — upload the approved {{qc_upscale_resolution}} still to {{platform}} as a persistent Element / {{soul_id_system}} (identity locking + consistent seed).
3. **Populate `soul_id`** — set the `soul_id` field in the anchor YAML to the registered {{soul_id_system}} (currently `null` at draft).
4. **Update status** — set `status: {{status_registered}}` in the anchor YAML.
5. **Lock style reference** — record the style reference applied so re-generating months later matches.
6. **Mark locked** — once the element is proven reusable across composites, set `status: {{status_locked}}`.

## Naming Convention

**{{soul_id_system}} / Element names** follow the pattern:

{{ELEMENT_ID}}_{{Name}}

Little Boy examples:
- `ENV_001_DesertTown`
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

**Anchor still file names** follow per-folder conventions:

- Environments: `{{environment_file_naming}}`
  - e.g., `001_desert_town_establishing_v1_{{anchor_still_suffix}}.{{ext}}`
- Props: `{{prop_file_naming}}`
  - e.g., `001_big_day_object_countdown_calendar_v1_{{anchor_still_suffix}}.{{ext}}`

The `{{anchor_still_suffix}}` suffix marks credit-protected, reuse-locked assets.

## Credit Budget (this phase)

- Credit tiers: {{credit_tier_low}} (default), {{credit_tier_med}} (wide establishing plates / hero environments).
- **Zero video credits.** Stills only; QC and inpainting are 2D only.
- Generate each anchor once, lock as a {{soul_id_system}} / Element, reuse via {{reference_method}}.
  Do not re-generate hero shots after style lock.
- Recommended credit cap: anchors are generated once per element; composition iterations are absorbed
  in the Med-tier allowance.

## Reuse Model

- **Environments** register as style references / plates; lighting, architecture, and palette match
  across cuts.
- **Props** register as consistent recurring objects — the same object recurs across storyboard keyframes.
- **Shared material logic** anchors (e.g., plastic family) are a set, not independent actors — they share
  ONE material logic (waxy/plastic skin, too-wide eyes, permanent painted smile).
- **Human anchors** keep normal skin and the project's military palette — the only "real" humans.

## Downstream (not in this phase)

Registered anchors feed storyboard composite keyframes and Phase {{video_phase}} image-to-video.
Registration here is stills-only and spends zero video credits.
