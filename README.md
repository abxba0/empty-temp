# AI Video Production Pipeline

A reusable AI video production template system adapted from the "Little Boy" ideology: an army-built desert town in Nevada, 1955, populated by smiling plastic families under the promise "tomorrow is the big day." The system is built for stills-first, low-credit production — character consistency, style lock, camera grammar, animatic validation, and sound treated as 50% of the emotional weight.

**Platform target:** Higgsfield AI (Soul Cinema / Cinema Studio)

## Core Ideology

- **Stills-first:** Generate and lock still images (Soul IDs / Elements) before any video generation. Zero video credits in the asset-locking and storyboard phases.
- **Low-credit:** Spend video I2V credits only after the credit gate opens (3-gate rule below). One 4–6s clip at a time.
- **Character consistency:** Lock recurring characters as Soul IDs / Elements; reuse across shots so faces, materials, and expressions never drift.
- **Style lock:** One style reference + era palette applied to every generation; no re-generation of hero shots after style lock.
- **Camera grammar:** Defined focal lengths for wide / medium / close-up; slow push-ins, static tripod, minimal motion.
- **Animatic validation:** Build a free 2D animatic from locked keyframes + sound before spending a video credit.
- **Sound = 50%:** Sound carries half the emotional tension; design sound in parallel with visuals.

**Core rule:** Generate stills first. Lock them as Soul IDs / Elements. Composite storyboards. Validate with a free animatic. Only then spend video credits.

## Repository Layout

| Path | Contents | Status |
|------|----------|--------|
| `template/` | REUSABLE template system for any story: scaffolds to copy, questionnaires, prompts, director plan example, cross-category analyzer agent | Editable / copy-and-use |
| `little-boy-film/` | Existing blueprint and research documentation: assets, production pipeline, research notes | Reference only — untouched |
| `benhamin-f2f6b3e0/` | Researched project folder (Nevada 1955, concrete) | Reference only — untouched |
| `anime-production/` | Researched project folder ([LOCATION]/[YEAR] placeholders) | Reference only — untouched |
| `decretum/` | Researched project folder ([PLACE]/[YEAR] placeholders) | Reference only — untouched |
| `seven-days/` | Researched project folder (placeholder-only scaffolds) | Reference only — untouched |
| Repository root | 2 files (`README.md`, `AGENT.md`) | — |

## File Counts

| Location | Files |
|----------|-------|
| `template/` | 53 files (prompts, questionnaire, scaffolds, agent, docs) |
| `little-boy-film/` | 95 files (assets, production, research) |
| `benhamin-f2f6b3e0/` | 64 files |
| `anime-production/` | 64 files |
| `decretum/` | 55 files |
| `seven-days/` | 70 files |
| Repository root | 2 files (`README.md`, `AGENT.md`) |
| **Total** | **399 files** |

## Key Directories

`template/` (template system — copy `scaffolds/` to start a new project)
- `TEMPLATE_README.md` — full template documentation (5 steps)
- `director_plan_output.md` — example fully instantiated director's plan (Little Boy)
- `variables.schema.json` — JSON schema validating user-provided variables
- `prompts/` — Jinja2 template library (`character_portrait.j2`, `environment_establishing.j2`, `prop_closeup.j2`, `style_frame.j2`, `i2v_shot.j2`, `prompts.yaml`, `rendered_shots.yaml`)
- `questionnaire/` — `initial_prompt_parser.md`, `followup_questions.md`
- `agent/cross_category_analyzer.md` — same-category prompt diff agent across projects
- `scaffolds/` — `01_Characters`, `02_Environments`, `03_Props`, `04_Storyboard_Keyframes`, `05_Video_Motion_Notes`, `production`, `pipeline`

`little-boy-film/` (reference — do not modify)
- `assets/characters`, `assets/environments`, `assets/props_objects`, `assets/style_frames`, `assets/video_clips`
- `production/01_Characters` … `production/05_Video_Motion_Notes`, `production/pipeline`
- `research/`

## Quick Start

### 1. Copy the scaffolds folder

Copy `scaffolds/` into a new project directory. Treat `template/` as the master template; do not modify it.

```bash
cp -r template/scaffolds/ my-film/
```

### 2. Answer the questionnaire

Open `my-film/questionnaire/followup_questions.md` and answer every prompt (7 sections). Each answer becomes a template variable used in Step 3.

### 3. Instantiate templates with your variables

Replace every `{{variable_name}}` in the template files under `scaffolds/` — `scaffolds/04_Storyboard_Keyframes/shot_bible.yaml`, `scaffolds/05_Video_Motion_Notes/motion_directives.yaml`, `scaffolds/05_Video_Motion_Notes/sound_cue_sheet.md` — with your answered values. See `template/director_plan_output.md` for a fully instantiated example director's plan (Little Boy). The result is your project's locked creative + bible document.

### 4. Dry-run the pipeline

From your project folder:

```bash
python scaffolds/pipeline/scripts/generate_i2v_runner.py --dry-run   # plan only; no API calls, no credits spent
```

Review the planned jobs. Confirm every shot references a locked Soul ID / Element and passes the credit gate. Then run for real, one shot at a time:

```bash
python scaffolds/pipeline/scripts/generate_i2v_runner.py --no-dry-run --shot SH_001
```

The runner enforces the credit gate: only `qc_passed=true && approved_for_video=true` shots are processed.

### 5. Execute on Higgsfield

Upload locked stills as Soul IDs / Elements in Higgsfield Cinema Studio. Apply the style reference (Kodachrome/Technicolor + era palette) to all generations. Use I2V (image-to-video), never T2V, for recurring characters. Generate 4–6s clips, cut on action, cross-dissolve between takes. Layer sound per your sound cue sheet. Assemble and export the final master.

## Credit Gate (3-Gate Rule)

No Higgsfield video I2V credit is spent until all three gates pass:

| Gate | Condition |
|------|-----------|
| 1 | MVP stills pass 2D QC (`qc_checklist.md` — all YES-blockers resolved) |
| 2 | Storyboard keyframes QC-passed and exported as PNG (status = `locked`) |
| 3 | Free animatic approved (~target runtime, pacing, sound, visual DNA) |

Once gates 1–3 pass, register each approved still as a Soul ID / Element, set `approved_for_video=true` and `qc_passed=true` per shot, then run the I2V runner — one clip at a time. Expect roughly a 10:1 reject-to-keep ratio on hero shots.

## Rules

- `little-boy-film/` is reference only. Do not edit, move, or delete anything under it.
- `template/` is the master template. Do not edit it directly; copy `template/scaffolds/` into your new project and work there.
