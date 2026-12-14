# Credit Gate — Low-Credit Discipline ({{project_title}})

**Project:** {{project_title}}  
**Platform:** {{platform}}  
**Source:** {{roadmap_source}}  
**Strategy:** Stills-first, low-credit. Zero video credits until all locked assets approved.

## Credit Discipline Rule

**Do not generate a single video frame until all three conditions are met:**

1. **(a) All MVP stills pass QC** — {{mvp_stills}} must pass the 2D QC checklist (`qc_checklist.md`) at 100% zoom, with all YES-blockers resolved, before any additional stills are generated.

2. **(b) Animatic approved** — The free 2D animatic (CapCut / DaVinci Resolve) built from the approved storyboard keyframes must play at the target runtime ({{animatic_target_runtime}}), with pacing, sound design, and visual DNA validated.

3. **(c) Each still registered as Soul ID / Element** — Every approved still must be upscaled to {{resolution_hero}} and registered as a persistent Element / Soul ID in {{platform}} Cinema Studio before it is used as an image-to-video (I2V) input.

Only after (a) + (b) + (c) may video I2V clips be generated — one {{default_duration_s}}–{{max_clip_duration_s}}s clip at a time, compared against its animatic counterpart.

## Credit Budget

| Phase | Asset Type | Credit Cost | Status |
|---|---|---|---|
| Phase 1 | {{mvp_count}} MVP stills ({{resolution_draft}} draft) | {{mvp_credit_cost}} | {{mvp_status}} |
| Phase 2 | QC + inpainting (2D only) | {{qc_credit_cost}} | {{qc_status}} |
| Phase 3 | Free animatic (CapCut / Resolve) | {{animatic_credit_cost}} | {{animatic_status}} |
| Phase 4 (future) | Video I2V clips | {{video_credit_cost}} (per clip) | Wait for animatic approval |

## Enforcement

- Stills + QC + animatic: {{stills_cost}}. Generate anchors once, lock as Soul IDs, reuse via reference — do not re-generate hero shots after style lock.
- Video I2V clips: {{video_cost}}. One clip at a time, only after approval. Expect roughly a {{reject_keep_ratio}} reject-to-keep ratio for hero shots — cherry-pick temporally coherent takes.
- Zero video credits are spent in the asset-locking and storyboard phases. {{motion_notes_folder}} is intentionally the last folder touched.

## Gate Checklist

- [ ] {{mvp_still_1}} passes QC ({{qc_example_1}})
- [ ] {{mvp_still_2}} passes QC ({{qc_example_2}})
- [ ] {{mvp_still_3}} passes QC ({{qc_example_3}})
- [ ] {{mvp_still_4}} passes QC ({{qc_example_4}})
- [ ] All {{storyboard_keyframes}} storyboard keyframes pass QC
- [ ] Free animatic approved ({{animatic_target_runtime}} runtime, sound design carries tension)
- [ ] All approved stills upscaled to {{resolution_hero}} and registered as Soul ID / Element
- [ ] **GATE OPEN** — Video I2V generation permitted, one clip at a time
