# Color Grade — [YEAR]s Atomic-Age "Anime Production" Look

**Project:** Anime Production ([LOCATION], [YEAR] atomic-age retro sci-fi short)  
**File:** `production/pipeline/color_grade_notes.md`  
**Phase:** Wave 5 — Phase 5 Editing (color grade)  
**Applies to:** All approved video clips assembled into `data/exports/final_master.mp4`  
**Implementation reference:** `production/pipeline/assemble_edit.py` (`build_kodachrome_lut`, `apply_color_grade`)

---

## Intent

Unify all I2V clips under a single [YEAR]s Kodachrome/Technicolor atomic-age look. The grade should read as period film stock, not a digital filter: saturated but slightly faded, with warm highlights and teal-ish shadows, anchored to the pastel desert palette. Film grain, gate weave, and slight chromatic aberration are applied on top to sell 35mm film stock (see Film Stock Effects below).

## Color palette anchors (pastel desert)

| Swatch | Role | Approx. RGB | Approx. Hex |
|--------|------|-------------|-------------|
| Pastel pink | Plastic family clothing / flesh tones | (244, 164, 174) | #F4A4AE |
| Mint | Interiors, dresses, accents | (152, 223, 193) | #98DFC1 |
| Mustard | Tables, furniture, signage | (222, 174, 73) | #DEAE49 |
| Desert sand | Ground, buildings, uniforms | (210, 180, 140) | #D2B48C |
| Army olive | Military uniforms, signage stencil | (85, 107, 47) | #556B2F |

Waxy plastic skin and permanent painted smiles are preserved by the grade; the grade must not desaturate them into natural flesh tones.

## Kodachrome / Technicolor look

- **Saturated but slightly faded:** colors punch past mid-century print limits, but blacks are lifted (fade) and the white point is softened — no crushed blacks, no clipped whites.
- **Warm highlights:** highlights lean toward cream/amber (red lifted relative to blue in the top quarter of the tone range).
- **Teal-ish shadows:** shadows carry a faint blue/cyan tint (blue lifted in the bottom quarter) so the desert night / bunker interiors read cool against warm daylight.
- **Midrange:** gentle S-curve for contrast; pastels stay pastel (no neon shift).

## RGB curve adjustments (precise)

Input → output, 0–255 per channel. Knots listed as (input, output).

### Red channel — warm highlights, lifted shadows
| input | output |
|-------|--------|
| 0   | 8  |
| 48  | 60 |
| 128 | 132 |
| 196 | 208 |
| 255 | 252 |

### Green channel — neutral base, gentle S
| input | output |
|-------|--------|
| 0   | 8  |
| 48  | 56 |
| 128 | 126 |
| 196 | 200 |
| 255 | 242 |

### Blue channel — teal shadows, warm highlights (blue rolled off in brights)
| input | output |
|-------|--------|
| 0   | 18 |
| 48  | 72 |
| 128 | 130 |
| 196 | 190 |
| 255 | 230 |

**Reading the curves:**
- Black lift of 8–18 across channels = the faded film-stock look (NO crushed blacks).
- Blue shadow lift (18 vs red 8) = teal-ish shadows.
- Red highlight lead (252 vs blue 230) = warm highlights / cream whites.
- Soft white point (all channels top out 230–252) = no clipping, print-like roll-off.

Apply per-channel via 1D LUT (256 entries) with linear interpolation between knots; identical LUT applied to every clip so all shots match.

## Lighting consistency

- **Harsh midday sun:** high contrast, strong shadows, warm key — grade preserves punch in desert exteriors (SH_001, SH_005, SH_009).
- **Golden hour "[placeholder hook]" beat:** warmer, softer, slightly lower contrast — the countdown / climax shots (SH_006, SH_008, SH_011) lean further into cream/orange highlights.
- **Interior (dinner, bunker):** cooler, moodier; teal shadows carry the dread; warm practicals (TV test pattern, instrument glow) preserved as small hot spots.
- Atomic flash (SH_09 horizon): the flash itself is a near-white pulse; grade must not clip it to pure #FFFFFF — keep at ~245–250 so the pastel desert still reads through the flash.

## Film stock effects (applied after the grade)

| Effect | Specification | Purpose |
|--------|---------------|---------|
| **35mm film grain** | Additive Gaussian noise, sigma ≈ 6 (0–255 scale), ~2–4% opacity, coherent per shot, regenerated per frame | Sells film stock; hides minor AI compression/morphing artifacts |
| **Gate weave** | Per-frame random translation ±1.0 px and rotation ±0.35°, linear interpolation, BORDER_REPLICATE edges | Simulates intermittent film-gate registration; period authenticity |
| **Chromatic aberration** | Red channel shifted (+1 px x, +0.6 px y), blue channel shifted (−1 px x, −0.6 px y), roll/wrap at edges | Simulates vintage glass / lens imperfection; subtle, not distracting |

**Application order:** color grade → chromatic aberration → gate weave → film grain (grain is the topmost film-stock layer).

## Deliverable

Single unified grade applied to the assembled timeline in `assemble_edit.py`. No per-shot re-grading: every clip passes through the same LUT so SH_001 → SH_012 reads as one film stock.

---

### LUT implementation note

`assemble_edit.py` builds the LUT in `build_kodachrome_lut()` as a (3, 256) uint8 array (R, G, B curves above) and applies it per-frame via `apply_color_grade`. A binary `.cube` LUT was intentionally **not** generated because no Python interpreter / LUT toolchain is available in this sandbox; the RGB curve knots above are the source of truth and can be exported to a 32×32×32 or 64×64×64 `.cube` file by any color tool (DaVinci Resolve, Premiere, FFmpeg `lut3d`, etc.) when the grade is moved into a graded NLE.
