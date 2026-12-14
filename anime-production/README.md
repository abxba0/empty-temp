# Anime Production — AI Video Production (Higgsfield AI)

**Project:** Anime Production — [LOCATION], [YEAR] — [GENERIC SETTING PLACEHOLDER — fill in before production.]  
**Project page:** https://higgsfield.ai/@mixingburrito1329/projects/anime-production  
**Platform:** Higgsfield.ai (Soul Cinema / Cinema Studio)  
**Branch:** `kilo/snappy-acorn-oyu`  
**Strategy:** Stills-first, low-credit. Zero video I2V credits until the credit gate opens.

## Overview

This workspace replicates the source project's production structure for the **Anime Production** project by @mixingburrito1329 on Higgsfield AI. It is a stills-first, low-credit AI filmmaking scaffold: all locked still assets and storyboards are built **before** any video is generated.

## Repository layout

```
/workspace/app/anime-production/
├── BLUEPRINT.md            <- project blueprint / creative autopsy
├── README.md               <- this file
├── PRODUCTION_RUNBOOK.md   <- execution runbook + credit discipline
├── research/               <- film analysis, Higgsfield guide, autopsies, roadmap
│   ├── film_analysis.md
│   ├── higgsfield_guide.md
│   ├── phase1_autopsy.md
│   └── phase4_roadmap.md
├── assets/                 <- collected prompt sources (mapped read-only into production/)
│   ├── characters/
│   ├── environments/
│   ├── props_objects/
│   ├── style_frames/
│   └── video_clips/
└── production/             <- production workspace (stills-first, video last)
    ├── PROJECT_INDEX.md
    ├── asset_registry.json
    ├── credit_gate.md
    ├── qc_checklist.md
    ├── shot_status.csv
    ├── 01_Characters/
    ├── 02_Environments/
    ├── 03_Props/
    ├── 04_Storyboard_Keyframes/
    ├── 05_Video_Motion_Notes/
    └── pipeline/           <- Python production tooling
        ├── pyproject.toml
        ├── src/anime_production_pipeline/
        ├── config/
        ├── scripts/
        ├── assemble_edit.py
        ├── color_grade_notes.md
        ├── sound_mix_cues.md
        ├── edit_workflow.md
        └── i2v_job_tracker.md
```

## Credit gate (read before generating any video)

Do not spend a single Higgsfield video I2V credit until all gates pass:
1. All MVP stills pass 2D QC (`production/qc_checklist.md`).
2. All storyboard keyframes QC-passed and exported as PNG.
3. Free animatic approved (~36–40s).
4. Each approved still upscaled to 2K and registered as a Soul ID / Element.

See `production/credit_gate.md` and `production/05_Video_Motion_Notes/credit_gate_reminder.md`.

## Pipeline tooling

Python tooling lives under `production/pipeline/`. Install once:

```bash
cd production/pipeline
pip install -e .
```

The Higgsfield client (`src/anime_production_pipeline/higgsfield.py`) is a stub until an SDK/REST contract is confirmed. Run the I2V runner in dry-run (default):

```bash
python scripts/generate_i2v_runner.py --dry-run
```

## Setting placeholder

`[LOCATION], [YEAR]` appears throughout this project where the source setting appeared. Replace it with your actual setting before generating assets.
