# Credit Gate Reminder — {{project_name}}

Reminder: do not spend a single Higgsfield video I2V credit until all credit
gate conditions pass. This file is referenced by {{folder}} and checked
before every video generation step.

Variable naming convention: {{camelCase}} or {{snake_case}}

---

## Credit Gate Conditions (all must be true)

| Gate | Condition | How to verify |
|------|-----------|---------------|
| (a) | All MVP stills pass 2D QC | `qc_checklist.md` — all YES-blockers resolved at 100% zoom |
| (b) | All storyboard keyframes QC-passed + exported as PNG | storyboard composites status = `locked` |
| (c) | Free animatic approved (~target runtime, pacing, sound, visual DNA) | animatic gate checklist |
| (d) | Each approved still upscaled to 2K + registered as Soul ID / Element | `soul_id` filled in asset registry |

**Gate open:** {{gate_open}}
**Only after gate opens:** run I2V runner, one clip at a time.

---

## Credit Budget

| Phase | Asset Type | Credit Cost |
|-------|-----------|-------------|
| Stills + QC + animatic | 2D images only | Low to ~$0 |
| Video I2V clips | Per clip, after gate | High (~10:1 reject:keep for hero shots) |

---

## Enforcement

The `generate_i2v_runner.py` script enforces this gate: only shots where
`qc_passed=true` AND `approved_for_video=true` in `shot_status.csv` are processed.
Dry-run is the default mode (no API calls, no credits spent).