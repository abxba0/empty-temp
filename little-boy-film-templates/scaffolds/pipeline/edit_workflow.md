# Edit Workflow — {{project_title}} Phase 5 Editing

**Project:** {{project_title}}  
**File:** `production/pipeline/edit_workflow.md`  
**Phase:** Wave 5 — Phase 5 Editing  
**Assembly script:** `production/pipeline/assemble_edit.py`  
**Color grade:** `production/pipeline/color_grade_notes.md`  
**Sound mix:** `production/pipeline/sound_mix_cues.md`  
**Source cues:** {{sound_cue_sheet}}, {{higgsfield_guide}} Section 5 Phase 5 & Phase 6

---

## Purpose

Assemble the approved I2V video clips into the locked picture and final master for {{project_title}}. This workflow runs **after** the credit gate opens (all stills QC-passed, animatic approved, stills registered as Soul IDs / Elements) and after video I2V clips have been generated and QC-passed. It is editing-only — no video is generated here.

## Prerequisites (credit gate)

Before any clip enters the timeline, confirm:

- [ ] All MVP stills pass QC (`qc_checklist.md`, all YES-blockers resolved)
- [ ] All {{storyboard_keyframes}} storyboard keyframes pass QC and are exported as PNG
- [ ] Free 2D animatic approved (~{{animatic_target_runtime}}, CapCut / DaVinci Resolve)
- [ ] All approved stills upscaled to {{resolution_hero}} and registered as Soul ID / Element
- [ ] **GATE OPEN** — video I2V generation permitted
- [ ] Each shot's selected take is status `video_generated` and `qc_passed = true` in `{{shot_status_csv}}`

**Credit gate reminder:** Only edit clips that passed video QC. Rejected takes (`{{rejected_take_suffix}}`) and unapproved clips never enter the timeline. The `{{anchor_take_suffix}}` take per shot is the one locked into the cut.

---

## Step 1 — Assemble selects in the timeline

**Tools:** DaVinci Resolve (free), Adobe Premiere, or CapCut. The `assemble_edit.py` script reproduces this plan programmatically via moviepy/FFmpeg.

1. Create a {{target_width}}×{{target_height}}, {{target_fps}} fps, {{target_aspect}} timeline.
2. Import the approved keep takes (`{{anchor_take_suffix}}`) for every shot.
3. Place clips on the timeline in shot order:

   SH_001 → SH_0{{shot_count}} (Opening Establishing → End Fade to White)

   | Shot | Scene | Type | Duration (s) |
   |------|-------|------|--------------|
   {{shot_table_rows}}

   Target runtime ≈ {{animatic_target_runtime}}, matching the approved animatic.
4. Match each clip's duration to its `animatic_duration_s` in `{{shot_status_csv}}` (trim handles, don't stretch).

---

## Step 2 — Cut on action; cross-dissolves to hide morphing

AI video morphs over long durations (per {{higgsfield_guide}} §4.5). Defense:

- **Cut on action:** cut mid-movement (a head turn, a wave, a flash pulse) so the eye follows the action across the edit and doesn't notice temporal drift between takes.
- **Keep clips short:** {{default_duration_s}}–{{max_clip_duration_s}}s per clip, matching the animatic durations.
- **Cross-dissolves between takes:** apply a ~{{dissolve_duration}} s cross-dissolve at every cut to hide AI morphing and stitch temporally incoherent takes into one continuous shot. Use hard cuts only where the action is strong enough to carry it.

In `assemble_edit.py`: each clip gets `crossfadein`/`crossfadeout` of `DISSOLVE_DURATION` ({{dissolve_duration}} s), concatenated with `method="compose"`.

---

## Step 3 — Apply color grade, grain, gate weave, chromatic aberration

Apply a single unified grade to the entire timeline so all {{shot_count}} shots read as one film stock.

**Color grade** — see `color_grade_notes.md`:
- 1950s Kodachrome/Technicolor look: saturated but slightly faded (lifted black, softened white point).
- Warm highlights (red lifted in brights → cream/amber whites).
- Teal-ish shadows (blue lifted in darks).
- {{pastel_palette_name}} anchors: {{pastel_palette_list}}.
- {{exterior_lighting_grade}} for exteriors; golden hour warmth for the "{{tomorrow_line}}" beat; cooler interiors ({{interior_shots}}) with teal shadows.

