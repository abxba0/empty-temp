# Character Reference Sheets — {{project_name}}

This template lists the required reference sheets per character. Each sheet
feeds the image-generation model as a prompt source so the character stays
consistent across shots. Instantiate per project by replacing each
{{variable}}. Example values from "Little Boy" are shown as comments.

Variable naming convention: {{camelCase}} or {{snake_case}}

---

## Required sheets (one set per character)

| Sheet | Purpose | Prompt source variable | Output file variable | Example (Little Boy) |
|-------|---------|------------------------|----------------------|----------------------|
| front | Front-facing headshot for face lock | {{character_front_prompt}} | {{character_front_file}} | father_front.png |
| 3/4 | Three-quarter view for angle coverage | {{character_3quarter_prompt}} | {{character_3quarter_file}} | father_3quarter.png |
| profile | Side profile for ear/jaw lock | {{character_profile_prompt}} | {{character_profile_file}} | father_profile.png |
| expression_variants | Expression sheet (smile, neutral, distress) | {{character_expression_prompt}} | {{character_expression_file}} | father_expressions.png |
| full_body | Full-body shot for wardrobe & proportion lock | {{character_fullbody_prompt}} | {{character_fullbody_file}} | father_fullbody.png |

---

## Per-character sheet definitions

Duplicate this block for every character in {{project_name}}.

### {{character_id}} — {{character_name}}

- **Role:** {{role}}
- **Project:** {{project_name}}
- **Setting:** {{setting}}
- **Era:** {{era}}
- **Aesthetic:** {{aesthetic}}
- **Palette:** {{palette}}
- **Lighting:** {{lighting}}
- **Style reference:** {{style_reference}}
- **Skin material:** {{skin_material}}
- **Expression:** {{expression}}
- **Front sheet:** {{character_front_prompt}} → {{character_front_file}}
- **3/4 sheet:** {{character_3quarter_prompt}} → {{character_3quarter_file}}
- **Profile sheet:** {{character_profile_prompt}} → {{character_profile_file}}
- **Expression variants:** {{character_expression_prompt}} → {{character_expression_file}}
- **Full body:** {{character_fullbody_prompt}} → {{character_fullbody_file}}
- **Consistency rule:** {{consistency_rule}}
- **Seed:** {{seed}}
- **Reference pairing:** {{seed}} + {{reference_image}}

### {{character_id}} — {{character_name}}

- **Role:** {{role}}
- **Project:** {{project_name}}
- **Setting:** {{setting}}
- **Era:** {{era}}
- **Aesthetic:** {{aesthetic}}
- **Palette:** {{palette}}
- **Lighting:** {{lighting}}
- **Style reference:** {{style_reference}}
- **Skin material:** {{skin_material}}
- **Expression:** {{expression}}
- **Front sheet:** {{character_front_prompt}} → {{character_front_file}}
- **3/4 sheet:** {{character_3quarter_prompt}} → {{character_3quarter_file}}
- **Profile sheet:** {{character_profile_prompt}} → {{character_profile_file}}
- **Expression variants:** {{character_expression_prompt}} → {{character_expression_file}}
- **Full body:** {{character_fullbody_prompt}} → {{character_fullbody_file}}
- **Consistency rule:** {{consistency_rule}}
- **Seed:** {{seed}}
- **Reference pairing:** {{seed}} + {{reference_image}}

---

## Instantiation notes

- Duplicate the per-character block for every character in {{project_name}}.
- Each {{character_*_prompt}} is the text prompt used to generate that sheet.
- Each {{character_*_file}} is the output filename stored in the project's
  reference_sheets/ folder.
- All sheets for a character must share the same {{skin_material}},
  {{expression}}, {{palette}}, {{lighting}}, and {{era}}.
- The expression_variants sheet must include the project's locked
  {{smile_logic}} (Little Boy: permanent smile).
- Pair each sheet set with a {{seed}} and {{reference_image}} per Rule 6 of
  character_consistency_rules.md.

---

## Little Boy example (plastic family)

- father: front, 3/4, profile, expression_variants (permanent smile), full_body (grey suit)
- mother: front, 3/4, profile, expression_variants (permanent smile), full_body (pink house dress)
- son: front, 3/4, profile, expression_variants (permanent smile), full_body (shorts & socks)

---

# Variable reference

| Variable | Controls | Example (Little Boy) |
|----------|----------|----------------------|
| {{project_name}} | Project name | little-boy |
| {{character_id}} | Character slug | father |
| {{character_name}} | Display name | Father |
| {{role}} | Story role | patriarch |
| {{setting}} | Diegetic setting | retro-futurist suburban home |
| {{era}} | Historical era | 1950s Americana |
| {{aesthetic}} | Overall aesthetic | Kodachrome pastel surrealism |
| {{palette}} | Color palette | pink, cream, mustard, sage, baby blue |
| {{lighting}} | Lighting setup | soft volumetric window light |
| {{style_reference}} | Style anchor | 1950s Sears catalog photography |
| {{skin_material}} | Shared skin texture | waxy matte plastic |
| {{expression}} | Facial expression | permanent smile |
| {{smile_logic}} | Smile behavior lock | permanent smile |
| {{consistency_rule}} | Generation lock method | seed+reference pairing |
| {{seed}} | Generation seed | per-character integer |
| {{reference_image}} | Character reference image | father_reference.png |
| {{character_front_prompt}} | Front sheet prompt | front-facing portrait of Father |
| {{character_front_file}} | Front sheet output file | father_front.png |
| {{character_3quarter_prompt}} | 3/4 sheet prompt | three-quarter view of Father |
| {{character_3quarter_file}} | 3/4 sheet output file | father_3quarter.png |
| {{character_profile_prompt}} | Profile sheet prompt | side profile of Father |
| {{character_profile_file}} | Profile sheet output file | father_profile.png |
| {{character_expression_prompt}} | Expression variants prompt | Father expression variants |
| {{character_expression_file}} | Expression variants output file | father_expressions.png |
| {{character_fullbody_prompt}} | Full body prompt | full-body shot of Father |
| {{character_fullbody_file}} | Full body output file | father_fullbody.png |
