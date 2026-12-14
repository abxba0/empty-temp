# QC Checklist — 2D Still Approval ({{project_title}})

**Project:** {{project_title}}  
**Platform:** {{platform}}  
**Source:** {{qc_source}}  
**Strategy:** Stills-first, low-credit. Inspect every still at 100% zoom while it is a cheap 2D draft. Fix via inpainting before upscaling to {{resolution_hero}} or registering as a Soul ID / Element. Do not proceed on a blocker.

## Blocker Classification

| Classification | Meaning | Action |
|---|---|---|
| YES | Hard blocker — breaks visual DNA / era lock / consistency | Inpaint or regenerate; do NOT proceed to {{resolution_hero}} upscale |
| MEDIUM | Must fix before {{resolution_hero}} upscale or compositing | Re-grade or regenerate; gate on {{resolution_hero}} hero |
| NO | Can be fixed in post | Add grain / adjust in post; not a gate |

## QC Rules (per still)

| ID | Rule | What to look for at 100% zoom | Classification | Fix method |
|---|---|---|---|---|
| QC-01 | Skin material consistency | Real skin pores, wrinkles, or organic texture where {{project_title}} uses synthetic/plastic skin | YES | Inpaint with "waxy plastic skin, glossy, mold seams, painted smile" |
| QC-02 | Smile logic | Asymmetric, fading, or missing permanent painted smile on synthetic characters | YES | Inpaint smile; lock as shared style reference |
| QC-03 | Anachronistic elements | Modern clothing, LED lights, contemporary signage, smartphones, modern cars | YES | Inpaint out or regenerate with era-locked prompt ({{era_lock}} only) |
| QC-04 | Anatomy errors (human chars) | Extra fingers, twisted limbs, merged faces on human characters | YES | Inpaint; human characters need clean anatomy |
| QC-05 | Morphing / seams | Visible seams where synthetic material meets clothing or background | YES | Inpaint edge blending; adjust lighting match |
| QC-06 | Palette drift | Colors shifting away from {{pastel_palette}} | MEDIUM | Re-grade or regenerate with locked color palette |
| QC-07 | Lighting mismatch | Inconsistent light direction between character and environment | MEDIUM | Match lighting direction; regenerate with shared lighting reference |
| QC-08 | Film grain / noise | Excessive digital noise or missing {{film_stock}} grain texture | NO | Add grain in post or regenerate with film-stock prompt |

## Per-Still Approval Checklist

Duplicate this block for every still. Replace {{still_id}} and {{still_name}} with the asset id/name from `asset_registry.json`.

### Still: {{still_id}} — {{still_name}}

Inspector: {{inspector}}   Date: {{inspection_date}}   Draft resolution: {{resolution_draft}}

- [ ] **QC-01 Skin material** — Synthetic skin reads as intentional (not a generation error) — Blocker: YES
- [ ] **QC-02 Smile logic** — Permanent painted smile present on synthetic family — Blocker: YES
- [ ] **QC-03 Anachronisms** — No anachronistic elements ({{era_lock}} era lock) — Blocker: YES
- [ ] **QC-04 Anatomy** — Human characters have clean anatomy — Blocker: YES
- [ ] **QC-05 Morphing / seams** — No visible morphing seams at 100% zoom — Blocker: YES
- [ ] **QC-06 Palette** — Color palette matches {{pastel_palette}} — Blocker: MEDIUM
- [ ] **QC-07 Lighting** — Lighting matches {{lighting_reference}} temperature — Blocker: MEDIUM
- [ ] **QC-08 Film grain** — {{film_stock}} grain texture present / acceptable — Blocker: NO

### Result

- [ ] All YES-blockers resolved → mark APPROVED_DRAFT (update `asset_registry.json`: `status` → `draft_qc_passed`, `qc_checklist_passed` → true)
- [ ] Upscale hero still to {{resolution_hero}} only after approval (`status` → `approved_2k`)
- [ ] Register approved still as Soul ID / Element in {{platform}} Cinema Studio (`status` → `registered_as_element`, `soul_id` populated)

**Approval gate:** No still advances to {{resolution_hero}} upscale or Soul ID registration until every YES blocker passes. MEDIUM items must be fixed before {{resolution_hero}} upscale. NO items may be deferred to post.
