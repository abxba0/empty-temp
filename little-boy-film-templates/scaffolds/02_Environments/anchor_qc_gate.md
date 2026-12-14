# Anchor QC Gate — {{project_name}}

**Project:** {{project_name}} | **Platform:** {{platform}}  
**Phase:** {{phase}} — anchor still definitions (stills only, zero video credits)  
**Source QC rules:** {{qc_rules_source}}

## Scope

This gate covers all anchor stills defined in this phase:

- Environments (see `{{environments_file}}`): {{environment_list}}
- Props (see `{{props_file}}`): {{prop_list}}

Total: {{total_anchors}} anchors.

Little Boy example anchor list:
- Environments: ENV_001 Desert Town, ENV_002 Model Home Interior, ENV_003 Main Street,
  ENV_004 Army Base, ENV_005 Observation Bunker, ENV_006 Open Desert
- Props: PROP_001 Countdown Object, PROP_002 Military Signage, PROP_003 Starburst Clock,
  PROP_004 Plastic Accessory, PROP_005 Era Objects

## Gate Rule

Every anchor still must pass 2D QC at {{qc_draft_resolution}} draft resolution before it may be:

1. Upscaled to {{qc_upscale_resolution}}, or
2. Registered as a {{soul_id_system}} / Element in {{platform}}.

**Zero video credits are spent in this phase.** All work is 2D still inspection and inpainting only.

## QC Rules Applied

Duplicate / edit rows to match your project. Little Boy example rules:

| ID | Rule | Classification | Gate effect |
|----|------|----------------|-------------|
| {{qc_rule_id_1}} | {{qc_rule_name_1}} | {{qc_rule_classification_1}} | {{qc_rule_effect_1}} |
| {{qc_rule_id_2}} | {{qc_rule_name_2}} | {{qc_rule_classification_2}} | {{qc_rule_effect_2}} |
| {{qc_rule_id_3}} | {{qc_rule_name_3}} | {{qc_rule_classification_3}} | {{qc_rule_effect_3}} |
| {{qc_rule_id_4}} | {{qc_rule_name_4}} | {{qc_rule_classification_4}} | {{qc_rule_effect_4}} |
| {{qc_rule_id_5}} | {{qc_rule_name_5}} | {{qc_rule_classification_5}} | {{qc_rule_effect_5}} |
| {{qc_rule_id_6}} | {{qc_rule_name_6}} | {{qc_rule_classification_6}} | {{qc_rule_effect_6}} |
| {{qc_rule_id_7}} | {{qc_rule_name_7}} | {{qc_rule_classification_7}} | {{qc_rule_effect_7}} |
| {{qc_rule_id_8}} | {{qc_rule_name_8}} | {{qc_rule_classification_8}} | {{qc_rule_effect_8}} |

Little Boy rule examples:
- QC-01 Skin material consistency — YES — hard blocker — Inpaint or regenerate; do NOT proceed to {{qc_upscale_resolution}}
- QC-02 Smile logic — YES — hard blocker — Inpaint smile; lock as shared style reference
- QC-03 Anachronistic elements ({{era_lock}}) — YES — hard blocker — Inpaint out or regenerate era-locked
- QC-04 Anatomy errors — YES — hard blocker — Inpaint; clean anatomy required
- QC-05 Morphing / seams at 100% zoom — YES — hard blocker — Inpaint edge blending; adjust lighting match
- QC-06 Palette drift ({{palette}}) — MEDIUM — Re-grade or regenerate before {{qc_upscale_resolution}} upscale
- QC-07 Lighting mismatch (direction/temperature) — MEDIUM — Match lighting before upscale / compositing
- QC-08 Film grain / noise — NO — May be deferred to post

## Per-Anchor QC Block

Duplicate this block for every anchor. Replace {{anchor_id_placeholder}} and {{anchor_name_placeholder}}
with the id/name from `{{environments_file}}` or `{{props_file}}`.

### Anchor: {{anchor_id}} — {{anchor_name}}

Inspector: ______________   Date: ______________   Draft resolution: {{qc_draft_resolution}}

- [ ] {{qc_rule_name_1}} — blocker {{qc_rule_classification_1}}
- [ ] {{qc_rule_name_2}} — blocker {{qc_rule_classification_2}}
- [ ] {{qc_rule_name_3}} — blocker {{qc_rule_classification_3}}
- [ ] {{qc_rule_name_4}} — blocker {{qc_rule_classification_4}}
- [ ] {{qc_rule_name_5}} — blocker {{qc_rule_classification_5}}
- [ ] {{qc_rule_name_6}} — blocker {{qc_rule_classification_6}}
- [ ] {{qc_rule_name_7}} — blocker {{qc_rule_classification_7}}
- [ ] {{qc_rule_name_8}} — blocker {{qc_rule_classification_8}}

### Result

- [ ] All {{hard_blocker_label}} resolved → mark {{status_qc_passed}} in the anchor YAML (`status` → {{status_qc_passed}})
- [ ] Upscale to {{qc_upscale_resolution}} only after approval (`status` → {{status_approved_2k}})
- [ ] Register approved still as {{soul_id_system}} / Element (`status` → {{status_registered}}, `soul_id` populated)

## Approval Gate

No anchor still advances to {{qc_upscale_resolution}} upscale or {{soul_id_system}} registration until every
{{hard_blocker_label}} blocker passes. {{medium_blocker_label}} items must be fixed before upscale.
{{soft_blocker_label}} items may be deferred to post.

## Credit Rules (this phase)

- Stills only. Zero video credits.
- Credit tier reference: {{credit_tier_low}}, {{credit_tier_med}}, {{credit_tier_high}}.
- Generate each anchor once, lock as a {{soul_id_system}} / Element, reuse via {{reference_method}}.
  Do not re-generate hero shots after style lock.
