# Character Consistency Rules — "Anime Production"

**Sources:** `research/phase1_autopsy.md` Pillar 3 (Consistency Architecture) and `research/film_analysis.md` Section 6 (Cross-Category Consistency Rules)  
**Folder:** `production/01_Characters/`  
**Status:** draft — applies to all 10 characters (CHAR_001–CHAR_010)

These six cross-shot consistency rules must hold across every still and every image-to-video shot. They are encoded in `character_bible.yaml` (consistency_rules) and enforced at QC before any asset is registered as a Soul ID / Element.

---

## Rule 1 — Skin material (CR-01)

**Plastic family (CHAR_001–CHAR_004, CHAR_008–CHAR_010):** waxy / hard plastic / porcelain skin. Uniform, low subsurface scattering, minimal pore detail. When drift occurs, a melting-looking plastic face reads as mannequin material rather than a broken human face — the artifact becomes the aesthetic.

**Military / scientist (CHAR_005–CHAR_007):** normal human skin texture. Reserved for close-ups where the model can be controlled via low motion strength. Never mixed with waxy plastic on the same character.

**Rule:** Waxy/plastic for family; normal human for military/scientists. Never mixed within a character.

## Rule 2 — Smile logic (CR-02)

**Plastic family only:** permanent, too-wide, painted smile that does not reach the eyes. Eyes slightly too wide. A plastic character must never drop the smile — doing so breaks the diegetic rule and reads as an AI expression error.

**Military / scientist:** grave expression; never smiling.

**Rule:** Permanent, too-wide, painted smile that does not reach the eyes (family only).

## Rule 3 — Color palette (CR-03)

**Town / plastic family:** pastel desert — pastel pink, mint, mustard, desert sand; waxy skin tones (pale, matte, uniform, slightly yellowed).

**Military:** army olive — the only "real" color in a pastel world, visually separating military from plastic.

**Rule:** Pastel desert (pink/mint/mustard/sand) for town and family; army olive for military. No palette drift between generations.

## Rule 4 — Lighting (CR-04)

Harsh midday desert sun with hard shadows and long shadows; warm golden-hour "[placeholder hook]" beat; cool neon dusk / atomic flash for the climax. The atomic flash is the key light for the climax — a brief blinding white pulse that re-lights every face. Key direction and temperature stay constant within a scene.

**Rule:** Harsh midday sun + golden-hour "[placeholder hook]" beat; atomic flash as key light for climax.

## Rule 5 — Era lock (CR-05)

[YEAR] technology and costume only. No flat screens, no modern clothing, no anachronisms. Anachronisms are the fastest way to break the period illusion and expose AI generation. Period tech includes rotary-dial telephone, B&W TV with test pattern, slide rules, clipboards, Geiger counters, dosimeter badges.

**Rule:** [YEAR] technology only (no flat screens, no modern clothing).

## Rule 6 — Seed + reference pairing (CR-06)

(Pillar 3 addition, not in film_analysis.md Section 6.) Every hero shot records its seed and reference images so the shot can be re-generated to match months later. One seed per character (or per archetype for townspeople); do not randomize seeds for character shots. The `front` reference sheet is the canonical anchor uploaded once as the character's Soul ID / Element.

**Rule:** Every hero shot records its seed and reference images so it can be re-generated to match.

---

## film_analysis.md Section 6 mapping

film_analysis.md Section 6 lists five cross-category consistency rules. They map 1:1 to CR-01 through CR-05 above; Pillar 3 adds CR-06 (seed + reference pairing) as the sixth rule.

| film_analysis.md §6 element | Rule | Maps to |
|-----------------------------|------|---------|
| Skin material | Waxy/plastic for family; normal human for military/scientists | CR-01 |
| Color palette | Pastel desert for town/family; olive drab for military | CR-03 |
| Lighting | Harsh midday sun + golden hour "[placeholder hook]" beat; atomic flash as key light for climax | CR-04 |
| Smile logic | Permanent, too-wide, doesn't reach eyes (family only) | CR-02 |
| Era lock | [YEAR] technology only (no flat screens, no modern clothing) | CR-05 |
| (Pillar 3 addition) | Seed + reference pairing per hero shot | CR-06 |

---

## Plastic family SET rule (from Pillar 3)

All four plastic family members (CHAR_001 Anime Production, CHAR_002 Patriarch, CHAR_003 Matriarch, CHAR_004 Daughter) share one material logic — hard plastic/porcelain skin, slightly too-wide eyes, smiles that don't reach the eyes, synchronized blinking at most. They are a **set, not four independent actors**. Register all four as linked Elements before any family shot is animated.
