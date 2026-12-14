# Credit Gate Reminder — "{{project_name}}" (No Video Credits Until Animatic Approved)

**Project:** {{project_name}} — {{setting}}. {{hook}}.
**Folder:** {{folder}}
**Status:** {{status}} — documentation only. No video generated here.
**Source of truth:** {{credit_gate_source}} (Credit Discipline Rule + Credit Budget + Gate Checklist); {{roadmap_source}} (Credit Budget Summary); {{animatic_instructions_source}} (Animatic Approval Gate)

---

## The Rule

**NO video I2V credits are spent until the free 2D animatic is approved.**

This is the core low-credit discipline of the "{{project_name}}" pipeline: stills are cheap, video is expensive. The animatic ({{nle_platform}} / {{nle_alternative}}, free) validates pacing, shot duration, and emotional tension on locked stills before a single {{video_platform}} video frame is generated.

**Free animatic credit cost: $0.** The free animatic is the zero-credit gate between stills-locking and video I2V generation.

---

## Referenced Documents

| Document | Location | What it governs |
|----------|----------|-----------------|
| Credit Gate | {{credit_gate_source}} | Credit Discipline Rule, Credit Budget table, Gate Checklist |
| Phase Roadmap | {{roadmap_source}} | Roadmap parts + Credit Budget Summary (free animatic = $0) |
| QC Checklist | {{qc_checklist_source}} | 2D still QC rules (QC-01 through QC-N) |
| Animatic Instructions | {{animatic_instructions_source}} | Animatic assembly, duration table, approval gate |

---

## Gate Conditions (All Must Be Met)

Before any video I2V credit is spent, every condition below must be true:

1. **(a) All MVP stills pass QC** — {{mvp_stills}} pass the 2D QC checklist at 100% zoom, with all YES-blockers resolved (`{{qc_checklist_source}}`).
2. **(b) All {{keyframe_count}} storyboard keyframes pass QC** — {{keyframe_list}} — all QC-passed and exported as PNG.
3. **(c) Free animatic approved** — Built from the {{keyframe_count}} approved keyframes in {{nle_platform}} or {{nle_alternative}} (free), playing at target runtime {{target_runtime}}, with pacing, sound design, and visual DNA validated (`{{animatic_instructions_source}}` approval gate).
4. **(d) Each approved still registered as {{soul_id_term}} / Element** — Upscaled to {{upscale_target}} hero and registered as a persistent {{soul_id_term}} / Element in {{cinema_studio}} before use as an I2V input.

**Only after (a) + (b) + (c) + (d) is the GATE OPEN** — video I2V generation permitted, one {{clip_duration}}s clip at a time, each compared against its animatic counterpart.

---

## Credit Budget Summary ({{budget_phase}})

| Phase | Asset Type | Credit Cost | Status |
|-------|-----------|-------------|--------|
{{credit_budget_rows}}

---

## Enforcement Checklist

- [ ] Zero video credits spent in asset-locking / storyboard phases.
- [ ] `{{motion_notes_folder}}` is intentionally the last folder touched — no video credit spent here.
- [ ] No video frame generated until all {{keyframe_count}} keyframes are QC-passed and the animatic is approved.
- [ ] After gate opens: generate one I2V clip at a time ({{clip_duration}}s), expect {{reject_keep_ratio}} reject-to-keep ratio for hero shots, cherry-pick temporally coherent takes.
- [ ] {{anchor_suffix}} marks the single approved keep take per shot; all other takes are {{ref_suffix}} or discarded.

---

## What Happens After the Gate Opens

1. Take each approved {{upscale_target}} still (registered as {{soul_id_term}} / Element) as input to {{video_platform}} I2V.
2. Apply motion directives from `{{motion_directives_source}}`.
3. Generate one {{clip_duration}}s clip at a time.
4. Compare each clip to its animatic counterpart.
5. Only keep clips that match the still's look and motion intent.

---

**Remember:** The animatic is the gate. Approve it on stills and sound alone. Spend video credits only after.

---

*File: {{folder}}/credit_gate_reminder.md — Template. Replace {{variables}} for your project. Little Boy examples appear as inline comments above.*
