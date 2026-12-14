# PHASE 3: ASSET-LOCKING & STORYBOARD MATRIX (STILLS ONLY)
## "Anime Production" by @mixingburrito1329 — Higgsfield.ai (Soul Cinema / Cinema Studio)

**Film premise:** [LOCATION], [YEAR]. Army-built desert town filled with smiling plastic families. [placeholder hook].
**Platform:** Higgsfield AI — Soul Cinema / Cinema Studio. Image mode for stills, then image-to-video.
**Constraint:** LOW-CREDIT. ZERO video credits in this phase. Still images only.
**Status:** Documentation only — no images or video generated.

**Source of truth:** `/workspace/app/anime-production/research/phase1_autopsy.md`
- Visual DNA & cinematography: Phase 1 §2 (film stock, lens grammar, lighting, color palette, framing)
- Consistency architecture: Phase 1 §3 (characters §3.1, environments §3.2, props §3.3, cross-cut locks §3.4)
- Craft rules: Phase 1 "Craft Rules" (lock look before animating; short clips; Elements/Soul IDs + shot bible)

---

## PART A — BASE ELEMENTS (FOLDERS 01–03): ANCHOR STILLS

Anchor stills are generated first on neutral/clean backgrounds so each element can be locked as a reusable Element / Soul ID and later composited into storyboard scenes in Cinema Studio Image Mode. Zero video credits — stills only.

**Anchor criteria (every row):**
- Neutral / clean background (sand, sky, seamless backdrop, or empty interior) so the element isolates cleanly for compositing.
- Full body OR clear, unobstructed face (depending on asset type) — readable identity at 1K–2K.
- Consistent lighting direction & temperature matching Phase 1 §2.3 (harsh desert sun, warm highlights, hard shadows).
- Shot once, locked as Soul ID / Element, reused via character reference + style reference across all storyboard frames.

### Part A table — Base elements to generate

