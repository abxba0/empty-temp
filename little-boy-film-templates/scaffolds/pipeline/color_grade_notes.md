# Color Grade — {{project_title}} 1950s Atomic-Age Look

**Project:** {{project_title}}  
**File:** `production/pipeline/color_grade_notes.md`  
**Phase:** Wave 5 — Phase 5 Editing (color grade)  
**Applies to:** All approved video clips assembled into `{{export_dir}}/final_master.mp4`  
**Implementation reference:** `production/pipeline/assemble_edit.py` (`build_kodachrome_lut`, `apply_color_grade`)

---

## Intent

Unify all I2V clips under a single 1950s Kodachrome/Technicolor atomic-age look. The grade should read as period film stock, not a digital filter: saturated but slightly faded, with warm highlights and teal-ish shadows, anchored to the {{pastel_palette_name}} palette. Film grain, gate weave, and slight chromatic aberration are applied on top to sell 35mm film stock (see Film Stock Effects below).

## Color palette anchors ({{pastel_palette_name}})

| Swatch | Role | Approx. RGB | Approx. Hex |
|--------|------|-------------|-------------|
| {{swatch_1_name}} | {{swatch_1_role}} | {{swatch_1_rgb}} | {{swatch_1_hex}} |
| {{swatch_2_name}} | {{swatch_2_role}} | {{swatch_2_rgb}} | {{swatch_2_hex}} |
| {{swatch_3_name}} | {{swatch_3_role}} | {{swatch_3_rgb}} | {{swatch_3_hex}} |
| {{swatch_4_name}} | {{swatch_4_role}} | {{swatch_4_rgb}} | {{swatch_4_hex}} |
| {{swatch_5_name}} | {{swatch_5_role}} | {{swatch_5_rgb}} | {{swatch_5_hex}} |

Synthetic skin and permanent painted smiles are preserved by the grade; the grade must not desaturate them into natural flesh tones.

## Kodachrome / Technicolor look

- **Saturated but slightly faded:** colors punch past mid-century print limits, but blacks are lifted (fade) and the white point is softened — no crushed blacks, no clipped whites.
- **Warm highlights:** highlights lean toward cream/amber (red lifted relative to blue in the top quarter of the tone range).
- **Teal-ish shadows:** shadows carry a faint blue/cyan tint (blue lifted in the bottom quarter) so the {{shadow_tone}} read cool against warm daylight.
- **Midrange:** gentle S-curve for contrast; pastels stay pastel (no neon shift).

## RGB curve adjustments (precise)

Input → output, 0–255 per channel. Knots listed as (input, output).

### Red channel — warm highlights, lifted shadows

| input | output |
|-------|--------|
| {{red_knot_0_in}} | {{red_knot_0_out}} |
| {{red_knot_1_in}} | {{red_knot_1_out}} |
| {{red_knot_2_in}} | {{red_knot_2_out}} |
| {{red_knot_3_in}} | {{red_knot_3_out}} |
| {{red_knot_4_in}} | {{red_knot_4_out}} |

### Green channel — neutral base, gentle S

| input | output |
|-------|--------|
| {{green_knot_0_in}} | {{green_knot_0_out}} |
| {{green_knot_1_in}} | {{green_knot_1_out}} |
| {{green_knot_2_in}} | {{green_knot_2_out}} |
| {{green_knot_3_in}} | {{green_knot_3_out}} |
| {{green_knot_4_in}} | {{green_knot_4_out}} |

### Blue channel — teal shadows, warm highlights (blue rolled off in brights)

| input | output |
|-------|--------|
| {{blue_knot_0_in}} | {{blue_knot_0_out}} |
| {{blue_knot_1_in}} | {{blue_knot_1_out}} |
| {{blue_knot_2_in}} | {{blue_knot_2_out}} |
| {{blue_knot_3_in}} | {{blue_knot_3_out}} |
| {{blue_knot_4_in}} | {{blue_knot_4_out}} |

**Reading the curves:**
- Black lift of {{black_lift_range}} across channels = the faded film-stock look (NO crushed blacks).
- Blue shadow lift ({{blue_shadow}} vs red {{red_shadow}}) = teal-ish shadows.
- Red highlight lead ({{red_highlight}} vs blue {{blue_highlight}}) = warm highlights / cream whites.
- Soft white point (all channels top out {{white_point_range}}) = no clipping, print-like roll-off.

Apply per-channel via 1D LUT (256 entries) with linear interpolation between knots; identical LUT applied to every clip so all shots match.

## Lighting consistency

- **Harsh {{exterior_lighting}}:** high contrast, strong shadows, warm key — grade preserves punch in desert exteriors ({{exterior_shots}}).
- **Golden hour "{{tomorrow_line}}" beat:** warmer, softer, slightly lower contrast — the countdown / climax shots ({{climax_shots}}) lean further into cream/orange highlights.
- **Interior ({{interior_shots}}):** cooler, moodier; teal shadows carry the dread; warm practicals ({{interior_practicals}}) preserved as small hot spots.
- {{flash_shot}}: the flash itself is a near-white pulse; grade must not clip it to pure #FFFFFF — keep at ~{{flash_white_point}} so the {{pastel_palette_name}} still reads through the flash.

## Film stock effects (applied after the grade)

| Effect | Specification | Purpose |
|--------|---------------|---------|
| **{{film_stock}} film grain** | Additive Gaussian noise, sigma ≈ {{grain_sigma}} (0–255 scale), ~{{grain_opacity}} opacity, coherent per shot, regenerated per frame | Sells film stock; hides minor AI compression/morphing artifacts |
| **Gate weave** | Per-frame random translation ±{{gate_shift}} px and rotation ±{{gate_rotate}}°, linear interpolation, BORDER_REPLICATE edges | Simulates intermittent film-gate registration; period authenticity |
| **Chromatic aberration** | Red channel shifted (+{{ca_shift_x}} px x, +{{ca_shift_y}} px y), blue channel shifted (−{{ca_shift_x}} px x, −{{ca_shift_y}} px y), roll/wrap at edges | Simulates vintage glass / lens imperfection; subtle, not distracting |

**Application order:** color grade → chromatic aberration → gate weave → film grain (grain is the topmost film-stock layer).

## Deliverable

Single unified grade applied to the assembled timeline in `assemble_edit.py`. No per-shot re-grading: every clip passes through the same LUT so SH_001 → SH_0{{shot_count}} reads as one film stock.

---

### LUT implementation note

`assemble_edit.py` builds the LUT in `build_kodachrome_lut()` as a (3, 256) uint8 array (R, G, B curves above) and applies it per-frame via `apply_color_grade`. A binary `.cube` LUT was intentionally **not** generated because no Python interpreter / LUT toolchain is available in this sandbox; the RGB curve knots above are the source of truth and can be exported to a 32×32×32 or 64×64×64 `.cube` file by any color tool (DaVinci Resolve, Premiere, FFmpeg `lut3d`, etc.) when the grade is moved into a graded NLE.
