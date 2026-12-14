# Anime Production — AI Video Production Runbook (Higgsfield AI)

**Project:** Anime Production — [LOCATION], [YEAR], [generic setting placeholder], smiling plastic families, "[placeholder hook]."
**Platform:** Higgsfield.ai (Soul Cinema / Cinema Studio)
**Branch:** `kilo/snappy-acorn-oyu`
**Target runtime:** ~36–40 s (8-keyframe animatic); 12-shot shot bible
**Credit discipline:** Stills-first, zero video I2V credits until the credit gate opens.

---

## Repository layout (new tooling only; blueprint/research untouched)

```
/workspace/app/anime-production/
├── PRODUCTION_RUNBOOK.md          <- this file
├── BLUEPRINT.md                   <- existing (untouched)
├── README.md                      <- project overview
├── research/                      <- existing (untouched)
│   ├── film_analysis.md           <- 12-shot table, style frames, consistency rules
│   ├── higgsfield_guide.md        <- platform workflow + 6-phase pipeline
│   ├── phase1_autopsy.md          <- 4-pillar creative autopsy
│   └── phase4_roadmap.md          <- MVP stills, QC rules, animatic, credit budget
├── production/
│   ├── PROJECT_INDEX.md           <- existing (untouched)
│   ├── asset_registry.json        <- NEW: 31 assets (CHAR/ENV/PROP/SF), draft status
│   ├── shot_status.csv            <- NEW: 12 shots, all storyboarded / not approved
│   ├── qc_checklist.md            <- NEW: 8 QC rules (YES/MEDIUM/NO blockers)
│   └── credit_gate.md             <- NEW: 3-gate credit discipline + budget
│
│   ├── 01_Characters/             <- existing README/CHARACTER_MAPPING + NEW:
│   │   ├── character_bible.yaml          <- 10 chars, 6 consistency rules
│   │   ├── character_reference_sheets.md
│   │   ├── soul_id_mapping.md            <- pending registration
│   │   └── character_consistency_rules.md
│   │
│   ├── 02_Environments/           <- existing README/ENVIRONMENT_MAPPING + NEW:
│   │   ├── environment_anchors.yaml      <- 6 envs
│   │   └── anchor_qc_gate.md
│   │
│   ├── 03_Props/                  <- existing README/PROP_MAPPING + NEW:
│   │   ├── prop_anchors.yaml             <- 5 props
│   │   └── anchor_registration_plan.md
│   │
│   ├── 04_Storyboard_Keyframes/   <- existing README/STORYBOARD_MAPPING/storyboard_matrix + NEW:
│   │   ├── shot_bible.yaml               <- 12 shots (schema-validated)
│   │   ├── shot_bible.schema.json
│   │   ├── shot_bible_update.md          <- KF→SH mapping
│   │   ├── storyboard_composites.yaml    <- 8 keyframes, zero-video-credit
│   │   └── animatic_instructions.md      <- CapCut/Resolve, 36s target
│   │
│   └── 05_Video_Motion_Notes/     <- existing README/VIDEO_MAPPING + NEW:
│       ├── motion_directives.yaml        <- 12 shots, all pending
│       ├── sound_cue_sheet.md            <- 18 cues SC-01…SC-18
│       └── credit_gate_reminder.md
│
│   └── pipeline/                  <- NEW: Python production tooling
│       ├── pyproject.toml
│       ├── .gitignore
│       ├── README.md
│       ├── config/
│       │   ├── pipeline.yaml
│       │   ├── i2v_batch_config.yaml
│       │   └── prompts/
│       │       ├── prompts.yaml
│       │       ├── prompts.py
│       │       ├── character_portrait.j2
│       │       ├── environment_establishing.j2
│       │       ├── prop_closeup.j2
│       │       ├── style_frame.j2
│       │       ├── i2v_shot.j2
│       │       └── rendered_shots.yaml   <- 12 pre-rendered I2V prompts
│       ├── src/anime_production_pipeline/
│       │   ├── __init__.py
│       │   ├── config.py
│       │   ├── models.py
│       │   ├── registry.py
│       │   ├── prompts.py
│       │   ├── higgsfield.py      <- stub (NotImplementedError until SDK confirmed)
│       │   └── editor.py          <- stub
│       ├── scripts/
│       │   └── generate_i2v_runner.py   <- credit-gated I2V CLI
│       ├── assemble_edit.py               <- editing assembly CLI
│       ├── color_grade_notes.md
│       ├── sound_mix_cues.md
│       ├── edit_workflow.md
│       ├── i2v_job_tracker.md
│       └── tests/
```

