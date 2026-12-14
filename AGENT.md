# AGENT.md — How to Make an AI Video from Scratch (Human-Readable Guide)

This guide walks you through making an AI-generated short film using the **"Little Boy" ideology** — a stills-first, low-credit production pipeline built around Higgsfield AI. It works for ANY story, not just the Little Boy example.

---

## 1. What this is

This is a reusable **template system** for AI video production. You give me your story idea, I ask clarifying questions, then I generate a **director's plan** — a shot-by-shot blueprint with camera angles, durations, motion directives, prompts, and a credit budget — so you can produce an AI video on Higgsfield AI (or similar platforms) without wasting credits on bad generations.

The core philosophy (from "Little Boy," a Nevada 1955 atomic-age short):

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

## 2. Folder layout

```
 /workspace/app/
 ├── README.md                      # Project overview + quick start
 ├── AGENT.md                       # This file — human-readable guide
 ├── template/                      # REUSABLE TEMPLATE SYSTEM for ANY story (NEW)
 │   ├── TEMPLATE_README.md         # Full template documentation (5 steps)
 │   ├── director_plan_output.md    # Example: fully instantiated director's plan (Little Boy)
 │   ├── variables.schema.json      # Schema validating your project variables
 │   ├── prompts/                   # Jinja2 prompt templates (.j2) + registry (prompts.yaml)
 │   ├── questionnaire/             # Follow-up questions + prompt parser
 │   ├── agent/                     # cross_category_analyzer.md — same-category prompt diff agent
 │   └── scaffolds/                 # COPY this to start a new project
 │       ├── 01_Characters/         # character_bible.yaml, consistency rules, Soul ID mapping
 │       ├── 02_Environments/       # environment_anchors.yaml, QC gate
 │       ├── 03_Props/              # prop_anchors.yaml, registration plan
 │       ├── 04_Storyboard_Keyframes/# shot_bible.yaml, storyboard composites, animatic instructions
 │       ├── 05_Video_Motion_Notes/ # motion_directives.yaml, sound_cue_sheet.md, credit gate reminder
 │       ├── production/            # asset_registry.json, shot_status.csv, qc_checklist.md, credit_gate.md
 │       └── pipeline/              # Python tooling: I2V runner, assemble_edit.py, color grade, sound mix
 ├── benhamin-f2f6b3e0/             # Researched project folder (Nevada 1955, concrete)
 ├── anime-production/              # Researched project folder ([YEAR]/[LOCATION] placeholders)
 ├── decretum/                      # Researched project folder ([PLACE]/[YEAR] placeholders)
 ├── little-boy-film/               # EXISTING: reference blueprint for "Little Boy" (untouched)
 │   ├── BLUEPRINT.md               # Master plan (Phases 1-4 complete)
 │   ├── research/                  # film_analysis, higgsfield_guide, phase autopsies
 │   └── production/                # Characters, Environments, Props, Storyboard, Motion Notes
 ├── seven-days/                    # Researched project folder (placeholder-only scaffolds)
 └── /artifacts/                    # External artifacts (AI video landscape report, etc.)
```

---

## 3. How to use this template (5 steps)

### Step 1 — Copy the scaffolds to your new project

```bash
cp -r /workspace/app/template/scaffolds/ /path/to/your-new-project/
```

Treat `template/` as the master template. Don't modify it. Work inside your copied project folder.

### Step 2 — Answer the questionnaire

Open `questionnaire/followup_questions.md` and answer these categories:

1. **Setting & Era** — Where and when? (e.g., "Nevada, 1955 — army-built desert town")
2. **Characters** — Who are they? Material logic? (plastic vs. human skin, smiles vs. grave expressions)
3. **Style Bible** — Film stock, palette, lighting, era lock
4. **Runtime Target** — Total length? Per-clip duration? (4-6s per clip is standard)
5. **Camera Grammar** — Focal lengths per shot type? Camera moves?
6. **Sound Mood** — Ambience, score, dialogue tone?
7. **Credit Discipline** — Credit tier per asset (Low/Med/High), budget?

### Step 3 — Instantiate the templates

Replace every `{{variable_name}}` in the template files with your answers:

- `scaffolds/04_Storyboard_Keyframes/shot_bible.yaml` — your shot-by-shot bible
- `scaffolds/04_Storyboard_Keyframes/storyboard_composites.yaml` — your 8 keyframes
- `scaffolds/05_Video_Motion_Notes/motion_directives.yaml` — motion per shot
- `scaffolds/05_Video_Motion_Notes/sound_cue_sheet.md` — sound cues
- `prompts/*.j2` — prompt templates (character, environment, prop, style frame, I2V shot)
- `prompts/prompts.yaml` — variable defaults keyed by asset ID (CHAR_001, ENV_001, etc.)

### Step 4 — Run the pipeline (dry-run first)

From your project folder:

```bash
# Plan only — no API calls, no credits spent
python scaffolds/pipeline/scripts/generate_i2v_runner.py --dry-run

# Real run — one shot at a time, only after credit gate opens
python scaffolds/pipeline/scripts/generate_i2v_runner.py --no-dry-run --shot SH_001
```

The runner enforces the credit gate: only `qc_passed=true && approved_for_video=true` shots are processed.

### Step 5 — Execute on Higgsfield

1. Upload locked stills as Soul IDs / Elements in Higgsfield Cinema Studio
2. Apply the style reference to all generations
3. Use I2V (image-to-video), never T2V, for recurring characters
4. Generate 4-6s clips, cut on action, cross-dissolve between takes
5. Assemble with `assemble_edit.py`, layer sound, export final master