| Element ID | Folder | Asset Name | Description | Recommended Higgsfield Image Model | Draft Resolution | Prompt Source File | Consistency Lock (Soul ID / style reference) | Credit Cost Tier |
|---|---|---|---|---|---|---|---|---|
| CHAR_001 | 01_Characters | Anime Production (protagonist portrait) | Knickerbockers/short pants, cowlick haircut, oversized painted smile, waxy plastic skin, front-on [YEAR]s family-portrait pose | Soul Cinema | 2K (2048x2048) | research/phase1_autopsy.md §3.1, §2.4 | Soul ID: CHAR_001_AnimeProduction (pending anchor generation); style ref: §2.1 Kodachrome/Technicolor, waxy skin, permanent smile | Low |
| CHAR_002 | 01_Characters | Plastic Father | Mid-century suit, tie, optional fedora, waxy skin, permanent broadcast-announcer smile, grave-cheerful authority | Soul Cinema | 2K | research/phase1_autopsy.md §3.1, §2.4 | Soul ID: CHAR_002_PlasticFather; style ref: §2.1 Kodachrome, shared plastic-family material logic with CHAR_001/003/004 | Low |
| CHAR_003 | 01_Characters | Plastic Mother | [YEAR]s house dress, apron, pearls, coiffed hair, waxy skin, permanent smile, domestic perfection | Soul Cinema | 2K | research/phase1_autopsy.md §3.1, §2.4 | Soul ID: CHAR_003_PlasticMother; style ref: shared plastic-family set with CHAR_001/002/004 | Low |
| CHAR_004 | 01_Characters | Plastic Sister | Poodle skirt/dress, bobby socks, ribbon, waxy skin, holds doll or lemonade glass | Soul Cinema | 2K | research/phase1_autopsy.md §3.1, §3.3 | Soul ID: CHAR_004_PlasticSister; style ref: shared plastic-family set | Low |
| CHAR_005 | 01_Characters | Army Officer ("real" human) | Olive-drab uniform, peaked cap, sunglasses, crisp creases, normal human skin, grave expression; the only non-plastic figure | FLUX.2 Pro | 2K | research/phase1_autopsy.md §3.1, §2.4 | Soul ID: CHAR_005_ArmyOfficer; style ref: normal skin texture (contrast vs plastic), army olive palette | Low |
| CHAR_006 | 01_Characters | Army MP / Scientist | MP: helmet, rifle, checkpoint stance. OR Scientist: white shirt, tie, slide rule, clipboard. Normal human skin, observational framing | FLUX.2 Pro | 2K | research/phase1_autopsy.md §3.1, §3.3 | Soul ID: CHAR_006_MPScientist; style ref: normal skin, military/scientific restraint | Low |
| ENV_001 | 02_Environments | Desert town establishing (wide) | Army-built desert town, radial/grid plan, identical pastel ranch homes, white picket fences, Quonset huts, guard tower, barbed wire, desert at frame edges | FLUX.2 Pro | 2K | research/phase1_autopsy.md §3.2, §2.1 | Style ref: §2.1 Kodachrome/Technicolor, §2.4 pastel desert palette (sand, mint, pink, mustard) | Med |
| ENV_002 | 02_Environments | Model home interior (kitchen/living room) | Formica table, rotary phone, TV with test pattern, pastel furniture, no condensation, no crumbs, plastic perfection | Soul Cinema | 2K | research/phase1_autopsy.md §3.2, §2.1 | Style ref: §2.1 warm interior practicals (TV glow), §2.4 pastel interior accents | Low |
| ENV_003 | 02_Environments | Main Street | Streetlights, bunting, "Welcome to [town]" sign, empty sidewalks, military convoy, identical tract homes, long golden-hour shadows | FLUX.2 Pro | 2K | research/phase1_autopsy.md §3.2, §2.3 | Style ref: §2.3 golden-hour "[placeholder hook]" beat, long shadows, army olive convoy | Med |
| ENV_004 | 02_Environments | Army base perimeter | Guard tower, checkpoint, "RESTRICTED AREA" stencil sign, barbed wire, desert beyond the fence | FLUX.2 Pro | 2K | research/phase1_autopsy.md §3.2, §2.4 | Style ref: army olive vs pastel tension, harsh dusk lighting | Low |
| ENV_005 | 02_Environments | Observation bunker | Concrete, sandbags, periscopes, lead glass, instrumentation, chalkboards with yield estimates, scientists watching | FLUX.2 Pro | 2K | research/phase1_autopsy.md §3.2 | Style ref: cool bunker interior, §2.3 practicals (instrument glow) | Low |
| PROP_001 | 03_Props | "[placeholder hook]" countdown object | Ticker / bomb-style countdown graphic / Civil Defense siren — structural spine, graphic motion done in post | Nano Banana | 2K | research/phase1_autopsy.md §3.3 | Style ref: atomic-age graphic, §2.4 flash white accents | Low |
| PROP_002 | 03_Props | Military signage | "RESTRICTED AREA," Civil Defense "Duck and Cover" pamphlets, checkpoint signs — olive-drab stencil typography | Nano Banana | 1K | research/phase1_autopsy.md §3.3 | Style ref: §2.4 army olive, stencil type, contrasts pastel | Low |
| PROP_003 | 03_Props | Atomic-age decor (starburst clock) | Mid-century starburst wall clock, atom motifs — recurs in town and home, ties family to the bomb | Nano Banana | 2K | research/phase1_autopsy.md §3.3, §2.4 | Style ref: §2.4 mustard/mint accents, atomic-age motif | Low |
| PROP_004 | 03_Props | Plastic family accessory | Doll, toy truck, lemonade glass, picnic basket, checkered tablecloth — no condensation, no crumbs, reads as molded plastic | Nano Banana | 1K | research/phase1_autopsy.md §3.3 | Style ref: waxy/plastic material logic matching CHAR_001–004 | Low |

**Model notes:**
- **Soul Cinema** — Higgsfield character-persistence model; use for the four plastic family members so they read as one locked set.
- **FLUX.2 Pro** — high photographic fidelity; use for real-human military/scientist skin and wide architecture plates.
- **Nano Banana** — strong object precision and material control; use for props and atomic-age decor.

**Resolution notes:** 2K (2048x2048) for hero faces, wide environment plates, and macro props where detail matters; 1K (1024x1024) for small accessory/signage props. All anchors are still images — 0 video credits.

---

## PART B — COMPOSITE STORYBOARD KEYFRAMES (FOLDER 04)