---

## Credit gate (read before generating any video)

The credit gate is the core low-credit discipline. **Do not spend a single Higgsfield video I2V credit until all conditions are met:**

| Gate | Condition | How to verify |
|------|-----------|---------------|
| (a) | All MVP stills pass QC | `qc_checklist.md` — QC-01…QC-08; all YES-blockers resolved |
| (b) | All 8 storyboard keyframes QC-passed + exported as PNG | `storyboard_composites.yaml` status = `locked` |
| (c) | Free animatic approved (~36–40s, pacing, sound, visual DNA) | `animatic_instructions.md` gate checklist |
| (d) | Each approved still upscaled to 2K + registered as Soul ID / Element | `soul_id_mapping.md`, `asset_registry.json` soul_id filled |

Once gates pass: set `approved_for_video=true` and `qc_passed=true` in `shot_status.csv`, then run the I2V runner. One clip at a time. ~10:1 reject:keep for hero shots.

**Credit budget (from phase4_roadmap.md):**
- Stills + QC + animatic: Low to ~$0
- Video I2V clips: High (per clip, only after gate opens)

---

## Execution order (run these steps in sequence)

### Step 1 — Generate MVP stills (Wave 1 output)
Generate the 4 MVP anchor stills at 1K draft (zero video credits):
1. CHAR_001 Anime Production — ECU portrait, 85mm f/2.8, harsh golden hour
2. Plastic Family Dinner (CHAR_002–004 + ENV_002) — MS, 35mm f/5.6
3. ENV_001 [Setting] Town Establishing — WS, 24mm f/8
4. PROP_001 Countdown Object — ECU macro, 100mm f/11

Use templates in `production/pipeline/config/prompts/` (`character_portrait.j2`, `environment_establishing.j2`, `prop_closeup.j2`) rendered with defaults from `prompts.yaml`.

### Step 2 — 2D QC (QC gate part a)
Inspect each MVP still at 100% zoom per `qc_checklist.md`. Fix blockers via inpainting in Higgsfield Cinema Studio Image Mode (or external editor) before upscaling. Mark `draft_qc_passed` in `asset_registry.json`.

### Step 3 — Remaining anchors (Wave 2 output)
Generate remaining 3 MVP stills + all environments (ENV_002–006) and props (PROP_002–005) at 1K draft. QC each. Upscale approved hero stills to 2K.

### Step 4 — Register as Soul IDs / Elements (QC gate part d)
Register each approved 2K still as a Higgsfield Soul ID / Element in Cinema Studio. Naming: `{ELEMENT_ID}_{Name}` (e.g. `ENV_001_[Setting]Town`). Fill `soul_id` in `asset_registry.json` and `reference_image_id` in `shot_bible.yaml` / `motion_directives.yaml`.

### Step 5 — Composite storyboard keyframes (Wave 3 output)
Composite the 8 keyframes in Higgsfield Image Mode per `storyboard_composites.yaml`. Set focal length/aperture/blocking per frame. Lock Kodachrome/Technicolor style reference + [YEAR] palette. Export PNG keyframes. Zero video credits.

### Step 6 — Build free animatic (QC gate part c)
Build the 2D animatic in CapCut or DaVinci Resolve per `animatic_instructions.md`:
- Import 8 PNG keyframes in storyboard order
- Durations: 6/4/5/4/5/4/5/3 s (total 36s, target 36–40s)
- Ken Burns motion (slow push-ins 2–5%, pans, zooms, static tripod)
- Layer sound per `sound_cue_sheet.md` (18 cues: [setting] wind, siren, countdown beep, pre-flash silence, atomic rumble, theremin/music-box score)
- Test emotional arc: cheerfulness vs dread, countdown tension

