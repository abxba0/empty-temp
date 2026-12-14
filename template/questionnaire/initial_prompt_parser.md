# Initial Prompt Parser — Reusable AI Video Template System

Documentation for extracting story, characters, setting, and mood from the
user's initial prompt, and mapping natural language to template variables.
Distilled from cross-analysis of benhamin-f2f6b3e0, anime-production,
decretum, little-boy-film, and seven-days. Stills-first, low-credit.

## Purpose

Turn a free-form user prompt (e.g. "a creepy 1950s suburban town where everyone
is plastic and a bomb is coming tomorrow") into structured values that populate
the Jinja2 templates under prompts/ and the user variables validated by
variables.schema.json.

## Extraction steps

1. Identify the story hook / dramatic irony (the "tomorrow is the big day"
   beat). Map to: setting, aesthetic, mood, hook.
2. Identify characters and their material logic (plastic vs. real human).
   Map to: character_name, role, wardrobe, skin_material, expression.
3. Identify setting + era. Map to: setting, era, environment_name, location_type,
   architecture.
4. Identify visual style / palette / lighting. Map to: palette, lighting,
   style_reference, aesthetic.
5. Identify runtime and camera intent. Map to: target_runtime_s, clip_duration_s,
   camera_move, motion_strength, aspect_ratio, fps, resolution.
6. Identify credit constraint. Map to: credit_tier.
7. Identify project name/slug. Map to: project_name.

## Natural language → template variable mapping

| Natural-language cue | Template variable | Template | Notes |
|---|---|---|---|
| "plastic", "mannequin", "waxy skin", "dummy" | skin_material = waxy_plastic | character_portrait.j2 | Plastic family uses permanent smile |
| "real human", "actor", "soldier", "scientist" | skin_material = normal_human | character_portrait.j2 | Grave expression, no smile |
| "too-wide smile", "painted smile", "doesn't reach the eyes" | expression = permanent_smile | character_portrait.j2 | Smile logic rule |
| "grave", "serious", "watchful", "dread" | expression = grave | character_portrait.j2 | Military/scientist contrast |
| "1950s", "mid-century", "atomic age", a year | era | environment_establishing.j2, prop_closeup.j2, style_frame.j2 | Era lock: period technology only |
| "desert town", "army base", "model home", "bunker" | environment_name, location_type | environment_establishing.j2 | ENV_XXX asset |
| "ranch house", "Quonset hut", "tract home", "flat roof" | architecture | environment_establishing.j2 | Lock era-appropriate architecture |
| "pastel", "pink", "mint", "mustard", "sand", "olive" | palette | all templates | Pastel desert palette |
| "harsh sun", "golden hour", "atomic flash", "TV glow" | lighting | all templates | Lighting stays constant within a scene |
| "Kodachrome", "Technicolor", "film grain", "Ektachrome" | style_reference | all templates | Style reference base |
| "close-up", "portrait", "ECU" | focal_length = 85mm | character_portrait.j2 | 85mm+ close-ups |
| "wide", "establishing", "drone" | focal_length = 24mm | environment_establishing.j2 | 24-28mm wides |
| "macro", "close-up of object" | focal_length = 100mm, macro = true | prop_closeup.j2 | Prop close-up |
| "slow push-in", "tracking", "dolly", "static" | camera_move | i2v_shot.j2 | Camera grammar |
| "fast", "slow", "subtle", "still" | motion_strength | i2v_shot.j2 | 0.0-1.0, plastic stillness vs camera-led motion |
| "4 seconds", "6 seconds", "runtime" | duration_s / clip_duration_s / target_runtime_s | i2v_shot.j2, variables.schema.json | 4-6s clips typical |
| "Low", "Med", "High" budget | credit_tier | all assets, variables.schema.json | Credit discipline |

## Mood extraction

- Cheerful surface + dread underneath = the Little Boy hook. Preserve the
  permanent smile (plastic family) even during tension beats.
- "Tomorrow is the big day" = countdown dread. Map countdown / timer / calendar
  cues to PROP countdown_object and SHOT countdown graphic.
- Atomic flash / mushroom cloud = climax key light. Map to lighting = atomic
  flash as key light for climax.

## Example (Little Boy)

User prompt: "A perfect 1955 Nevada desert town built by the army, filled with
smiling plastic families. Tomorrow is the big day — an atomic test."

Extracted:
  project_name: "little-boy"
  setting: "Nevada, 1955 — army-built desert town, plastic families"
  era: "1955"
  aesthetic: "1950s Kodachrome/Technicolor, atomic-age retro sci-fi, pastel desert palette, waxy plastic skin"
  palette: ["pastel pink", "mint", "mustard", "desert sand", "army olive"]
  lighting: "Harsh midday sun + golden hour 'tomorrow' beat; atomic flash as key light for climax"
  style_reference: "1950s Kodachrome, Technicolor, mid-century modern, atomic-age retro sci-fi, pastel desert palette, matte finishes, Civil Defense aesthetic, 35mm film grain, Ektachrome look"
  hook: "Tomorrow is the big day — an atomic test"
  characters: Little Boy (waxy_plastic, permanent_smile), Plastic Family (waxy_plastic, permanent_smile), Army Officer (normal_human, grave)
  environments: Desert Town, Model Home Interior, Army Base, Observation Bunker
  props: Countdown Object, Military Signage, Starburst Clock
  mood: Cheerful optimism masking countdown dread; uncanny stillness