Eight-frame visual storyboard. Each frame composites locked Part A elements into a scene. Focal lengths, apertures, blocking, and lighting follow Phase 1 §2.2–§2.5. Zero video credits — still keyframes only for the animatic.

### Part B table — Storyboard keyframes

| Frame # | Scene | Shot Type | Focal Length | Aperture | Blocking (where characters stand) | Elements Used (from Part A) | Lighting | Mood | Composition Notes |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Opening desert town establishing | WS | 24mm | f/8 | Town center, guard tower at left perimeter, military convoy rolling down Main Street, desert encroaching at frame edges | ENV_001, PROP_002 | Harsh midday desert sun, hard shadows, warm highlight roll-off | Eerie perfection, isolation | Identical pastel tract homes, radial plan, "Welcome" sign; wide angle exaggerates flatness and uniformity (Phase 1 §2.2) |
| 2 | Anime Production protagonist portrait | ECU | 85mm | f/2.8 | Centered front-on, slight 3/4 turn, cowlick visible, painted smile filling lower frame | CHAR_001 | Hard desert sunlight, warm highlights on waxy skin, deep shadow under brow | Innocent but uncanny | Smile seam legible, Kodachrome grain, eyes don't smile; front-on symmetrical family-portrait framing (Phase 1 §2.5) |
| 3 | Plastic family dinner table | MS | 35mm | f/5.6 | Family seated around Formica table: father at head, mother left, boy right, sister foreground holding lemonade; symmetrical, centered | CHAR_001, CHAR_002, CHAR_003, CHAR_004, ENV_002, PROP_004 | Practical test-pattern TV glow + warm overhead interior light, no fill | Broadcast-cheerful, frozen | Formica table, rotary phone, test-pattern TV in background; no crumbs/condensation; plastic smiles permanent (Phase 1 §3.4) |
| 4 | Army officer close-up | ECU | 85mm | f/2.8 | Officer off-center in profile/3/4, sunglasses, grave expression, normal skin contrasting with plastic world | CHAR_005, ENV_004 | Harsh olive-drab rim light, high contrast, cool military tone vs warm desert | Dread, real-human contrast | Lower, off-center observational framing (Phase 1 §2.5); only "real" human in a fake world |
| 5 | Main Street with plastic townspeople | WS | 28mm | f/8 | Street center down the road; plastic families waving from porches both sides, bunting overhead, empty sidewalks | ENV_003, CHAR_006, PROP_002 | Golden-hour "[placeholder hook]" beat, long shadows stretching across Main Street, warm desert orange | Surreal symmetry, ticking clock | Identical pastel homes repeating, military convoy, "Welcome to [town]" sign; 28mm keeps group readable (Phase 1 §2.2) |
| 6 | Countdown object on table | ECU | 100mm macro | f/11 | Countdown ticker centered on Formica table, plastic hand (gloved) resting beside it, shallow depth | PROP_001, PROP_004 | Countdown-bulb practical light, hard directional shadow, warm interior | Ticking dread, structural spine | Macro detail on countdown digits; graphic motion/zoom done in post (Phase 1 §2.6); ticking clock spine |
| 7 | Army base at dusk | WS | 35mm | f/5.6 | Perimeter guard tower center, MPs at checkpoint left, barbed wire foreground, desert beyond fence right | ENV_004, CHAR_006 | Neon dusk cyan-blue vs warm desert orange, army olive uniforms | Boundary, tension | Olive drab counterpoint to pastel town; checkpoint as threshold between fake town and real desert (Phase 1 §3.2) |
| 8 | The big day hint / atomic flash | WS | 24mm | f/8 | Horizon centered, mushroom-cloud silhouette or flash over distant test site, town silhouetted in foreground, families frozen | ENV_001, ENV_004 | Atomic flash white key light, blown-out desert highlights, re-lights every face | Climax dread | Flash as key light (Phase 1 §2.3); smiles still intact; silence before flash; climax sound + light + unchanging expression |

**Shot-type key:** WS = wide shot, MS = medium shot, ECU = extreme close-up.
**Focal-length grammar (Phase 1 §2.2):** 24–28mm wide establishing, 35–50mm medium groups, 85mm+ close-ups, 100mm macro for props/details.
**Consistency rule:** same focal-length family per shot type across cuts; plastic families front-on/symmetrical, military off-center/observational.

