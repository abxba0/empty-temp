# QC Checklist — 2D Still Approval (Anime Production)

**Source:** research/phase4_roadmap.md Part 2 — 2D Quality Control Rules  
**Platform:** Higgsfield AI — Cinema Studio Image Mode  
**Strategy:** Stills-first, low-credit. Inspect every still at 100% zoom while it is a cheap 2D draft. Fix via inpainting before upscaling to 2K or registering as a Soul ID / Element. Do not proceed on a blocker.

## Blocker Classification

| Classification | Meaning | Action |
|---|---|---|
| YES | Hard blocker — breaks visual DNA / era lock / consistency | Inpaint or regenerate; do NOT proceed to 2K upscale |
| MEDIUM | Must fix before 2K upscale or compositing | Re-grade or regenerate; gate on 2K hero |
| NO | Can be fixed in post | Add grain / adjust in post; not a gate |

## QC Rules (per still)

| ID | Rule | What to look for at 100% zoom | Classification | Fix method |
|---|---|---|---|---|
| QC-01 | Skin material consistency | Real skin pores, wrinkles, or organic texture on plastic family members | YES | Inpaint with "waxy plastic skin, glossy, mold seams, painted smile" |
| QC-02 | Smile logic | Asymmetric, fading, or missing permanent painted smile on plastic family | YES | Inpaint smile; lock as shared style reference |
| QC-03 | Anachronistic elements | Modern clothing, LED lights, contemporary signage, smartphones, modern cars | YES | Inpaint out or regenerate with era-locked prompt ([YEAR] only) |
| QC-04 | Anatomy errors (human chars) | Extra fingers, twisted limbs, merged faces on Army Officer / MP / Scientist | YES | Inpaint; human characters need clean anatomy |
| QC-05 | Morphing / seams | Visible seams where plastic meets clothing or background | YES | Inpaint edge blending; adjust lighting match |
| QC-06 | Palette drift | Colors shifting away from pastel pink/mint/mustard/sand/army-olive | MEDIUM | Re-grade or regenerate with locked color palette |
| QC-07 | Lighting mismatch | Inconsistent light direction between character and environment | MEDIUM | Match lighting direction; regenerate with shared lighting reference |
| QC-08 | Film grain / noise | Excessive digital noise or missing Kodachrome grain texture | NO | Add grain in post or regenerate with film-stock prompt |

## Per-Still Approval Checklist

Duplicate this block for every still. Replace `{STILL_ID}` and `{STILL_NAME}` with the asset id/name from `asset_registry.json`.

### Still: {STILL_ID} — {STILL_NAME}

Inspector: ______________   Date: ______________   Draft resolution: 1K (1024x1024)

- [ ] **QC-01 Skin material** — Plastic skin reads as intentional (not a generation error) — Blocker: YES
- [ ] **QC-02 Smile logic** — Permanent painted smile present on plastic family — Blocker: YES
- [ ] **QC-03 Anachronisms** — No anachronistic elements ([YEAR] era lock) — Blocker: YES
- [ ] **QC-04 Anatomy** — Human characters (Army Officer / MP / Scientist) have clean anatomy — Blocker: YES
- [ ] **QC-05 Morphing / seams** — No visible morphing seams at 100% zoom — Blocker: YES
- [ ] **QC-06 Palette** — Color palette matches: pastel pink/mint/mustard/sand/army-olive — Blocker: MEDIUM
- [ ] **QC-07 Lighting** — Lighting matches film's golden-hour / neon-dusk temperature — Blocker: MEDIUM
- [ ] **QC-08 Film grain** — Kodachrome grain texture present / acceptable — Blocker: NO

### Result

- [ ] All YES-blockers resolved → mark APPROVED_DRAFT (update `asset_registry.json`: `status` → `draft_qc_passed`, `qc_checklist_passed` → true)
- [ ] Upscale hero still to 2K (2048x2048) only after approval (`status` → `approved_2k`)
- [ ] Register approved still as Soul ID / Element in Higgsfield Cinema Studio (`status` → `registered_as_element`, `soul_id` populated)

**Approval gate:** No still advances to 2K upscale or Soul ID registration until every YES blocker passes. MEDIUM items must be fixed before 2K upscale. NO items may be deferred to post.
