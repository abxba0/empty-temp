# LITTLE BOY — Reusable AI Video Template System

**Ideology:** Stills-first, low-credit, character consistency, style lock, camera grammar, animatic validation, sound = 50%  
**Platform target:** Higgsfield AI (Soul Cinema / Cinema Studio)  
**Scope:** Copy this template folder into a new project, fill in your variables, run the pipeline dry-run, then execute on Higgsfield.

---

## Purpose

This is a reusable template for constructing AI videos using the "Little Boy" production ideology. It is designed to keep video-credit spend near zero until every creative decision is locked in stills.

The "Little Boy" ideology (reverse-engineered from the reference film "Little Boy" on Higgsfield.ai):

- **Stills-first:** Generate and lock still images (Soul IDs / Elements) before any video generation. Zero video credits in the asset-locking and storyboard phases.
- **Low-credit:** Spend video I2V credits only after the credit gate opens (3-gate rule below). One 4–6s clip at a time. Expect roughly a 10:1 reject-to-keep ratio on hero shots.
- **Character consistency:** Lock recurring characters as Soul IDs / Elements; reuse across shots so faces, materials, and expressions never drift.
- **Style lock:** One Kodachrome/Technicolor style reference + era palette applied to every generation; no re-generation of hero shots after style lock.
- **Camera grammar:** Defined focal lengths for wide / medium / close-up; slow push-ins, static tripod, minimal motion.
- **Animatic validation:** Build a free 2D animatic (CapCut / DaVinci Resolve) from locked keyframes + sound before spending a video credit.
- **Sound = 50%:** Sound carries half the emotional tension (desert wind, siren, radio hum, countdown beep, atomic rumble, theremin/music-box score). Design sound in parallel with visuals.

**Core rule:** Generate stills first. Lock them as Soul IDs / Elements. Composite storyboards. Validate with a free animatic. Only then spend video credits.

---

## Folder Structure Overview

```
little-boy-film-templates/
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
│   └── rendered_shots.yaml     # 12 pre-rendered Little Boy shots
├── questionnaire/              # Step 2 — follow-up questions + prompt parser
│   ├── followup_questions.md   # 7 sections: Setting & Era, Characters, Style Bible, Runtime Target, Camera Grammar, Sound Mood, Credit Discipline
│   └── initial_prompt_parser.md # natural-language → template-variable mapping
└── scaffolds/                  # COPY this folder to start a new project
    ├── 01_Characters/          # character_bible.yaml, character_consistency_rules.md, character_reference_sheets.md, soul_id_mapping.md
    ├── 02_Environments/        # environment_anchors.yaml, anchor_qc_gate.md
    ├── 03_Props/               # prop_anchors.yaml, anchor_registration_plan.md
    ├── 04_Storyboard_Keyframes/# shot_bible.yaml, shot_bible.schema.json, storyboard_composites.yaml, animatic_instructions.md
    ├── 05_Video_Motion_Notes/  # motion_directives.yaml, sound_cue_sheet.md, credit_gate_reminder.md
    ├── production/             # asset_registry.json, shot_status.csv, qc_checklist.md, credit_gate.md
    └── pipeline/               # pyproject.toml, config/, src/, scripts/, assemble_edit.py
```

**Rule:** `scaffolds/` is the only part you copy into a new project. Everything under `little-boy-film-templates/` other than `scaffolds/` is reference/documentation and stays here.

---

## How to Use (5 Steps)

### Step 1 — Copy scaffolds/ to a new project

Copy the `scaffolds/` folder into your new project directory. Rename it to your project (e.g. `my-film/`). Do not modify files inside `little-boy-film-templates/`; treat them as the master template.

```
cp -r little-boy-film-templates/scaffolds/ my-film/
```

### Step 2 — Answer the questionnaire

Open `my-film/questionnaire/followup_questions.md` and answer every prompt (7 sections). Each answer becomes a variable used in Step 3. Example variables:

| Variable | Meaning | Little Boy example |
|----------|---------|-------------------|
| {{project_name}} | Short project slug | little-boy |
| {{setting}} | Primary location | Nevada desert town, 1955 |
| {{era}} | Time period | 1955 |
| {{aesthetic}} | Visual style / stock | 1950s Kodachrome, Technicolor, pastel desert |
| {{target_runtime}} | Finished film length | 36–40s |
| {{hero_character}} | Protagonist | The Little Boy (plastic family son) |
| {{consistency_rule}} | Material logic | Waxy plastic skin, permanent smile |
| {{sound_share}} | Sound's emotional weight | 50% |

### Step 3 — Instantiate templates with your variables

Replace every `{{variable_name}}` in the template files under `scaffolds/` — `scaffolds/04_Storyboard_Keyframes/shot_bible.yaml`, `scaffolds/05_Video_Motion_Notes/motion_directives.yaml`, `scaffolds/05_Video_Motion_Notes/sound_cue_sheet.md` — with your answered values. See the Variable Substitution Guide below. See `director_plan_output.md` for a fully instantiated example director's plan (Little Boy). The result is your project's locked creative + bible document.