---

## PART C — HOW TO COMPOSITE IN CINEMA STUDIO IMAGE MODE (STILLS ONLY)

Step-by-step workflow. Zero video credits at every step.

### Step 1 — Generate anchor stills first (neutral backgrounds)
Generate each Part A element (CHAR_001–006, ENV_001–005, PROP_001–004) on a neutral/clean background:
- Characters: full body or clear face against seamless backdrop / open desert sky.
- Environments: clean plate with neutral sky/sand so elements can be layered in later.
- Props: isolated on clean surface with consistent lighting direction.
Use the recommended model and resolution from Part A. Record prompt, seed, and reference image per asset (Phase 1 §3.4, item 6).

### Step 2 — Save each as a Soul ID / Element
- Save every anchor still as a persistent Element / Soul ID in Higgsfield (character reference image + identity locking + consistent seed).
- The four plastic family members share ONE material logic (waxy/plastic skin, too-wide eyes, permanent painted smile) — they are a set, not four independent actors (Phase 1 §3.1).
- Military/scientist elements keep normal human skin and army-olive palette — the only "real" humans.

### Step 3 — Use Image Mode to composite elements into storyboard scenes
- Open Cinema Studio Image Mode.
- Composite locked Part A elements onto environment plates per Part B Frame # 1–8.
- Match lighting direction, temperature, and contrast between the composited element and the plate (Phase 1 §2.3): harsh directional sun for desert scenes, warm interior practicals for the dinner table, neon dusk for the base perimeter.
- Apply blocking from Part B: where each character stands, shot type, and framing rule (plastic = front-on/symmetrical; military = off-center/observational).

### Step 4 — Specify focal length, aperture, blocking per frame
- Enter the Part B values per frame: focal length (24/28/35/85/100mm), aperture (f/2.8–f/11), shot type (WS/MS/ECU), blocking description.
- Keep the same focal-length family per shot type across all frames so the camera body never appears to change (Phase 1 §2.2 consistency rule).
- Depth of field follows aperture: f/2.8 for ECU portraits (isolated subject), f/8–f/11 for WS and macro props (deep focus).

### Step 5 — Lock style reference across all frames
- Apply one style reference to every keyframe: [YEAR]s Kodachrome/Technicolor emulation (Phase 1 §2.1) — saturated faded pastels, warm highlight roll-off, deep crunching shadows, 35mm grain, slight chromatic aberration, halation.
- Lock the color palette (Phase 1 §2.4): pastel pink/mint/mustard/sand for town & family; army olive for military; waxy skin tones for plastic family; flash white for the atomic climax.
- Lock era details (Phase 1 §3.4, item 5): [YEAR]s tech only — rotary phone, test-pattern TV, slide rules, no flat screens or modern clothing.

### Step 6 — Export keyframes as PNG for animatic
- Export all eight keyframes as PNG (lossless, no compression artifacts) for the animatic.
- File naming convention: `AP_F01_<scene>_<shot type>_<focal>mm.png` (e.g., `AP_F01_OpeningTown_WS_24mm.png`).
- Record seed + style reference + Soul IDs per frame in the shot bible so any frame can be re-generated to match later (Phase 1 §3.4, item 6; craft rule 4).
- These PNG keyframes feed image-to-video (I2V) in Phase 4 — NOT in this phase.

---

### Credit budget (this phase)
- Still images only. Zero video credits.
- Tier summary from Part A: Low-tier (most characters, props, interiors, perimeter/bunker), Med-tier (wide establishing plates ENV_001, ENV_003 that typically need more composition iterations).
- Recommended credit cap: generate anchors once, lock as Soul IDs, reuse via reference — do not re-generate hero shots after style lock (Phase 1 craft rule 1).

---

**Next phase:** Phase 4 — image-to-video (I2V) from these locked PNG keyframes using Soul Cinema / Cinema Studio motion controls, 4–6s clips, low motion strength for plastic figures (Phase 1 §2.6, §4.1).

**File:** `/workspace/app/anime-production/production/04_Storyboard_Keyframes/storyboard_matrix.md`
