# Anchor QC Gate — Environment + Prop Anchor Stills (Anime Production)

**Project:** Anime Production | **Platform:** Higgsfield AI — Cinema Studio Image Mode  
**Phase:** Wave 2 Sub-task 2 — anchor still definitions (stills only, zero video credits)  
**Source QC rules:** `production/qc_checklist.md` (research/phase4_roadmap.md Part 2 — 2D Quality Control Rules)

## Scope

This gate covers all anchor stills defined in this phase:

- **6 environments** (see `02_Environments/environment_anchors.yaml`): ENV_001 [Setting] Town, ENV_002 Model Home Interior, ENV_003 Main Street, ENV_004 Army Base, ENV_005 Observation Bunker, ENV_006 Open Desert
- **5 props** (see `03_Props/prop_anchors.yaml`): PROP_001 Countdown Object, PROP_002 Military Signage, PROP_003 Starburst Clock, PROP_004 Plastic Accessory, PROP_005 Era Objects

Total: **11 anchors** (6 environments + 5 props).

## Gate Rule

Every anchor still must pass 2D QC at **1K draft resolution (1024x1024)** per `qc_checklist.md` before it may be:

1. Upscaled to 2K (2048x2048), or
2. Registered as a Higgsfield Soul ID / Element in Cinema Studio.

**Zero video credits are spent in this phase.** All work is 2D still inspection and inpainting only.

## QC Rules Applied (from qc_checklist.md)

| ID | Rule | Classification | Gate effect |
|----|------|----------------|-------------|
| QC-01 | Skin material consistency (waxy plastic on family; normal skin on military) | YES — hard blocker | Inpaint or regenerate; do NOT proceed to 2K |
| QC-02 | Smile logic (permanent painted smile on plastic family) | YES — hard blocker | Inpaint smile; lock as shared style reference |
| QC-03 | Anachronistic elements ([YEAR] era lock) | YES — hard blocker | Inpaint out or regenerate era-locked |
| QC-04 | Anatomy errors (Army Officer / MP / Scientist human chars) | YES — hard blocker | Inpaint; clean human anatomy required |
| QC-05 | Morphing / seams at 100% zoom | YES — hard blocker | Inpaint edge blending; adjust lighting match |
| QC-06 | Palette drift (pastel pink/mint/mustard/sand/army-olive) | MEDIUM | Re-grade or regenerate before 2K upscale |
| QC-07 | Lighting mismatch (direction/temperature) | MEDIUM | Match lighting before 2K upscale / compositing |
| QC-08 | Film grain / noise (Kodachrome texture) | NO | May be deferred to post |

## Per-Anchor QC Block

Duplicate this block for every anchor. Replace `{ANCHOR_ID}` and `{ANCHOR_NAME}` with the id/name from `environment_anchors.yaml` or `prop_anchors.yaml`.

### Anchor: {ANCHOR_ID} — {ANCHOR_NAME}

Inspector: ______________   Date: ______________   Draft resolution: 1K (1024x1024)

- [ ] QC-01 Skin material — blocker YES
- [ ] QC-02 Smile logic — blocker YES (plastic family anchors only)
- [ ] QC-03 Anachronisms — blocker YES ([YEAR] era lock)
- [ ] QC-04 Anatomy — blocker YES (human military/scientist anchors only)
- [ ] QC-05 Morphing / seams — blocker YES
- [ ] QC-06 Palette — blocker MEDIUM
- [ ] QC-07 Lighting — blocker MEDIUM
- [ ] QC-08 Film grain — blocker NO (deferrable to post)

### Result

- [ ] All YES-blockers resolved → mark `draft_qc_passed` in the anchor YAML (`status` → `draft_qc_passed`)
- [ ] Upscale to 2K (2048x2048) only after approval (`status` → `approved_2k`)
- [ ] Register approved still as Soul ID / Element in Higgsfield Cinema Studio (`status` → `registered_as_element`, `soul_id` populated)

## Approval Gate

No anchor still advances to 2K upscale or Soul ID registration until every YES blocker passes. MEDIUM items must be fixed before 2K upscale. NO items may be deferred to post.

## Credit Rules (this phase)

- Stills only. Zero video credits.
- All anchors are Low credit tier except ENV_001 and ENV_003 (Med tier, per `storyboard_matrix.md` PART A) — wide establishing plates that typically need more composition iterations.
- Generate each anchor once, lock as a Soul ID / Element, reuse via character reference + style reference. Do not re-generate hero shots after style lock (Phase 1 craft rule 1).
