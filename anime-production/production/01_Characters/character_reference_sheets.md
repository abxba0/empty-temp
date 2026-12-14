# Character Reference Sheets — "Anime Production"

**Source:** `research/higgsfield_guide.md` Section 2.4 (Character Consistency)  
**Platform:** Higgsfield AI — Soul Cinema / Cinema Studio  
**Folder:** `production/01_Characters/`

Per higgsfield_guide.md §2.4, best practice is to build a "character bible" image sheet
(front, 3/4, profile, expression variants) for each main character, then use those images
as references for every shot featuring that character. This folder holds the sheet
definitions; the generated sheet images live under `assets/characters/generated/` and are
referenced read-only here.

Each character requires five reference sheet images:

| Sheet | Purpose |
|-------|---------|
| **front** | Canonical base / anchor image; locks face, hair, clothing, and plastic texture. Used as the Higgsfield character reference / Soul ID input. |
| **3/4** | Three-quarter view for conversational and medium shots; confirms head shape and wardrobe from an angle. |
| **profile** | Profile view for surveillance-style framing and hair/hat silhouettes (cowlick, fedora, coiffed hair). |
| **expression_variants** | Neutral, permanent smile, tense. The smile must not reach the eyes in any variant. |
| **full_body** | Full figure for wardrobe lock and prop-handling (doll, lemonade, slide rule, rifle, etc.). |

---

## CHAR_001 — Anime Production (Son / Protagonist)

**Prompt source:** `assets/characters/anime_production_prompt.txt`  
**Material logic:** waxy_plastic (hard plastic/porcelain; eyes slightly too wide; smile doesn't reach eyes; synchronized blinking at most)  
**Wardrobe:** knickerbockers or short pants, cowlick haircut  
**Usage notes:**
- `front` — front-on [YEAR]s family-portrait pose; canonical likeness anchor (Soul ID / Element).
- `3/4` — conversational and medium shots; confirms cowlick from the side.
- `profile` — surveillance-style framing; cowlick silhouette.
- `expression_variants` — neutral, oversized permanent smile, tense; smile never reaches the eyes.
- `full_body` — knickerbockers/short pants and cowlick; wardrobe lock for the hero child.

## CHAR_002 — Patriarch (Father)

**Prompt source:** `assets/characters/plastic_family_prompt.txt`  
**Material logic:** waxy_plastic (shared with the plastic family SET)  
**Wardrobe:** mid-century suit, tie, fedora (optional); pastel attire  
**Usage notes:**
- `front` — canonical patriarch likeness anchor; broadcast-announcer cheer.
- `3/4` — porch and dinner medium shots.
- `profile` — fedora silhouette (if worn) and suit line.
- `expression_variants` — neutral, permanent smile, tense; smile never reaches the eyes.
- `full_body` — mid-century suit, tie, optional fedora; wardrobe lock.

## CHAR_003 — Matriarch (Mother)

**Prompt source:** `assets/characters/plastic_family_prompt.txt`  
**Material logic:** waxy_plastic (shared with the plastic family SET)  
**Wardrobe:** [YEAR]s house dress, apron, pearls; pastel attire  
**Usage notes:**
- `front` — canonical matriarch likeness anchor; domestic perfection.
- `3/4` — dinner and porch medium shots.
- `profile` — coiffed hair silhouette and pearl line.
- `expression_variants` — neutral, permanent smile, frozen/tense; smile never reaches the eyes.
- `full_body` — house dress, apron, pearls; wardrobe lock.

## CHAR_004 — Daughter (Sister)

**Prompt source:** `assets/characters/plastic_family_prompt.txt`  
**Material logic:** waxy_plastic (shared with the plastic family SET)  
**Wardrobe:** poodle skirt or dress, bobby socks, ribbon  
**Usage notes:**
- `front` — canonical daughter likeness anchor; background presence.
- `3/4` — group and background medium shots.
- `profile` — ribbon silhouette.
- `expression_variants` — neutral, permanent smile, tense; smile never reaches the eyes.
- `full_body` — poodle skirt/dress, bobby socks, ribbon; wardrobe and prop-handling lock (doll, lemonade).

## CHAR_005 — Army Officer

**Prompt source:** `assets/characters/army_personnel_prompt.txt`  
**Material logic:** normal_human (real skin texture; the only "real" humans in a fake world)  
**Wardrobe:** olive-drab uniform, peaked cap, sunglasses, crisp creases  
**Usage notes:**
- `front` — hero close-up anchor; grave expression, never smiling.
- `3/4` — briefing medium shots.
- `profile` — observational, less-composed framing than the plastic family.
- `expression_variants` — grave, neutral, watchful; military characters never use the permanent smile.
- `full_body` — olive-drab uniform, peaked cap, sunglasses; wardrobe lock.

## CHAR_006 — MP / Guard

**Prompt source:** `assets/characters/army_personnel_prompt.txt`  
**Material logic:** normal_human (real skin texture)  
**Wardrobe:** helmet, rifle, olive-drab uniform  
**Usage notes:**
- `front` — checkpoint stance anchor; grave expression.
- `3/4` — gate and perimeter medium shots.
- `profile` — helmet silhouette at the guard tower.
- `expression_variants` — grave, neutral, watchful; no smiling.
- `full_body` — helmet, rifle, olive-drab uniform; wardrobe and prop lock.

## CHAR_007 — Scientist / Physicist

**Prompt source:** `assets/characters/army_personnel_prompt.txt`  
**Material logic:** normal_human (real skin texture)  
**Wardrobe:** white shirt, tie, slide rule, clipboard  
**Usage notes:**
- `front` — canonical scientist likeness anchor; observational framing.
- `3/4` — bunker medium shots.
- `profile` — observational framing at lead glass / instruments.
- `expression_variants` — grave, neutral, watchful; no smiling.
- `full_body` — white shirt, tie, slide rule, clipboard; wardrobe and prop lock.

## CHAR_008 / CHAR_009 / CHAR_010 — Background Townspeople / Plastic Families 1–3

**Prompt source:** `assets/characters/townspeople_prompt.txt`  
**Material logic:** waxy_plastic (same as hero plastic family, varied pastel palettes)  
**Wardrobe:** varied pastel palettes; [YEAR]s period clothing  
**Usage notes:**
- `front` — anchors each background family likeness; establishing-shot scale filler.
- `3/4` — street and yard background medium shots.
- `profile` — establishing-shot filler at frame edges.
- `expression_variants` — neutral, permanent smile; smile never reaches the eyes.
- `full_body` — varied pastel period clothing; wardrobe lock. Not hero-costed; reused across establishing shots.

---

## Sheet → Shot usage (higgsfield_guide.md §2.4)

Every shot featuring a recurring character must use the character's reference sheet images as image references (character reference image + face swap / identity locking + consistent seed + reference pairing) rather than text-to-video. The `front` sheet is the canonical anchor uploaded once as the character's Soul ID / Element; the `3/4`, `profile`, `expression_variants`, and `full_body` sheets are reused per shot type to keep clothing, hair, and facial structure stable across cuts.

**Naming (see `README.md`):** `{NNN}_{subject}_{shot_type}_v{VERSION}{SUFFIX}.{ext}` where `{shot_type}` ∈ {`portrait`, `closeup`, `full_body`, `3_4_view`, `profile`, `group`} and `{SUFFIX}` ∈ {`_ANCHOR`, `_REF`, `_SHEET`}.
