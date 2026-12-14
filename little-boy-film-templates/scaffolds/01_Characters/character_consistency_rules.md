# Character Consistency Rules — {{project_name}}

This template defines the 6 cross-shot consistency rules that keep every
character visually coherent across all AI-generated shots. Instantiate this
file per project by replacing each {{variable}}. Example values from "Little
Boy" are shown as comments.

Variable naming convention: {{camelCase}} or {{snake_case}}

---

## Rule 1 — Skin Material

**Variable:** {{skin_material}}
**What it controls:** The surface texture and subsurface look applied to every
character's skin. Must be identical across all shots of a character so the
cast reads as the same material family.

- Project default: {{skin_material}} (e.g. waxy matte plastic)
- Per-character override: {{character_skin_material}}
- Lock rule: never change skin material mid-shot or across shots

**Little Boy example:** waxy matte plastic for the whole plastic family

---

## Rule 2 — Smile Logic

**Variable:** {{expression}} / {{smile_logic}}
**What it controls:** The facial expression and smile behavior. In Little Boy
this is a "permanent smile" — characters never stop smiling, even in distress.

- Expression: {{expression}} (e.g. permanent smile, deadpan, neutral)
- Smile intensity: {{smile_intensity}}
- Smile lock: {{smile_lock}} (true/false — whether the smile may change)

**Little Boy example:** permanent smile on all family members

---

## Rule 3 — Color Palette

**Variable:** {{palette}}
**What it controls:** The dominant color range for wardrobe, set dressing,
and skin tints. Inherited from project globals; per-character swatches may
be added.

- Project palette: {{palette}}
- Character swatch: {{character_palette}}
- Hex swatches: {{palette_hex}}

**Little Boy example:** pink, cream, mustard, sage, baby blue (Kodachrome pastel desert)

---

## Rule 4 — Lighting

**Variable:** {{lighting}}
**What it controls:** The lighting setup applied to every shot. Must stay
constant so characters don't look like they were lit by different sources.

- Lighting: {{lighting}} (e.g. soft volumetric window light, no harsh shadows)
- Key light: {{key_light}}
- Fill light: {{fill_light}}
- Practical sources: {{practical_lights}}

**Little Boy example:** soft volumetric window light, Kodachrome glow

---

## Rule 5 — Era Lock

**Variable:** {{era}}
**What it controls:** The historical era the visual language is locked to.
Wardrobe, props, hair, and architecture must not reference anything outside
this era.

- Era: {{era}} (e.g. 1950s Americana)
- Allowed props: {{era_props}}
- Forbidden anachronisms: {{era_forbidden}}

**Little Boy example:** 1950s Americana — no modern tech, no contemporary clothing

---

## Rule 6 — Seed + Reference Pairing

**Variable:** {{consistency_rule}} / {{seed}} + {{reference_image}}
**What it controls:** The generation lock that reproduces the same character
across shots. Each character is tied to a fixed seed and a reference image.

- Consistency rule: {{consistency_rule}} (e.g. seed+reference pairing)
- Seed: {{seed}}
- Reference image: {{reference_image}}
- Reference sheet: {{reference_sheet}}

**Little Boy example:** father → seed {{father_seed}} + father_reference.png

---

## Instantiation checklist

- [ ] Replace all {{variables}} with project values
- [ ] Confirm skin_material is identical for all characters in the same family
- [ ] Confirm smile_lock is set per project (Little Boy: true)
- [ ] Confirm palette matches style_reference
- [ ] Confirm era has no anachronisms
- [ ] Assign a unique seed + reference_image per character

---

# Variable reference

| Variable | Controls | Example (Little Boy) |
|----------|----------|----------------------|
| {{project_name}} | Project name | little-boy |
| {{skin_material}} | Shared skin texture | waxy matte plastic |
| {{expression}} | Facial expression | permanent smile |
| {{palette}} | Color palette | pink, cream, mustard, sage, baby blue |
| {{lighting}} | Lighting setup | soft volumetric window light |
| {{era}} | Historical era | 1950s Americana |
| {{consistency_rule}} | Generation lock method | seed+reference pairing |
| {{seed}} | Generation seed | per-character integer |
| {{reference_image}} | Character reference image | father_reference.png |
| {{character_id}} | Character slug | father, mother, son |
| {{character_name}} | Display name | Father, Mother, Son |
| {{style_reference}} | Style anchor | 1950s Sears catalog photography |
| {{aesthetic}} | Overall aesthetic | Kodachrome pastel surrealism |
| {{setting}} | Diegetic setting | retro-futurist suburban home |
