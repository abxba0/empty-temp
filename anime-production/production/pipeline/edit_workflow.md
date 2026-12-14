# Edit Workflow — "Anime Production" Phase 5 Editing

**Project:** Anime Production — [LOCATION], [YEAR] atomic-age retro sci-fi short  
**File:** `production/pipeline/edit_workflow.md`  
**Phase:** Wave 5 — Phase 5 Editing  
**Assembly script:** `production/pipeline/assemble_edit.py`  
**Color grade:** `production/pipeline/color_grade_notes.md`  
**Sound mix:** `production/pipeline/sound_mix_cues.md`  
**Source cues:** `production/05_Video_Motion_Notes/sound_cue_sheet.md`, `research/higgsfield_guide.md` Section 5 Phase 5 & Phase 6

---

## Purpose

Assemble the approved I2V video clips into the locked picture and final master for "Anime Production." This workflow runs **after** the credit gate opens (all stills QC-passed, animatic approved, stills registered as Soul IDs / Elements) and after video I2V clips have been generated and QC-passed. It is editing-only — no video is generated here.

## Prerequisites (credit gate)

Before any clip enters the timeline, confirm:

- [ ] All MVP stills pass QC (`qc_checklist.md`, all YES-blockers resolved)
- [ ] All 8 storyboard keyframes pass QC and are exported as PNG
- [ ] Free 2D animatic approved (~36–40 s, CapCut / DaVinci Resolve)
- [ ] All approved stills upscaled to 2K and registered as Soul ID / Element
- [ ] **GATE OPEN** — video I2V generation permitted
- [ ] Each shot's selected take is status `video_generated` and `qc_passed = true` in `production/shot_status.csv`

**Credit gate reminder:** Only edit clips that passed video QC. Rejected takes (`_REF`) and unapproved clips never enter the timeline. The `_ANCHOR` take per shot is the one locked into the cut.

---

## Step 1 — Assemble selects in the timeline

**Tools:** DaVinci Resolve (free), Adobe Premiere, or CapCut. The `assemble_edit.py` script reproduces this plan programmatically via moviepy/FFmpeg.

1. Create a 1920×1080, 24 fps, 16:9 timeline.
2. Import the approved keep takes (`_ANCHOR`) for every shot.
3. Place clips on the timeline in shot order:

   **SH_001 → SH_012** (Opening Establishing → End Fade to White)

   | Shot | Scene | Type | Duration (s) |
   |------|-------|------|--------------|
   | SH_001 | Opening Establishing | WS | 6 |
   | SH_002 | Porch (Anime Production portrait) | MS | 4 |
   | SH_003 | Dinner Table | MS | 5 |
   | SH_004 | Officer Close-up | ECU | 4 |
   | SH_005 | Checkpoint / Main Street | WS | 5 |
   | SH_006 | Observation Bunker / countdown object | MS | 4 |
   | SH_007 | TV Test Pattern | ECU | 3 |
   | SH_008 | Lemonade Close-up | ECU | 4 |
   | SH_009 | Horizon Atomic Flash | WS | 3 |
   | SH_010 | Countdown Graphic | ECU | 4 |
   | SH_011 | Family Reaction | MS | 4 |
   | SH_012 | End Fade to White | WS | 3 |

   Target runtime ≈ 36–40 s, matching the approved animatic.
4. Match each clip's duration to its `animatic_duration_s` in `shot_status.csv` (trim handles, don't stretch).

---

## Step 2 — Cut on action; cross-dissolves to hide morphing

AI video morphs over long durations (per `higgsfield_guide.md` §4.5). Defense:

- **Cut on action:** cut mid-movement (a head turn, a wave, a flash pulse) so the eye follows the action across the edit and doesn't notice temporal drift between takes.
- **Keep clips short:** 4–6 s per clip, matching the animatic durations.
- **Cross-dissolves between takes:** apply a ~0.5 s cross-dissolve at every cut to hide AI morphing and stitch temporally incoherent takes into one continuous shot. Use hard cuts only where the action is strong enough to carry it.

In `assemble_edit.py`: each clip gets `crossfadein`/`crossfadeout` of `DISSOLVE_DURATION` (0.5 s), concatenated with `method="compose"`.

---

## Step 3 — Apply color grade, grain, gate weave, chromatic aberration

Apply a single unified grade to the entire timeline so all 12 shots read as one film stock.

