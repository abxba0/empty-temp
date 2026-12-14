# Credit Gate — {{project_name}}

Template for credit gate documentation. Defines the 3-gate rule that prevents
any video credit spending until all creative decisions are locked in stills.

Variable naming convention: {{camelCase}} or {{snake_case}}

---

## Core Rule

**Do not generate a single video frame until all three conditions are met:**

(a) All MVP stills pass QC — {{qc_mvp_stills}} — at 100% zoom, all YES-blockers resolved
(b) Animatic approved — free 2D animatic at ~{{target_runtime}}s, pacing, sound, visual DNA validated
(c) Each approved still upscaled to 2K + registered as Soul ID / Element — {{qc_soul_ids}}

*(Fourth checkpoint: each approved still registered as Soul ID / Element — shown in checklist below.)*

---

## Execution Order

1. Generate MVP stills (Wave 1) — {{mvp_stills}} — zero video credits
2. 2D QC at 100% zoom; fix blockers via inpainting
3. Remaining anchors (Wave 2) — all environments + props — zero video credits
4. Register as Soul IDs / Elements (upscale to 2K hero)
5. Composite storyboard keyframes in Image Mode; export PNG — zero video credits
6. Build free animatic in CapCut / DaVinci Resolve (~{{target_runtime}}s)
7. Open credit gate — set `qc_passed=true` and `approved_for_video=true` per shot
8. Generate video I2V clips — one clip at a time — only after gate opens
9. Edit + sound mix → {{final_master}}

---

## Credit Gate Checklist

- [ ] (a) All MVP stills pass 2D QC — {{qc_mvp_stills}}: all YES-blockers resolved at 100% zoom
- [ ] (b) All storyboard keyframes QC-passed + exported as PNG — composites status = locked, {{style_reference}} + {{era}} palette locked
- [ ] (c) Free animatic approved — CapCut / DaVinci Resolve, ~{{target_runtime}}s runtime, pacing + sound design + visual DNA validated
- [ ] (d) All approved stills upscaled to 2K + registered as Soul ID / Element — soul_id filled in asset registry; reference_image_id set in shot bible & motion directives

**GATE OPEN** — Video I2V generation permitted, one clip at a time: {{gate_open}}