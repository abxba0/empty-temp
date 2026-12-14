# I2V Job Tracker — {{project_title}} video generation workflow

**Project:** {{project_title}} | **Pipeline:** production/pipeline/  
**Tool:** `production/pipeline/scripts/generate_i2v_runner.py`  
**Platform:** {{platform}} (Soul Cinema / Cinema Studio) — image-to-video

This document describes how video generation jobs are tracked for the {{shot_count}}-shot
bible, per the credit gate discipline in `production/credit_gate.md`.

---

## Core discipline: one clip at a time

Video I2V credits are **High cost** and are spent only after the credit gate
opens (all MVP stills pass QC, the free animatic is approved, and every
approved still is registered as a {{platform}} Soul ID / Element). Generation is
**one clip at a time**, compared against its animatic counterpart before any
subsequent clip is started. No batch blasting.

## Take policy (i2v_batch_config.yaml)

| Setting | Value | Meaning |
|---|---|---|
| max_takes_per_shot | {{max_takes_per_shot}} | Up to {{max_takes_per_shot}} takes per shot |
| keep_ratio | {{keep_ratio}} | Keep {{keep_ratio}} of takes (the {{reject_keep_ratio}} reject:keep expectation for hero shots) |
| credit_budget_per_shot | TBD | Not published in credit_gate.md; fill in once {{platform}} rates are confirmed |
| output_dir | {{clip_output_dir}} | Staged kept clips (relative to production/pipeline/) |

For every approved shot the runner generates up to `max_takes_per_shot` takes,
evaluates each one, and keeps the top `ceil(max_takes * keep_ratio)` (1 per
shot with the current config).

## Job tracking workflow

1. **Credit gate check.** The runner reads `{{shot_status_csv}}` and
   processes only shots where `qc_passed=true` AND `approved_for_video=true`.
   Every other shot is skipped with a log message.
2. **Prompt rendering.** For each approved shot, `{{i2v_template}}` is rendered via
   the prompts library from shot bible + motion directive variables.
3. **Generate takes.** `HiggsfieldClient.generate_i2v()` is called once per
   take (through the client stub until the SDK/REST contract is confirmed).
4. **Compare to animatic.** Each take is compared against its animatic
   counterpart (from the free 2D animatic built from the {{storyboard_keyframes}}
   storyboard keyframes — see {{roadmap_source}} Part 3):
   - Keep only clips that match the locked still's look (1950s Kodachrome /
     Technicolor, {{pastel_palette_name}}, {{synthetic_skin_desc}} for the family,
     normal skin for military/scientists) and the motion intent from
     `motion_directives.yaml`.
   - Reject morphing artifacts, shifting geometry, melting faces, expression
     changes.
   - Reject clips with timeline drift over the {{default_duration_s}}–{{max_clip_duration_s}}s clip window.
5. **Keep best.** The top-scoring take per shot is kept; the rest are logged
   as rejected.
6. **Update shot_status.csv after each take batch.** Once a shot's takes are
   evaluated, its row is updated:
   - `status` → `video_generated` (or `video_failed` if no take passes)
   - `clip_path` → path of the kept take under `{{clip_output_dir}}`
   - `take_number` → take number of the kept take
   - `video_credits_spent` → credits spent across all takes for that shot

   Rows for shots not yet approved are left untouched.

## Shot status columns

`{{shot_status_csv}}`:

| Column | Meaning |
|---|---|
| shot_id | SH_001..SH_0{{shot_count}} |
| scene / shot_type | From shot bible |
| status | storyboarded → video_generated / video_failed |
| animatic_duration_s | Target clip length ({{default_duration_s}}–{{max_clip_duration_s}}s) |
| clip_path | Kept clip under {{clip_output_dir}} |
| take_number | Kept take number |
| video_credits_spent | Credits consumed for the shot |
| qc_passed / approved_for_video | Credit gate flags |
| final_master_path | Filled in the edit phase |

## Dry-run vs real mode

- `generate_i2v_runner.py` (default, `--dry-run`): prints the plan — which
  shots pass the gate, the rendered prompt, every simulated take with job id,
  status, credits, output path, and the keep/reject decision — without calling
  the API and without mutating `{{shot_status_csv}}`.
- `--no-dry-run`: makes real calls through `HiggsfieldClient` (requires
  `{{HIGGSFIELD_API_KEY_ENV}}`). The client is currently a stub
  (`production/pipeline/src/little_boy_pipeline/higgsfield.py`) whose methods
  raise `NotImplementedError` until an SDK or REST contract is confirmed; every
  real-mode take is logged as a stub error and no row is promoted to
  `video_generated`.

## Reference

- `production/pipeline/config/i2v_batch_config.yaml` — take/credit/output config
- `production/pipeline/README.md` — how to run the runner
- `production/credit_gate.md` — credit discipline and gate checklist
- `production/05_Video_Motion_Notes/motion_directives.yaml` — per-shot motion
  directives (category, motion strength, camera move, subject motion,
  motion brush regions)
