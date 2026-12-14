# Animatic Instructions — {{project_name}}

Template for animatic build instructions. Build a free 2D animatic from locked
keyframes + sound before spending any video credits. Zero cost.

Variable naming convention: {{camelCase}} or {{snake_case}}

---

## Animatic Build Steps

1. Import {{keyframe_count}} PNG keyframes from {{storyboard_folder}}
2. Arrange in shot order: {{shot_order}}
3. Set clip durations: {{clip_durations}}
4. Add Ken Burns motion (2–5% push-ins) to each keyframe
5. Layer sound per {{sound_cue_sheet}} (4 layers: ambience, beat, score, dialogue)
6. Export animatic video at {{fps}}fps, {{aspect_ratio}}

## Timing Template

| Keyframe | Shot ID | Duration (s) | Cumulative |
|----------|---------|--------------|------------|
| KF_001 | {{shot_id_1}} | {{duration_s_1}} | {{cumulative_1}}s |
| KF_002 | {{shot_id_2}} | {{duration_s_2}} | {{cumulative_2}}s |
| KF_003 | {{shot_id_3}} | {{duration_s_3}} | {{cumulative_3}}s |

**Total animatic runtime: {{total_runtime}} (target {{target_runtime}}).**

## Approval Gate

Before opening the credit gate:

- [ ] All {{keyframe_count}} keyframes QC-passed and exported as PNG
- [ ] Animatic runtime within {{target_runtime}} target
- [ ] Pacing validated (4–6s per clip, trimmed in edit if needed)
- [ ] Sound design validated (all 4 layers present)
- [ ] Visual DNA validated (no palette drift, style reference consistent)

**Animatic approved:** {{animatic_approved}}