---

## 4. The credit gate (3 gates — read before spending video credits)

**Do not spend a single video I2V credit until all three gates pass:**

| Gate | Condition | How to verify |
|------|-----------|---------------|
| (a) | All MVP stills pass 2D QC | `qc_checklist.md` — all YES-blockers resolved at 100% zoom |
| (b) | All storyboard keyframes QC-passed + exported as PNG | storyboard composites status = `locked` |
| (c) | Free animatic approved (runtime, pacing, sound, visual DNA) | animatic gate checklist in CapCut / DaVinci Resolve |

Once gates pass, set `approved_for_video=true` and `qc_passed=true` per shot, then run the I2V runner — one clip at a time.

**Credit budget:**
- Stills + QC + animatic: Low to ~$0
- Video I2V clips: High cost (per clip, only after gate opens)
- Expect ~10:1 reject-to-keep ratio for hero shots

---

## 5. What the director's plan contains

When instantiated, your `director_plan.md` includes:

1. **Header** — project name, setting, era, aesthetic, target runtime
2. **Shot table** — Shot ID, Scene, Shot Type, Description, Camera (focal/aperture/move), Subject Motion, Duration (s), Lighting, Mood, Composited Elements, Style Frame Ref, Negative Prompt, Status
3. **Camera grammar** — focal lengths for wide / medium / close-up
4. **Motion brush regions** — face: static, hair: drift, fabric: flutter, etc.
5. **Sound cue summary** — ambience, beat, score, dialogue layers
6. **Credit gate checklist** — conditions (a)-(d)

Each shot must be reviewed and approved before video generation begins.

---

## 6. What I need from you

Give me your initial story prompt — characters, setting, time period, mood, and any visual references. I'll:

1. Ask follow-up questions from the questionnaire
2. Instantiate the template variables from your answers
3. Generate your director's plan (shot-by-shot, camera angles, durations, prompts)
4. Apply the credit gate discipline

Your story can be anything — sci-fi, horror, period drama, commercial, music video. The template adapts.

---

## 7. Files you can edit vs. must not edit

| Can edit (your project) | Must NOT edit (reference only) |
|-------------------------|-------------------------------|
| Your copied `scaffolds/` folder | `/workspace/app/little-boy-film/` (existing blueprint) |
| Your instantiated `director_plan.md` | `/workspace/app/template/` (master templates) |
| Your shot status CSV / asset registry | `/workspace/app/README.md` |
| Your generated clips / final master | `/artifacts/` |

---

## 8. Quick example: Little Boy mapped to this template

| Template concept | Little Boy instantiation |
|------------------|--------------------------|
| Project | little-boy |
| Setting | Army-built desert town, Nevada, 1955 |
| Era | 1955 |
| Aesthetic | 1950s Kodachrome/Technicolor, pastel desert, waxy plastic skin |
| Target runtime | ~36-40s (8 keyframes, 12 shots) |
| Hero character | The Little Boy — plastic skin, painted smile |
| Sound | 50% — desert wind, siren, radio hum, countdown beep, atomic rumble, theremin |
| Story hook | "Tomorrow is the big day" — dread beneath cheerfulness |

---

## Higgsfield Skills & MCP

- **Higgsfield Skills:** https://github.com/higgsfield-ai/skills/  
  Community-contributed skills and templates for Higgsfield AI workflows. Relevant for extending the reusable template system with additional project types, prompt libraries, and production patterns.

- **Higgsfield MCP:** https://higgsfield.ai/mcp  
  Model Context Protocol server for Higgsfield. Enables AI agents to interact directly with Higgsfield platform resources (Soul IDs / Elements, image-to-video generation, style references, shot management) through a standardized MCP interface.

---

## Cross-Analyzed Project Folders

Five project folders were reverse-engineered and cross-analyzed to distill the canonical `template/`:

| Folder | Setting | Status |
|--------|---------|--------|
| `benhamin-f2f6b3e0/` | Nevada 1955 (concrete) | Complete blueprint, 64 files |
| `anime-production/` | `[LOCATION]`, `[YEAR]` placeholders | Complete blueprint, 64 files |
| `decretum/` | `[PLACE]`, `[YEAR]` placeholders | Complete blueprint, 55 files |
| `little-boy-film/` | Nevada 1955 (concrete) | Reference blueprint, 63 files |
| `seven-days/` | `[LOCATION]`, `[YEAR]` placeholders | Scaffold only, 70 files |

All five share an identical subfolder structure (`assets/` / `production/` / `research/`), byte-for-byte identical Jinja2 templates, and the same stills-first, low-credit ideology. The cross-analysis surfaced a canonical variable superset (10 shared constants + ~30 story-specific placeholders across 5 `.j2` templates) and identified inconsistencies (e.g. `negative_prompt_video_base` missing in little-boy-film, diverging `style_reference_base` wording, `focal_length`/`aperture` type inconsistencies) that `template/` resolves.

### Cross-Category Analyzer Agent

`template/agent/cross_category_analyzer.md` is a reusable agent specification that diffs same-category prompts (character_portrait.j2, i2v_shot.j2, character_bible.yaml, sound_cue_sheet.md, etc.) across multiple project folders, surfaces the canonical template variable superset, flags inconsistencies, and recommends questionnaire updates. Run it whenever you add a new project folder to keep `template/` canonical.

---

*End of guide. Provide your initial story prompt to begin.*