**Film stock effects** (applied after the grade, in order):
1. Chromatic aberration — red channel +{{ca_shift_x}} px x / +{{ca_shift_y}} px y; blue channel −{{ca_shift_x}} px x / −{{ca_shift_y}} px y (subtle vintage glass).
2. Gate weave — per-frame random translation ±{{gate_shift}} px, rotation ±{{gate_rotate}}° (intermittent film-gate registration).
3. Film grain — additive Gaussian noise, sigma ≈ {{grain_sigma}}, ~{{grain_opacity}} opacity, regenerated per frame.

In `assemble_edit.py`: `build_kodachrome_lut()` → `apply_color_grade()` → `film_stock_transform()` (grade → aberration → weave → grain) via `clip.fl_image()`.

---

## Step 4 — Insert titles and "{{tomorrow_line}}" countdown graphics

1. **Title card** — "{{title_text}}" in 1950s atomic typography, warm pastel cream ({{title_color}}) with brown stroke, centered, ~{{title_duration}} s over the head of the timeline.
2. **Countdown graphic** — "{{tomorrow_line}}" with a ticker/bomb-style countdown, overlaid on {{countdown_shot}} and held into the tail / SH_0{{shot_count}} end.
3. Titles are composited over the graded timeline, not baked into individual shots, so the grade stays uniform.

In `assemble_edit.py`: `title_clip("{{title_text}}")` and `countdown_graphic("{{tomorrow_line}}")` composited via `CompositeVideoClip`.

---

## Step 5 — Layer sound: VO, sound design, score

See `sound_mix_cues.md` and {{sound_cue_sheet}} (cue table {{cue_id_range}}).

Build the mix in four layers:

1. **Ambience bed** — {{ambience_primary}} under everything; {{ambience_secondary}} under interiors ({{interior_cue_shots}}).
2. **Beat cues** — {{beat_primary}} (periodic, low), {{beat_secondary}} ({{countdown_shot}}), {{beat_tertiary}} ({{beat_tertiary_duration}} mute before {{climax_shot}}), {{beat_quaternary}} ({{climax_shot}}).
3. **Score** — {{score_cheerful}} under cheerful shots ({{cheerful_shots}}); {{score_dread}} under dread shots ({{dread_shots}}). Never both at full volume on the same shot.
4. **Dialogue** — {{dialogue_primary}} in {{dialogue_tone}}, upfront, lip-synced to fixed synthetic smiles.

Voiceover is recorded separately ({{dialogue_source}}) and lip-synced via {{platform}} audio-driven animation or a post-production lip-sync tool before mixing.

---

## Step 6 — Mix and master; export final master

1. Balance: ambience lowest, beat punchy but sparse, score under picture, dialogue upfront.
2. Check that {{dread_signal_1}} / {{dread_signal_2}} don't mask dialogue; duck score under dialogue.
3. Mix bus: light glue compression, gentle high-shelf, low-cut below {{low_cut_hz}} Hz on non-LFE elements.
4. Master: true-peak limiter ceiling {{true_peak_ceiling}} dBTP; integrated loudness ≈ {{loudness_target}} LUFS; no clipping.
5. QC on headphones and one consumer speaker set; confirm dialogue intelligibility and dread impact.
6. Export **`{{export_dir}}/final_master.mp4`** (H.264 + {{audio_codec}} {{audio_sample_rate}}) by `assemble_edit.py`. Archive a {{audio_master_format}} audio master alongside for deliverables.

`assemble_edit.py --execute` renders the master; `--dry-run` (default) prints the edit plan without writing media.

---

## Step 7 — Update shot status

On successful render, `assemble_edit.py` updates `{{shot_status_csv}}`:

- For every edited shot: `status` → `edited`
- `final_master_path` → `{{export_dir}}/final_master.mp4`

Shots not approved for edit (status ≠ `video_generated`, or `qc_passed` false) are left untouched — reinforcing the credit gate: only QC-passed clips reach the master.

---

## Do not edit

Do not modify {{protected_paths}}. All Wave 5 editing artifacts live under `production/pipeline/`:

- `assemble_edit.py` — editing assembly CLI
- `color_grade_notes.md` — 1950s atomic-age color grade spec
- `sound_mix_cues.md` — sound mixing documentation
- `edit_workflow.md` — this workflow
