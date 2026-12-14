# Follow-up Questionnaire — Reusable AI Video Template System

Dynamic questionnaire for an AI video project. Each question lists:
  - question text
  - why it matters
  - template variable it populates
  - example answer from "Little Boy"

Answers populate the Jinja2 templates under prompts/ and the user variables
validated by variables.schema.json. Distilled from cross-analysis of
benhamin-f2f6b3e0, anime-production, decretum, little-boy-film, and seven-days.

## 1. Setting & Era

### Q1.1 — What is the setting and time period?
**Question:** In what place and year does the story take place?
**Why it matters:** Locks the era (period technology only) and the physical world
the templates describe. Anachronisms are the fastest way to break the period
illusion and expose AI generation.
**Template variable:** setting, era (environment_establishing.j2, prop_closeup.j2, style_frame.j2)
**Example answer (Little Boy):** "Nevada, 1955 — an army-built perfect desert town filled with smiling plastic families."

### Q1.2 — What kind of place is it, and what does it look like?
**Question:** Describe the location type and its architecture.
**Why it matters:** Drives environment_establishing.j2 (architecture,
location_type) and the visual signature of each ENV_XXX anchor.
**Template variable:** environment_name, location_type, architecture
**Example answer (Little Boy):** "A mid-century modern suburban development dropped into the Mojave: identical ranch-style homes, flat roofs, white picket fences, Quonset huts, a guard tower at the perimeter; desert encroaching at the frame edges."

## 2. Characters

### Q2.1 — Who are the characters, and what are they made of?
**Question:** Name the characters, their roles, wardrobe, skin material, and expression.
**Why it matters:** Locks skin material (waxy_plastic vs normal_human) and smile
logic (permanent smile for plastic family, grave for real humans) — the core
consistency rule CR-01/CR-02.
**Template variable:** character_name, role, wardrobe, skin_material, expression, focal_length, aperture (character_portrait.j2)
**Example answer (Little Boy):** "The Little Boy — protagonist, waxy_plastic skin, permanent_smile, rocket-print shirt and denim jeans, 85mm f/2.8. Army Officer — normal_human skin, grave expression, olive-drab uniform and peaked cap, 85mm f/2.8."

### Q2.2 — Do characters share a material set, or are they independent?
**Question:** Are the characters one locked set (shared material logic) or separate actors?
**Why it matters:** Characters sharing one material logic share one seed/reference
pairing; treating them as independent actors breaks consistency and wastes credits.
**Template variable:** material_logic_notes (character bible), credit_tier
**Example answer (Little Boy):** "The Little Boy, Patriarch, Matriarch, and Daughter are one plastic-family SET — shared waxy_plastic material, synchronized blinking at most, fixed seeds per member."

## 3. Style Bible

### Q3.1 — What is the visual style and color palette?
**Question:** Define the film stock, palette, and style keywords.
**Why it matters:** Locks style_reference and palette across every template so
there is no palette drift between generations (consistency rule CR-03).
**Template variable:** palette, style_reference, aesthetic (style_frame.j2, all templates)
**Example answer (Little Boy):** "1950s Kodachrome/Technicolor, atomic-age retro sci-fi. Palette: pastel pink, mint, mustard, desert sand, army olive. Waxy plastic skin, matte finishes, 35mm film grain."

### Q3.2 — What is the lighting scheme?
**Question:** Describe the key lighting and how it changes across the film.
**Why it matters:** Lighting direction and temperature stay constant within a
scene (CR-04). Harsh midday sun + golden-hour "{hook}" beat; atomic flash as
key light for the climax.
**Template variable:** lighting (all templates)
**Example answer (Little Boy):** "Harsh midday desert sun, big sky, hard shadows; golden-hour 'tomorrow' beat; atomic flash as key light for the climax."

## 4. Runtime Target

### Q4.1 — How long should the finished film be, and how long is each clip?
**Question:** What is the target total runtime and per-clip duration?
**Why it matters:** Drives target_runtime_s and clip_duration_s. The Little Boy
plan uses 4-6s clips; planned durations sum to ~56s against a 40s target, so
shots are trimmed or dropped in the edit.
**Template variable:** target_runtime_s, clip_duration_s, duration_s (variables.schema.json, i2v_shot.j2)
**Example answer (Little Boy):** "Target runtime 40s; clips 4-6s each (12 storyboarded shots planned, trimmed to ~4s cuts in the edit)."

## 5. Camera Grammar

### Q5.1 — How does the camera move?
**Question:** Describe the camera movement and motion style.
**Why it matters:** The Little Boy strategy is camera-led motion with plastic
stillness — slow push-ins, static tripod shots, minimal atomic-age motion. Drives
camera_move and motion_strength.
**Template variable:** camera_move, motion_strength, focal_length, aperture (i2v_shot.j2, character_portrait.j2, environment_establishing.j2)
**Example answer (Little Boy):** "Slow drone push-in for the establishing shot; slow lateral tracking across the family; static tripod with slight push-ins for close-ups. Motion strength 0.2-0.6 (subtle mannequin motion)."

## 6. Sound Mood

### Q6.1 — What does the film sound like?
**Question:** Describe the ambient audio and score mood.
**Why it matters:** Sound carries half the emotional tension (craft rule 5).
Ambient audio (desert wind, siren, radio hum, countdown beep, pre-flash silence,
atomic rumble, theremin/music-box score) reinforces the cheerful-vs-dread arc.
**Template variable:** sound_mood (production notes), not a Jinja2 template variable — documented in the shot bible / animatic
**Example answer (Little Boy):** "Desert wind, siren, radio hum, countdown beep, pre-flash silence, atomic rumble, theremin and music-box score; cheerful dialogue under dread."

## 7. Credit Discipline

### Q7.1 — What is the credit budget and tier per asset?
**Question:** What is the credit tier (Low/Med/High) for stills vs. video, and the overall budget?
**Why it matters:** Stills-first, zero video credits until all locked assets are
approved. Video I2V clips are high cost — one clip at a time, only after
approval. credit_tier gates spending.
**Template variable:** credit_tier (all assets, variables.schema.json)
**Example answer (Little Boy):** "Stills + QC + animatic: Low to Zero cost. Video I2V clips: High cost, one clip at a time after animatic approval. Hero environments Med, characters and props Low."

### Q7.2 — What is the story hook / dramatic irony?
**Question:** What is the "tomorrow is the big day" beat — the countdown dread that drives the film?
**Why it matters:** Drives the hook variable, the countdown prop (PROP countdown_object),
the countdown graphic shot (SHOT countdown), and the pre-flash silence beat.
**Template variable:** hook (shot_bible.yaml metadata, sound_cue_sheet.md)
**Example answer (Little Boy):** "Tomorrow is the big day — an atomic test."

### Q7.3 — What is the project name/slug?
**Question:** What short name should this project use for file naming and Soul ID registry?
**Why it matters:** Drives project_name variable used across all templates,
file naming, credits, and Soul ID registry.
**Template variable:** project_name
**Example answer (Little Boy):** "little-boy"