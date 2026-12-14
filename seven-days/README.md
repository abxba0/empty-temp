# Seven Days — AI Video Production (Higgsfield AI)

**Project:** Seven Days — [LOCATION, YEAR], army-built desert town, smiling plastic families, "tomorrow is the big day."  
**Creator:** @fotachu  
**Platform:** Higgsfield.ai — https://higgsfield.ai/@fotachu/projects/seven-days  
**Reference film:** "Seven Days" (adapted from the Little Boy ideology)  
**Branch:** kilo/snappy-acorn-oyu  
**Target runtime:** ~36–40 s (8-keyframe animatic); 12-shot shot bible  
**Credit discipline:** Stills-first, zero video I2V credits until the credit gate opens.

---

## Overview

Seven Days is an AI short film produced entirely on Higgsfield AI using a stills-first, low-credit pipeline. The concept adapts the "Little Boy" production methodology: an army-built town filled with smiling plastic families where cheerfulness masks dread, and "tomorrow is the big day" is both a countdown and a double meaning.

The setting ([LOCATION, YEAR]) is a placeholder — fill in the location and year before locking any assets.

## Repository layout

```
/workspace/app/seven-days/
├── BLUEPRINT.md             <- master plan (Phases 1-4)
├── README.md                <- this file (project overview)
├── PRODUCTION_RUNBOOK.md    <- production runbook
├── research/                <- film analysis, Higgsfield guide, autopsies, roadmap
│   ├── film_analysis.md
│   ├── higgsfield_guide.md
│   ├── phase1_autopsy.md
│   └── phase4_roadmap.md
├── production/
│   ├── PROJECT_INDEX.md     <- master index + asset mapping
│   ├── asset_registry.json  <- 31 assets (CHAR/ENV/PROP/SF), draft status
│   ├── shot_status.csv      <- 12 shots, all storyboarded / not approved
│   ├── qc_checklist.md      <- 8 QC rules (YES/MEDIUM/NO blockers)
│   └── credit_gate.md       <- 3-gate credit discipline + budget
│   ├── 01_Characters/       <- locked character Soul IDs / Elements
│   ├── 02_Environments/     <- locked environment style frames
│   ├── 03_Props/            <- locked prop close-ups
│   ├── 04_Storyboard_Keyframes/ <- composite 6-8 frame visual storyboard
│   └── 05_Video_Motion_Notes/ <- text motion directives for I2V
│       └── pipeline/        <- Python production tooling
│           ├── pyproject.toml
│           ├── .gitignore
│           ├── README.md
│           ├── config/ (pipeline.yaml, i2v_batch_config.yaml, prompts/)
│           ├── src/little_boy_pipeline/ (Python tooling package)
│           ├── scripts/generate_i2v_runner.py
│           ├── assemble_edit.py, color_grade_notes.md, sound_mix_cues.md,
│           │   edit_workflow.md, i2v_job_tracker.md
└── assets/                  <- collected prompt sources (characters, environments,
    │   props_objects, style_frames, video_clips)      <- placeholder prompts only
```

## How to use

1. Read `BLUEPRINT.md` for the 4-phase plan and next actions.
2. Start with `research/phase1_autopsy.md` to understand why the plastic-family / desert-town idea works for AI video.
3. Generate MVP stills per `production/credit_gate.md` (still-first, no video credits yet).
4. Build the free animatic per `production/04_Storyboard_Keyframes/animatic_instructions.md`.
5. Only after the animatic gate opens, run the I2V runner:
   ```
   cd seven-days/production/pipeline
   pip install -e .
   python scripts/generate_i2v_runner.py --dry-run
   ```

## Credit discipline

Stills are cheap; video is expensive. Do not spend a single Higgsfield video I2V credit until all three credit gates pass (QC → animatic → Soul ID / Element registration). See `production/credit_gate.md`.
