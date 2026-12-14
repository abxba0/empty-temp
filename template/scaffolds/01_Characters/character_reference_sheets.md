# Character Reference Sheets — {{project_name}}

Template for character reference sheet documentation. One sheet per character.
Sheets include front view, 3/4 view, profile, expression variants (neutral,
smiling, tense), full body. The front sheet is the canonical anchor uploaded
once as the character's Soul ID / Element.

Variable naming convention: {{camelCase}} or {{snake_case}}

---

## Per-character reference sheet block

Duplicate this block for every character.

### {{character_id}} — {{character_name}}

- **Soul ID / Element name:** {{soul_id}}
- **Reference sheets required:**
  1. {{character_id}}_front_view.png — canonical anchor / Soul ID source
  2. {{character_id}}_three_quarter_view.png — 3/4 angle
  3. {{character_id}}_profile_view.png — profile angle
  4. {{character_id}}_expression_neutral.png — neutral expression
  5. {{character_id}}_expression_smile.png — {{expression}} variant
  6. {{character_id}}_full_body.png — full body, wardrobe check
- **Skin material:** {{skin_material}}
- **Expression:** {{expression}}
- **Wardrobe:** {{wardrobe}}
- **Focal length:** {{focal_length}}
- **Aperture:** {{aperture}}
- **Palette:** {{palette}}
- **Lighting:** {{lighting}}
- **Seed:** {{seed}}
- **Status:** draft → approved → locked

---

## Instantiation checklist

- [ ] Generate front view first (canonical anchor)
- [ ] Generate 3/4, profile, expression variants, full body
- [ ] Verify all sheets match {{skin_material}} and {{expression}}
- [ ] Verify all sheets match {{palette}} and {{lighting}}
- [ ] Upload front sheet as {{soul_id}} in Higgsfield Cinema Studio
- [ ] Record {{seed}} per character for reproducibility