# I2V Job Tracker — {{project_name}}

Template for I2V job tracking documentation. Tracks each video generation
job, credit spend, and take selection.

Variable naming convention: {{camelCase}} or {{snake_case}}

---

## Job Tracking Table

| Shot ID | Take # | Credits Spent | Status | Keep? | Notes |
|---------|--------|---------------|--------|-------|-------|
| {{shot_id_1}} | 1 | {{credits_1}} | generated | {{keep_1}} | {{notes_1}} |
| {{shot_id_2}} | 1 | {{credits_2}} | generated | {{keep_2}} | {{notes_2}} |
| {{shot_id_3}} | 1 | {{credits_3}} | generated | {{keep_3}} | {{notes_3}} |

---

## Credit Rules

- **max_takes_per_shot:** 10 (cherry-pick the temporally coherent take)
- **keep_ratio:** 0.1 (1 keeper per shot, ~10:1 reject:keep for hero shots)
- **One clip at a time** — no batch blasting
- **Only after credit gate opens** — `qc_passed=true` AND `approved_for_video=true`

---

## Instantiation checklist

- [ ] Replace all {{variables}} with project values
- [ ] Record each take's credits spent
- [ ] Mark keep/discard per take
- [ ] Update shot_status.csv with clip_path, take_number, video_credits_spent