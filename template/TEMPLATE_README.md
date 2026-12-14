# Template — Reusable AI Video Production System

**Ideology:** Stills-first, low-credit, character consistency, style lock, camera grammar, animatic validation, sound = 50%  
**Platform target:** Higgsfield AI (Soul Cinema / Cinema Studio)  
**Scope:** Copy this template folder into a new project, fill in your variables, run the pipeline dry-run, then execute on Higgsfield.

This template is distilled from cross-analysis of five AI video production projects — benhamin-f2f6b3e0, anime-production, decretum, little-boy-film, and seven-days — all built on the "Little Boy" production ideology.

---

## What this template does

You give an AI agent your initial story prompt (characters, setting, time period, mood, visual references). The agent:

1. Asks follow-up questions from the questionnaire
2. Instantiates template variables from your answers
3. Generates a director's plan — shot-by-shot blueprint with camera angles, durations, motion directives, prompts, and a credit budget
4. Applies credit gate discipline
5. Outputs a finished reusable template you can hand to any agent with a new story

---

## Core Ideology

| Principle | What it means |
|-----------|---------------|
| **Stills-first** | Generate and lock 2D still images BEFORE any video. Zero video credits until visuals are approved. |
| **Low-credit** | Spend video I2V credits only after a free animatic proves the film works. One clip at a time. |
| **Character consistency** | Lock each character as a reusable "Soul ID / Element" so the same face, material, and expression appear in every shot. |
| **Style lock** | One visual style (e.g. 1950s Kodachrome/Technicolor, pastel palette) applied to every frame — no drift. |
| **Camera grammar** | Defined focal lengths per shot type (wide/medium/close-up); slow push-ins, static tripods, minimal motion. |
| **Animatic validation** | Build a free 2D animatic (CapCut/Resolve) from locked stills + sound before spending a video credit. |
| **Sound = 50%** | Sound carries half the emotional tension. Design it in parallel with visuals. |

**Core rule:** Generate stills first. Lock them. Composite storyboards. Validate with a free animatic. Only then spend video credits.

---

## Folder Structure Overview

```
template/
├── TEMPLATE_README.md          # this file — full documentation
├── director_plan_output.md     # example: fully instantiated director's plan (Little Boy)
├── variables.schema.json       # JSON schema validating user-provided variables
├── prompts/                    # Jinja2 prompt template library
│   ├── character_portrait.j2
│   ├── environment_establishing.j2
│   ├── prop_closeup.j2
│   ├── style_frame.j2
│   ├── i2v_shot.j2
│   ├── prompts.yaml            # template registry + constants block
│   └── rendered_shots.yaml     # example: fully rendered shots
├── questionnaire/              # Step 2 — follow-up questions + prompt parser
│   ├── followup_questions.md
│   └── initial_prompt_parser.md
├── agent/                      # cross-category prompt analyzer agent
│   └── cross_category_analyzer.md
└── scaffolds/                  # COPY this to start a new project
    ├── 01_Characters/          # character_bible.yaml, character_consistency_rules.md, character_reference_sheets.md, soul_id_mapping.md
    ├── 02_Environments/        # environment_anchors.yaml, anchor_qc_gate.md
    ├── 03_Props/               # prop_anchors.yaml, anchor_registration_plan.md
    ├── 04_Storyboard_Keyframes/# shot_bible.yaml, shot_bible.schema.json, storyboard_composites.yaml, animatic_instructions.md
    ├── 05_Video_Motion_Notes/  # motion_directives.yaml, sound_cue_sheet.md, credit_gate_reminder.md
    ├── production/             # asset_registry.json, shot_status.csv, qc_checklist.md, credit_gate.md
    └── pipeline/               # pyproject.toml, config/, src/, scripts/, assemble_edit.py
```

**Rule:** `scaffolds/` is the only part you copy into a new project. Everything under `template/` other than `scaffolds/` is reference/documentation and stays here.

---

## How to Use (5 Steps)

### Step 1 — Copy scaffolds/ to a new project

```bash
cp -r template/scaffolds/ my-film/
```

Treat `template/` as the master template. Do not modify it. Work inside your copied project folder.

### Step 2 — Answer the questionnaire

Open `my-film/questionnaire/followup_questions.md` and answer every section. Each answer becomes a template variable.

### Step 3 — Instantiate templates with your variables

Replace every `{{variable_name}}` in the template files under `scaffolds/` with your answered values. See `director_plan_output.md` for a fully instantiated example director's plan.

### Step 4 — Run the pipeline (dry-run first)

```bash
python scaffolds/pipeline/scripts/generate_i2v_runner.py --dry-run
```

Review the planned jobs. Confirm every shot references a locked Soul ID / Element and passes the credit gate. Then run for real, one shot at a time:

```bash
python scaffolds/pipeline/scripts/generate_i2v_runner.py --no-dry-run --shot SH_001
```