### Step 4 — Run the pipeline (dry-run first)

From your project folder:

```
python scaffolds/pipeline/scripts/generate_i2v_runner.py --dry-run   # plan only; no API calls, no credits spent
```

Review the planned jobs. Confirm every shot references a locked Soul ID / Element and passes the credit gate. Then run for real, one shot at a time:

```
python scaffolds/pipeline/scripts/generate_i2v_runner.py --no-dry-run --shot SH_001
```

The runner enforces the credit gate: only `qc_passed=true && approved_for_video=true` shots are processed.

### Step 5 — Execute on Higgsfield platform

Upload locked stills as Soul IDs / Elements in Higgsfield Cinema Studio. Apply the style reference (Kodachrome/Technicolor + era palette) to all generations. Use I2V (image-to-video), never T2V, for recurring characters. Generate 4–6s clips, cut on action, cross-dissolve between takes. Layer sound per your sound cue sheet. Assemble and export the final master.

---

## Variable Substitution Guide

Templates use `{{variable_name}}` placeholders. Replace each with your value; do not keep the braces.

| Placeholder | Replace with | Example (Little Boy) |
|-------------|--------------|----------------------|
| {{project_name}} | Project slug / title | little-boy |
| {{setting}} | Primary setting | Army-built desert town, Nevada |
| {{era}} | Year / period | 1955 |
| {{aesthetic}} | Film stock + look | 1950s Kodachrome, Technicolor |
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
| {{negative_prompt}} | Things to exclude | modern clothing, flat screens, anime |
| {{status}} | Shot status | storyboarded / approved_for_video |
| {{soul_id}} | Registered Element ID | CHAR_001_LittleBoy |
| {{style_reference}} | Style reference image | kodachrome_technicolor_1955.png |

**Naming convention:** Shot IDs `SH_001`…`SH_NN`; character `CHAR_###`; environment `ENV_###`; prop `PROP_###`; style frame `SF-##`.

---

## Credit Gate Explanation (the 3-Gate Rule)

The credit gate is the core low-credit discipline. **Do not spend a single Higgsfield video I2V credit until all three gates pass:**

| Gate | Condition | How to verify |
|------|-----------|---------------|
| (a) | All MVP stills pass 2D QC | `qc_checklist.md` — all YES-blockers resolved at 100% zoom |
| (b) | All storyboard keyframes QC-passed + exported as PNG | storyboard composites status = `locked` |
| (c) | Free animatic approved (~target runtime, pacing, sound, visual DNA) | animatic gate checklist in CapCut / DaVinci Resolve |

Once gates (a)–(c) pass, set `approved_for_video=true` and `qc_passed=true` per shot, then run the I2V runner. One clip at a time.

*(A fourth readiness checkpoint — (d) each approved still upscaled to 2K and registered as a Soul ID / Element — is shown in the director plan checklist so you can confirm inputs are registered before I2V.)*

**Credit budget:**
- Stills + QC + animatic: Low to ~$0
- Video I2V clips: High (per clip, only after the gate opens)

**Enforcement:** Stills + QC + animatic are zero-to-low cost. Video I2V is high cost — one clip at a time, only after approval. Expect roughly a 10:1 reject-to-keep ratio for hero shots; cherry-pick temporally coherent takes.

---

## Example: How Little Boy Maps to This Template

| Template concept | Little Boy instantiation |
|------------------|--------------------------|
| {{project_name}} | little-boy |
| {{setting}} | Army-built desert town, Nevada, 1955 |
| {{era}} | 1955 |
| {{aesthetic}} | 1950s Kodachrome / Technicolor, pastel desert palette, waxy plastic skin |
| {{target_runtime}} | ~36–40s (8-keyframe animatic; 12-shot shot bible) |
| {{hero_character}} | The Little Boy — plastic skin, painted smile, cowlick, knickerbockers |
| {{consistency_rule}} | Plastic family shares one material logic; permanent smile; smile doesn't reach eyes |
| {{sound_share}} | 50% — desert wind, Civil Defense siren, radio hum, countdown beep, atomic rumble, theremin/music-box score |
| Story structure | "Tomorrow is the big day" — dread beneath cheerfulness; "Little Boy" = child and bomb codename |

**See `director_plan_output.md` for the fully instantiated director's plan (header, 12-shot table, camera grammar, motion brush regions, sound cues, credit gate checklist a–d).**

---

## ⚠️ Important: Do Not Edit Existing Files Outside This Template Folder

All files you create or modify for this work must live under:

```
/workspace/app/little-boy-film-templates/
```

Do not edit, move, or delete any existing file outside this folder (including everything under `/workspace/app/little-boy-film/`, the repo root, or any sibling directory). The existing `little-boy-film/` blueprint, research, production, and assets are reference only and must remain untouched. This template folder is additive and self-contained.

---

*End of template documentation.*
