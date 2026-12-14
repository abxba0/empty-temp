# Credit Gate Reminder — "Anime Production" (No Video Credits Until Animatic Approved)

**Project:** Anime Production — [LOCATION], [YEAR] army-built desert town, smiling plastic families, "[placeholder hook]."
**Folder:** `production/05_Video_Motion_Notes/`
**Status:** Wave 3, Sub-task 2 — documentation only. No video generated here.
**Source of truth:** `production/credit_gate.md` (Credit Discipline Rule + Credit Budget + Gate Checklist); `research/phase4_roadmap.md` (Credit Budget Summary, Phase 4 Part 3 = $0); `production/04_Storyboard_Keyframes/animatic_instructions.md` (Animatic Approval Gate)

---

## The Rule

**NO video I2V credits are spent until the free 2D animatic is approved.**

This is the core low-credit discipline of the "Anime Production" pipeline: stills are cheap, video is expensive. The animatic (CapCut / DaVinci Resolve free) validates pacing, shot duration, and emotional tension on locked stills before a single Higgsfield video frame is generated.

**Phase 4 Part 3 credit cost: $0.** The free animatic is the zero-credit gate between stills-locking and video I2V generation.

---

## Referenced Documents

| Document | Location | What it governs |
|----------|----------|-----------------|
| Credit Gate | `production/credit_gate.md` | Credit Discipline Rule, Credit Budget table, Gate Checklist |
| Phase 4 Roadmap | `research/phase4_roadmap.md` | Parts 1-3 + Credit Budget Summary (Phase 4 Part 3 = $0) |
| QC Checklist | `production/qc_checklist.md` | 2D still QC rules (QC-01 through QC-08) |
| Animatic Instructions | `production/04_Storyboard_Keyframes/animatic_instructions.md` | Animatic assembly, duration table, approval gate |

---

## Gate Conditions (All Must Be Met)

Before any video I2V credit is spent, every condition below must be true:

1. **(a) All MVP stills pass QC** — CHAR_001 (Anime Production), Plastic Family Dinner (CHAR_002-004), Desert Town Establishing (ENV_001), and "Big Day" Countdown Object (PROP_001) pass the 2D QC checklist at 100% zoom, with all YES-blockers resolved (`qc_checklist.md`).
2. **(b) All 8 storyboard keyframes pass QC** — Opening town wide, Anime Production portrait, family dinner, officer close-up, Main Street, countdown object, base at dusk, atomic flash hint — all QC-passed and exported as PNG.
3. **(c) Free animatic approved** — Built from the 8 approved keyframes in CapCut or DaVinci Resolve (free), playing at target runtime ~36-40s, with pacing, sound design, and visual DNA validated (`animatic_instructions.md` approval gate).
4. **(d) Each approved still registered as Soul ID / Element** — Upscaled to 2K hero and registered as a persistent Element / Soul ID in Higgsfield Cinema Studio before use as an I2V input.

**Only after (a) + (b) + (c) + (d) is the GATE OPEN** — video I2V generation permitted, one 4-6s clip at a time, each compared against its animatic counterpart.

---

## Credit Budget Summary (Phase 4)

| Phase | Asset Type | Credit Cost | Status |
|-------|-----------|-------------|--------|
| Phase 4 Part 1 | 4 MVP stills (1K draft) | ~Low | Stills only |
| Phase 4 Part 2 | QC + inpainting (2D only) | ~Low (inpainting credits) | Stills only |
| Phase 4 Part 3 | Free animatic (CapCut / Resolve) | **$0** | **Zero video credits** |
| Phase 5 (future) | Video I2V clips | High (per clip) | Wait for animatic approval |

---

## Enforcement Checklist

- [ ] Zero video credits spent in asset-locking / storyboard phases.
- [ ] `05_Video_Motion_Notes/` is intentionally the last folder touched — no video credit spent here.
- [ ] No video frame generated until all 8 keyframes are QC-passed and the animatic is approved.
- [ ] After gate opens: generate one I2V clip at a time (4-6s), expect ~10:1 reject-to-keep ratio for hero shots, cherry-pick temporally coherent takes.
- [ ] `_ANCHOR` suffix marks the single approved keep take per shot; all other takes are `_REF` or discarded.

---

## What Happens After the Gate Opens

1. Take each approved 2K still (registered as Soul ID / Element) as input to Higgsfield I2V.
2. Apply motion directives from `production/05_Video_Motion_Notes/`.
3. Generate one 4-6s clip at a time.
4. Compare each clip to its animatic counterpart.
5. Only keep clips that match the still's look and motion intent.

---

**Remember:** The animatic is the gate. Approve it on stills and sound alone. Spend video credits only after.

*File: production/05_Video_Motion_Notes/credit_gate_reminder.md — Do not edit research/, BLUEPRINT.md, or production/credit_gate.md files.*