The runner enforces the credit gate: only `qc_passed=true && approved_for_video=true` shots are processed.

### Step 5 — Execute on Higgsfield platform

Upload locked stills as Soul IDs / Elements in Higgsfield Cinema Studio. Apply the style reference to all generations. Use I2V (image-to-video), never T2V, for recurring characters. Generate 4–6s clips, cut on action, cross-dissolve between takes. Layer sound per your sound cue sheet. Assemble and export the final master.

---

## Variable Substitution Guide

Templates use `{{variable_name}}` placeholders. Replace each with your value; do not keep the braces.

| Placeholder | Replace with | Example (Little Boy) |
|-------------|--------------|----------------------|
| {{project_name}} | Project slug / title | little-boy |
| {{setting}} | Primary setting | Army-built desert town, Nevada |
| {{era}} | Year / period | 1955 |
| {{aesthetic}} | Film stock + look | 1950s Kodachrome, Technicolor, pastel desert |
| {{target_runtime}} | Target length | 36–40s |
| {{shot_id}} | Shot identifier | SH_001 |
| {{scene}} | Scene name | Establishing / Porch / Dinner |
| {{shot_type}} | WS / MS / ECU / CU | Wide shot |
| {{focal_length}} | Lens focal length | 24mm |
| {{aperture}} | f-stop | f/8 |
| {{camera_move}} | Camera move | Slow push-in / static tripod |
| {{subject_motion}} | Character motion | Subtle wind in hair/clothes |
| {{duration_s}} | Clip duration seconds | 6 |
| {{lighting}} | Lighting setup | Harsh midday sun |
| {{mood}} | Emotional tone | Dread beneath cheerfulness |
| {{composited_elements}} | Elements composited in | ENV_001 Desert Town + CHAR_001 |
| {{style_frame_ref}} | Linked style frame | SF-02 Town Establishing |
| {{negative_prompt}} | Things to exclude | modern clothing, flat screens |
| {{status}} | Shot status | storyboarded / approved_for_video |
| {{soul_id}} | Registered Element ID | CHAR_001_LittleBoy |
| {{style_reference}} | Style reference image | kodachrome_technicolor_1955.png |
| {{motion_strength}} | Motion strength 0.0-1.0 | 0.4 |
| {{reference_image}} | Anchor still / Soul ID | ENV_001 Desert Town anchor |
| {{credit_tier}} | Credit tier | Low / Med / High |

**Naming convention:** Shot IDs `SH_001`…`SH_NN`; character `CHAR_###`; environment `ENV_###`; prop `PROP_###`; style frame `SF_###`.

---

## Credit Gate Explanation (the 3-Gate Rule)

The credit gate is the core low-credit discipline. **Do not spend a single Higgsfield video I2V credit until all three gates pass:**

| Gate | Condition | How to verify |
|------|-----------|---------------|
| (a) | All MVP stills pass 2D QC | `qc_checklist.md` — all YES-blockers resolved at 100% zoom |
| (b) | All storyboard keyframes QC-passed + exported as PNG | storyboard composites status = `locked` |
| (c) | Free animatic approved (~target runtime, pacing, sound, visual DNA) | animatic gate checklist in CapCut / DaVinci Resolve |

Once gates (a)–(c) pass, set `approved_for_video=true` and `qc_passed=true` per shot, then run the I2V runner. One clip at a time.

*(A fourth readiness checkpoint — (d) each approved still upscaled to 2K and registered as a Soul ID / Element — is shown in the director plan checklist.)*

**Credit budget:**
- Stills + QC + animatic: Low to ~$0
- Video I2V clips: High cost (per clip, only after the gate opens)

**Enforcement:** Stills + QC + animatic are zero-to-low cost. Video I2V is high cost — one clip at a time, only after approval. Expect roughly a 10:1 reject-to-keep ratio for hero shots.

---

## Cross-Category Analyzer Agent

The `agent/cross_category_analyzer.md` is a reusable agent that analyzes same-category prompts (character_portrait.j2, i2v_shot.j2, character_bible.yaml, sound_cue_sheet.md, etc.) across multiple projects, diffs them, and surfaces the canonical template variable superset plus inconsistencies. Run it whenever you add a new project folder to keep the template canonical.

---

## Example: How Little Boy Maps to This Template

| Template concept | Little Boy instantiation |
|------------------|--------------------------|
| {{project_name}} | little-boy |
| {{setting}} | Army-built desert town, Nevada, 1955 |
| {{era}} | 1955 |
| {{aesthetic}} | 1950s Kodachrome / Technicolor, pastel desert palette, waxy plastic skin |
| {{target_runtime}} | ~36–40s (8-keyframe animatic; 12-shot shot bible) |
| {{hero_character}} | The Little Boy — plastic skin, painted smile |
| {{sound_share}} | 50% — desert wind, Civil Defense siren, radio hum, countdown beep |

**See `director_plan_output.md` for the fully instantiated director's plan.**

---

*End of template documentation.*