If animatic fails → return to stills, adjust, re-export. Do NOT generate video until approved.

### Step 7 — Open the credit gate
Set `qc_passed=true` and `approved_for_video=true` in `shot_status.csv` for all 12 shots. Now video I2V credits may be spent.

### Step 8 — Generate video I2V clips (Wave 4 output)
Run the I2V generation runner:
```
cd anime-production/production/pipeline
pip install -e .          # once Python + deps available
python scripts/generate_i2v_runner.py --dry-run   # default: plan only
python scripts/generate_i2v_runner.py --no-dry-run --shot SH_001   # real, one shot at a time
```
- Credit gate enforced: only `qc_passed=true && approved_for_video=true` shots processed
- Dry-run default: prints planned jobs, no API calls, no CSV mutation
- Real mode: calls `HiggsfieldClient.generate_i2v()` (stub until SDK/REST contract confirmed)
- ~10 takes per shot, keep best (keep_ratio 0.1)
- Update `shot_status.csv`: `status → video_generated`, `clip_path`, `take_number`, `video_credits_spent`

### Step 9 — Edit + sound mix (Wave 5 output)
After clips generated:
```
python assemble_edit.py --dry-run      # plan only
python assemble_edit.py --execute      # render final master
```
- Assembles SH_001→SH_012 with cross-dissolves (0.5s) to hide morphing
- Applies Kodachrome/Technicolor color grade (`color_grade_notes.md`), film grain, gate weave, chromatic aberration
- Inserts `ANIME PRODUCTION` title + `[PLACEHOLDER HOOK]` countdown graphics
- Layers sound per `sound_mix_cues.md` / `sound_cue_sheet.md` (4 layers, 18 cues)
- Optional caption burn-in via faster-whisper
- Output: `data/exports/final_master.mp4`
- Update `shot_status.csv`: `status → edited`, `final_master_path`

---

## Higgsfield platform specifics (from higgsfield_guide.md)

- **I2V is the core workflow:** generate perfect style frames first, then animate those exact frames. Never use T2V for recurring characters.
- **Character persistence:** upload character reference sheets (front, 3/4, profile, expression, full body) per `character_reference_sheets.md`; reuse as Soul IDs across shots.
- **Style references:** apply Kodachrome/Technicolor + pastel [setting] palette as a style-reference image to all generations.
- **Motion brush / camera controls:** paint regions (face: static, hair: upward drift, fabric: flutter) and set camera moves (dolly-in for tension, static tripod for plastic stillness).
- **Clip duration:** 4–6 s per generation; cut on action; cross-dissolves between takes.
- **Lip-sync:** generate voiceover separately (period announcer + cheerful plastic family tones), then lip-sync via Higgsfield audio-driven animation or post tool.
- **Audio:** [setting] wind, Civil Defense siren, 1950s radio hum, countdown beep, atomic rumble, theremin/music-box score.

---

## File status summary

| Category | Count | Status |
|----------|-------|--------|
| Characters | 10 | draft, soul_id pending |
| Environments | 6 | draft |
| Props | 5 | draft |
| Style frames | 10 | draft |
| Shots | 12 | storyboarded, not approved for video |
| Storyboard keyframes | 8 | composited, zero-video-credit |
| Motion directives | 12 | pending |
| Sound cues | 18 | documented |
| QC rules | 8 | documented |
| Credit gates | 3 | documented |

**No existing blueprint/research/prompt files were modified.** All new tooling is additive under `production/pipeline/` and the per-category `production/*/` folders.

---

## Next immediate actions

1. Generate CHAR_001 (Anime Production) at 1K draft — validate plastic skin / painted smile first (BLUEPRINT.md Next Actions Step 1).
2. If CHAR_001 passes, generate remaining 3 MVP stills (Family Dinner, [Setting] Town, Countdown Object).
3. Run 2D QC on all 4; inpaint blockers; upscale to 2K; register as Soul IDs.
4. Generate remaining environments + props; QC; register.
5. Composite 8 storyboard keyframes; export PNG.
6. Build free animatic in CapCut/Resolve; approve.
7. Open credit gate → run I2V runner one shot at a time → edit → final master.
