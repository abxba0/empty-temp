# Decretum — AI Filmmaking Project (Stills-First, Low-Credit)

**Reference Film:** "Decretum" by @afifistudio on Higgsfield.ai  
**Project URL:** https://higgsfield.ai/@afifistudio/projects/decretum  
**Setting:** [PLACE], [YEAR] — to be filled in  
**Platform:** Higgsfield AI — Soul Cinema / Cinema Studio  
**Strategy:** Stills-first, zero video credits until all locked assets approved

---

## Executive Summary

This project adapts the "Little Boy" AI filmmaking methodology to "Decretum": an atomic-age retro sci-fi short set in an army-built [PLACE] desert town filled with smiling plastic families, where "tomorrow is the big day." The core idea is to turn AI limitations into artistic choices — waxy plastic skin hides morphing, period costumes hide anatomy errors, simple [PLACE] desert backgrounds reduce complexity, and stillness reads as intentional uncanny valley. The emotional hook — "tomorrow is the big day" (dread beneath cheerfulness, "Decretum" as title and edict) — is carried equally by visuals and sound.

**Core rule:** Generate stills first. Lock them as Soul IDs / Elements. Composite storyboards. Validate with a free animatic. Only then spend video credits.

---

## Repository Layout

```
decretum/
├── BLUEPRINT.md              <- project blueprint (existing, adapted)
├── README.md                 <- this file
├── PRODUCTION_RUNBOOK.md     <- production runbook (existing, adapted)
├── assets/                   <- collected prompt sources (Phase 1 collection)
│   ├── characters/
│   ├── environments/
│   ├── props_objects/
│   ├── style_frames/
│   └── video_clips/
├── production/
│   ├── PROJECT_INDEX.md      <- master index + asset mapping
│   ├── asset_registry.json   <- 31 assets (CHAR/ENV/PROP/SF), draft status
│   ├── shot_status.csv       <- 12 shots, storyboarded / not approved
│   ├── qc_checklist.md       <- 8 QC rules (YES/MEDIUM/NO blockers)
│   ├── credit_gate.md        <- 3-gate credit discipline + budget
│   ├── 01_Characters/        <- locked character Soul IDs / Elements
│   ├── 02_Environments/      <- locked environment establishing shots
│   ├── 03_Props/             <- locked prop close-ups
│   ├── 04_Storyboard_Keyframes/ <- composite 8-frame visual storyboard
│   ├── 05_Video_Motion_Notes/ <- text motion directives for I2V
│   └── pipeline/             <- Python production tooling
│       ├── pyproject.toml
│       ├── .gitignore
│       ├── README.md
│       ├── config/
│       ├── src/decretum_pipeline/
│       ├── scripts/generate_i2v_runner.py
│       ├── assemble_edit.py
│       ├── color_grade_notes.md
│       ├── sound_mix_cues.md
│       ├── edit_workflow.md
│       └── i2v_job_tracker.md
└── research/                 <- film analysis, Higgsfield guide, phase docs
    ├── film_analysis.md
    ├── higgsfield_guide.md
    ├── phase1_autopsy.md
    └── phase4_roadmap.md
```

Each production folder has a `README.md` with naming conventions and credit strategy. Prompt files from `assets/` are mapped into their production folders via `production/PROJECT_INDEX.md`.

---

## Pipeline Rule (Stills-First, Low-Credit)

Build all locked still assets and storyboards **before** generating any video. Stills are cheap; video is expensive. `05_Video_Motion_Notes/` is intentionally the last folder touched.

---

## Credit Gate (read before generating any video)

Do not spend a single Higgsfield video I2V credit until the credit gate opens:
1. All MVP stills pass 2D QC (`production/qc_checklist.md`).
2. The free 2D animatic (~36–40s) is approved (`production/04_Storyboard_Keyframes/animatic_instructions.md`).
3. Each approved still is upscaled to 2K and registered as a Higgsfield Soul ID / Element.

See `production/credit_gate.md` and `production/05_Video_Motion_Notes/credit_gate_reminder.md`.

---

## Next Immediate Actions

1. Generate the protagonist (Decretum / CHAR_001) at 1K draft — validate plastic skin / painted smile first (BLUEPRINT.md Next Actions Step 1).
2. Generate remaining MVP stills (Plastic Family Dinner, [PLACE] Desert Town Establishing, "Big Day" Countdown Object).
3. Run 2D QC on all 4; inpaint blockers; upscale to 2K; register as Soul IDs.
4. Generate remaining environments + props; QC; register.
5. Composite 8 storyboard keyframes; export PNG.
6. Build free animatic in CapCut / DaVinci Resolve with sound; approve.
7. Open credit gate → run I2V runner one shot at a time → edit → final master.