**Color grade** — see `color_grade_notes.md`:
- [YEAR]s Kodachrome/Technicolor look: saturated but slightly faded (lifted black, softened white point).
- Warm highlights (red lifted in brights → cream/amber whites).
- Teal-ish shadows (blue lifted in darks).
- Pastel desert palette anchors: pastel pink, mint, mustard, desert sand, army olive.
- Harsh midday sun for exteriors; golden hour warmth for the "[placeholder hook]" beat; cooler interiors (dinner, bunker) with teal shadows.

**Film stock effects** (applied after the grade, in order):
1. Chromatic aberration — red channel +1 px x / +0.6 px y; blue channel −1 px x / −0.6 px y (subtle vintage glass).
2. Gate weave — per-frame random translation ±1.0 px, rotation ±0.35° (intermittent film-gate registration).
3. Film grain — additive Gaussian noise, sigma ≈ 6, ~2–4% opacity, regenerated per frame.

In `assemble_edit.py`: `build_kodachrome_lut()` → `apply_color_grade()` → `film_stock_transform()` (grade → aberration → weave → grain) via `clip.fl_image()`.

---

## Step 4 — Insert titles and "[placeholder hook]" countdown graphics

1. **Title card** — "ANIME PRODUCTION" in [YEAR]s atomic typography, warm pastel cream (#F5E6D3) with brown stroke, centered, ~3 s over the head of the timeline.
2. **Countdown graphic** — "[PLACEHOLDER HOOK]" with a ticker/bomb-style countdown, overlaid on SH_010 (countdown object) and held into the tail / SH_012 end.
3. Titles are composited over the graded timeline, not baked into individual shots, so the grade stays uniform.

In `assemble_edit.py`: `title_clip("ANIME PRODUCTION")` and `countdown_graphic("[PLACEHOLDER HOOK]")` composited via `CompositeVideoClip`.

---

## Step 5 — Layer sound: VO, sound design, score

See `sound_mix_cues.md` and `sound_cue_sheet.md` (cue table SC-01…SC-18).

Build the mix in four layers:

1. **Ambience bed** — desert wind under everything; [YEAR]s radio hum/static under interiors (SH_003 dinner, SH_006 countdown object).
2. **Beat cues** — Civil Defense siren (periodic, low), countdown beep (SH_006), pre-flash silence (1 s mute before SH_008), atomic rumble (SH_008).
3. **Score** — theremin / music-box under cheerful shots (SH_001, SH_002, SH_003, SH_005); lush strings under dread shots (SH_004, SH_007, SH_008). Never both at full volume on the same shot.
4. **Dialogue** — period announcer + family lines in unnervingly cheerful plastic tones, upfront, lip-synced to fixed plastic smiles.

Voiceover is recorded separately (ElevenLabs or similar) and lip-synced via Higgsfield audio-driven animation or a post-production lip-sync tool before mixing.

---

## Step 6 — Mix and master; export final master

1. Balance: ambience lowest, beat punchy but sparse, score under picture, dialogue upfront.
2. Check that siren / rumble don't mask dialogue; duck score under dialogue.
3. Mix bus: light glue compression, gentle high-shelf, low-cut below 40 Hz on non-LFE elements.
4. Master: true-peak limiter ceiling −1.0 dBTP; integrated loudness ≈ −16 to −14 LUFS; no clipping.
5. QC on headphones and one consumer speaker set; confirm dialogue intelligibility and dread impact.
6. Export **`data/exports/final_master.mp4`** (H.264 + AAC 48 kHz) by `assemble_edit.py`. Archive a WAV 48 kHz/24-bit audio master alongside for deliverables.

`assemble_edit.py --execute` renders the master; `--dry-run` (default) prints the edit plan without writing media.

---

## Step 7 — Update shot status

On successful render, `assemble_edit.py` updates `production/shot_status.csv`:

- For every edited shot: `status` → `edited`
- `final_master_path` → `data/exports/final_master.mp4`

Shots not approved for edit (status ≠ `video_generated`, or `qc_passed` false) are left untouched — reinforcing the credit gate: only QC-passed clips reach the master.

---

## Do not edit

Do not modify `research/`, `BLUEPRINT.md`, or `production/credit_gate.md`. All Wave 5 editing artifacts live under `production/pipeline/`:

- `assemble_edit.py` — editing assembly CLI
- `color_grade_notes.md` — [YEAR]s atomic-age color grade spec
- `sound_mix_cues.md` — sound mixing documentation
- `edit_workflow.md` — this workflow
