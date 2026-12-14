# Cross-Category Prompt Analyzer Agent

**Purpose:** Analyze same-category prompt files across multiple AI video production
projects (e.g. benhamin-f2f6b3e0, anime-production, decretum, little-boy-film,
seven-days), diff them, and surface the canonical template variable superset plus
inconsistencies. Run whenever you add a new project folder to keep the `template/`
canonical.

**Trigger:** New project folder added under the repo root, or when prompted to
"cross-analyze prompts" / "diff same-category prompts".

---

## What it does

For each prompt category (character_portrait.j2, i2v_shot.j2, character_bible.yaml,
sound_cue_sheet.md, etc.), the agent:

1. Lists every file path found across all project folders (existence check — notes
   if missing in any folder)
2. Reads each file in full
3. Extracts all `{{variable_name}}` placeholders used in Jinja2 templates
4. Extracts all default variable values from prompts.yaml keyed by asset ID
   (CHAR_*, ENV_*, PROP_*, SF_*, SHOT_*)
5. Extracts all shared constants (style_reference_base, negative_prompt_base,
   negative_prompt_plastic_skin, negative_prompt_era, negative_prompt_smile,
   negative_prompt_video_base, era, palette, lighting_base, camera_base)
6. Produces a side-by-side diff table showing: variable | project1 | project2 |
   project3 | project4 | project5 | notes on differences
7. Surfaces inconsistencies (e.g. different focal lengths, different negative prompt
   wording, different schema fields)
8. Identifies the CANONICAL superset of variables needed for a reusable template
   (union of all variables across all projects)
9. Identifies which variables are "story-specific placeholders" (need user input)
   vs "fixed constants" (same across all projects)

---

## Categories analyzed

| Category | Files |
|----------|-------|
| A — Character portrait | assets/characters/*_prompt.txt, production/pipeline/config/prompts/character_portrait.j2 |
| B — Environment | assets/environments/*_prompt.txt, production/pipeline/config/prompts/environment_establishing.j2 |
| C — Props | assets/props_objects/*_prompt.txt, production/pipeline/config/prompts/prop_closeup.j2 |
| D — Style frames | assets/style_frames/*_prompt.txt, production/pipeline/config/prompts/style_frame.j2 |
| E — Video clip / I2V | assets/video_clips/*_prompt.txt, assets/video_clips/video_consistency_notes.txt, production/pipeline/config/prompts/i2v_shot.j2, production/pipeline/config/prompts/rendered_shots.yaml |
| F — Character bible | production/01_Characters/character_bible.yaml |
| G — Environment anchors | production/02_Environments/environment_anchors.yaml |
| H — Prop anchors | production/03_Props/prop_anchors.yaml |
| I — Shot bible | production/04_Storyboard_Keyframes/shot_bible.yaml, production/04_Storyboard_Keyframes/shot_bible.schema.json |
| J — Motion directives | production/05_Video_Motion_Notes/motion_directives.yaml |
| K — Sound cue sheet | production/05_Video_Motion_Notes/sound_cue_sheet.md |
| L — Credit gates | production/credit_gate.md, production/qc_checklist.md |
| M — Prompts registry | production/pipeline/config/prompts/prompts.yaml |

---

## Output deliverables

1. **File existence matrix** (category × project — present/placeholder/missing)
2. **Per-category variable extraction tables** (variable, type, example value per project, canonical name)
3. **Shared constants catalog** (all constants across projects, with divergence flags)
4. **Inconsistency findings** (bulleted — e.g. missing constants, diverging wording, type inconsistencies)
5. **Canonical template variable superset** (story-specific vs fixed)
6. **Recommended Jinja2 template structure** for `template/prompts/` (what variables each .j2 template needs)
7. **Recommended questionnaire question list** (derived from all projects' placeholders)

---

## How to run

The agent is a documentation artifact. To execute it:

1. Identify all project folders under the repo root that share the
   `assets/` / `production/` / `research/` structure
2. For each category above, read the corresponding file in each project
3. Build the side-by-side diff table
4. Flag inconsistencies and propose canonical values
5. Update `template/prompts/prompts.yaml` constants block and
   `template/variables.schema.json` as needed
6. Update `template/questionnaire/followup_questions.md` with any newly
   discovered placeholders

---

## Example inconsistency pattern (from prior cross-analysis)

- `negative_prompt_video_base` missing in little-boy-film (present in other 4)
- `negative_prompt_plastic_skin`, `negative_prompt_era`, `negative_prompt_smile`,
  `lighting_base`, `camera_base` exist only in little-boy-film
- `style_reference_base` wording diverges (little-boy-film richer: adds Technicolor,
  mid-century modern, Civil Defense aesthetic, Ektachrome look)
- `negative_prompt_base` length divergence (little-boy-film concise ~10 items;
  others long ~60 items)
- `focal_length`/`aperture` typed inconsistently across prompts.yaml (integer/string)
  vs shot_bible.yaml (string/null) vs character_bible.yaml (string ranges)
- `shot_bible.schema.json` pins `project` to a different const per folder
- `seven-days` uses `placeholder_prompt.txt` stubs for categories A–E

---

*End of cross-category analyzer agent specification.*