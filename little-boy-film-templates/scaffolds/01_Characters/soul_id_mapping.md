# Soul ID Mapping — {{project_name}}

This template maps each character to its planned Soul ID / Element name,
registration status, and credit tier. Soul IDs are registry entries used to
track character ownership and generation rights across the production.
Instantiate per project by replacing each {{variable}}.

Variable naming convention: {{camelCase}} or {{snake_case}}

---

## Character → Soul ID mapping

| Character ID | Character Name | Role | Soul ID / Element Name | Registration Status | Credit Tier |
|--------------|----------------|------|------------------------|---------------------|-------------|
| {{character_id}} | {{character_name}} | {{role}} | {{soul_id}} | pending | {{credit_tier}} |
| {{character_id}} | {{character_name}} | {{role}} | {{soul_id}} | pending | {{credit_tier}} |

---

## Per-character detail

Duplicate this block for every character in {{project_name}}.

### {{character_id}} — {{character_name}}

- **Soul ID / Element name:** {{soul_id}}
- **Role:** {{role}}
- **Project:** {{project_name}}
- **Setting:** {{setting}}
- **Era:** {{era}}
- **Registration status:** pending (register before production lock)
- **Credit tier:** {{credit_tier}} (e.g. lead, supporting, extra)
- **Consistency rule:** {{consistency_rule}}
- **Seed:** {{seed}}
- **Reference image:** {{reference_image}}

### {{character_id}} — {{character_name}}

- **Soul ID / Element name:** {{soul_id}}
- **Role:** {{role}}
- **Project:** {{project_name}}
- **Setting:** {{setting}}
- **Era:** {{era}}
- **Registration status:** pending (register before production lock)
- **Credit tier:** {{credit_tier}} (e.g. lead, supporting, extra)
- **Consistency rule:** {{consistency_rule}}
- **Seed:** {{seed}}
- **Reference image:** {{reference_image}}

---

## Registration workflow

1. Assign a unique {{soul_id}} per character
   (format: soul-{{character_id}}-{{number}}).
2. Mark registration status as "pending" until the Soul ID is registered in the
   project registry.
3. Set {{credit_tier}} per character (lead / supporting / extra).
4. On production lock, update status from "pending" to "registered".

---

## Little Boy example (plastic family)

| Character ID | Character Name | Role | Soul ID | Status | Credit Tier |
|--------------|----------------|------|---------|--------|-------------|
| father | Father | patriarch | soul-father-001 | pending | lead |
| mother | Mother | matriarch | soul-mother-002 | pending | lead |
| son | Son | protagonist | soul-son-003 | pending | lead |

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
| {{soul_id}} | Soul ID registry entry | soul-father-001 |
| {{credit_tier}} | Billing tier | lead |
| {{consistency_rule}} | Generation lock | seed+reference pairing |
| {{seed}} | Generation seed | 4217 |
| {{reference_image}} | Reference image | father_reference.png |
| {{skin_material}} | Shared skin texture | waxy matte plastic |
| {{expression}} | Facial expression | permanent smile |
| {{palette}} | Color palette | pink, cream, mustard, sage, baby blue |
| {{lighting}} | Lighting setup | soft volumetric window light |
| {{aesthetic}} | Overall aesthetic | Kodachrome pastel surrealism |
| {{style_reference}} | Style anchor | 1950s Sears catalog photography |
