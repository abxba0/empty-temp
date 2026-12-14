# Animatic Assembly Instructions — "Anime Production" (Free 2D Animatic, Zero Video Credits)

**Project:** Anime Production — [LOCATION], [YEAR] army-built desert town, smiling plastic families, "[placeholder hook]."
**Platform:** Higgsfield AI — Soul Cinema / Cinema Studio
**Folder:** `production/04_Storyboard_Keyframes/`
**Status:** Wave 3, Sub-task 2 — documentation only. No images or video generated here.
**Source of truth:** `research/phase4_roadmap.md` Part 3 (Free 2D Animatic Test), `production/04_Storyboard_Keyframes/storyboard_matrix.md` Part B (8 keyframes), `production/04_Storyboard_Keyframes/shot_bible.yaml` (durations), `production/05_Video_Motion_Notes/sound_cue_sheet.md` (sound design)

---

## Purpose

Build a free 2D animatic from the 8 approved storyboard keyframes (PNG) to validate pacing, shot duration, and emotional tension **before spending a single Higgsfield video credit**. The animatic simulates image-to-video (I2V) motion using Ken Burns camera moves on stills.

**Rule:** Zero video credits. Stills only. If a shot feels wrong, iterate on the still — never generate video to fix it.

---

## Prerequisites

Before opening the NLE, confirm:

- [ ] All 8 storyboard keyframes exist as PNG in `production/04_Storyboard_Keyframes/` (lossless export per storyboard_matrix.md Part C, Step 6).
- [ ] All 8 keyframes have passed QC (`qc_checklist.md`) — plastic skin, painted smile, era lock, palette, lighting, no seams, clean human anatomy.
- [ ] `sound_cue_sheet.md` (`production/05_Video_Motion_Notes/`) is ready with the sound design cue sheet.
- [ ] Shot durations confirmed against `shot_bible.yaml` (see duration table below).

Naming convention for keyframes: `AP_F01_<scene>_<shot type>_<focal>mm.png` (e.g., `AP_F01_OpeningTown_WS_24mm.png`).

---

## Tools (Free)

| Tool | Best for |
|------|----------|
| **CapCut** (desktop or mobile) | Fastest animatic assembly; quick Ken Burns and sound layering |
| **DaVinci Resolve** (free version) | More control for multi-layer sound design and mixing |
| **Alternative:** iMovie, Shotcut, OpenShot | Any free NLE that supports stills on a timeline + audio tracks |

---

## Step-by-Step Assembly

### Step 1 — Import all 8 keyframes in storyboard order

Import the PNG keyframes into the timeline in this exact order (1 → 8). Do not reorder; the storyboard order IS the film's emotional arc.

1. Opening desert town establishing (WS, 24mm)
2. Anime Production protagonist portrait (ECU, 85mm)
3. Plastic family dinner table (MS, 35mm)
4. Army officer close-up (ECU, 85mm)
5. Main Street with plastic townspeople (WS, 28mm)
6. Countdown object on table (ECU, 100mm macro)
7. Army base at dusk (WS, 35mm)
8. Atomic flash hint / "[placeholder hook]" (WS, 24mm)

### Step 2 — Set clip durations per shot_bible.yaml

Apply the duration from the table below to each clip. The 12-shot shot_bible plans ~56-57s, exceeding the 40s target; the animatic trims to 8 keyframes at ~36s (4s cuts where possible).

| # | Keyframe (storyboard order) | Shot ID | Shot Type | Focal | Duration (s) | Cumulative (s) |
|---|-----------------------------|---------|-----------|-------|--------------|----------------|
| 1 | Opening desert town establishing | SH_001 | WS | 24mm | 6 | 6 |
| 2 | Anime Production protagonist portrait | SH_002 | ECU | 85mm | 4 | 10 |
| 3 | Plastic family dinner table | SH_003 | MS | 35mm | 5 | 15 |
| 4 | Army officer close-up | SH_004 | ECU | 85mm | 4 | 19 |
| 5 | Main Street with plastic townspeople | SH_005 | WS | 28mm | 5 | 24 |
| 6 | Countdown object on table | SH_006 | ECU | 100mm macro | 4 | 28 |
| 7 | Army base at dusk | SH_007 | WS | 35mm | 5 | 33 |
| 8 | Atomic flash hint / "[placeholder hook]" | SH_008 | WS | 24mm | 3 | 36 |

**Target runtime: ~36-40 seconds.** The animatic lands at 36s; if you need to stretch toward 40s, add 1s to the two wide establishing shots (KF-1, KF-5) rather than shortening the dread beats.

### Step 3 — Apply Ken Burns camera motion (simulates I2V without credits)

Add slow camera moves to each still so the animatic reads as motion, not a slideshow. Atomic-age pace = unhurried, dreamlike, surveillance-still.

| # | Keyframe | Camera motion | Scale/pan guidance |
|---|----------|---------------|-------------------|
| 1 | Opening town wide | Slow push-in | 2-5% scale over 6s; slight drift right |
| 2 | Anime Production ECU | Slow push-in | 3-5% scale over 4s; hold on painted smile |
| 3 | Family dinner MS | Slow push-in / dolly-in | 2-4% scale over 5s; minimal, dreamlike |
| 4 | Army officer ECU | Static tripod, slight push-in | 2-3% scale over 4s; grave, observational |
| 5 | Main Street WS | Slow pan across street | 2-3% horizontal pan over 5s; reads uniformity |
| 6 | Countdown object ECU | Subtle zoom on digits | 3-5% scale over 4s; macro dread |
| 7 | Army base at dusk | Static tripod | Minimal move; neon dusk stillness |
| 8 | Atomic flash hint | Static wide, light pulse | No camera move; let the flash/light carry it |

**Motion rule:** Plastic family shots = low motion strength (stillness = mannequin). Military/scientist shots = restrained, grave. Environmental shots = dust/flags/smoke only if composited; otherwise keep static. No handheld shake, no fast cuts.

### Step 4 — Layer sound design per sound_cue_sheet.md

Add audio on separate tracks beneath the picture. Follow `sound_cue_sheet.md` for the full cue table (cue_id, shot_id, sound_type, description, duration_s, timing_in_shot, source, layer_level).

Core layers, in mix order:
1. **Ambience:** Desert wind bed under ALL shots (throughout, ~36s).
2. **Ambience:** 1950s radio hum/static under interior shots (KF-3 dinner, KF-6 countdown object).
3. **Beat:** Distant Civil Defense siren, low in mix, periodic (enters every ~8-10s; under KF-1, KF-5, KF-8).
4. **Beat:** Countdown beep on countdown object shots (KF-6, steady tick through 4s).
5. **Beat:** Pre-flash silence — 1 second of mute before KF-8 atomic flash hint.
6. **Beat:** Atomic rumble on the flash hint (KF-8, through the 3s shot).
7. **Score:** Theremin or music-box under cheerful shots (KF-1, KF-2, KF-3, KF-5) for uncanny contrast.
8. **Score:** Lush strings under dread/tense shots (KF-4 officer, KF-7 base, KF-8 flash).
9. **Dialogue:** Period announcer + family lines in unnervingly cheerful plastic tones (placeholder, lip-synced to fixed smiles in post).

Mix low: ambience and siren sit beneath the score; score carries the emotional tension; dialogue is upbeat and plastic.

### Step 5 — Test the emotional arc

Play the full animatic (picture + sound) and ask:

- [ ] Does cheerfulness vs. dread land? (Pastel plastic smiles vs. siren, rumble, flash.)
- [ ] Does the countdown object (KF-6) create ticking-clock tension?
- [ ] Is the pacing unhurried enough? (Atomic-age dreamlike, 4-6s durations, no rush.)
- [ ] Do the 4-6 second clip durations feel right, or does any shot overstay?
- [ ] Does sound carry half the tension? (Mute the picture — does the audio arc still read?)
- [ ] Is the pre-flash silence (1s before KF-8) effective?
- [ ] Does the atomic rumble on KF-8 deliver the climax beat?

### Step 6 — Iterate on stills, not video

If a shot feels wrong:

- [ ] Return to the source still in `production/04_Storyboard_Keyframes/`.
- [ ] Adjust the prompt or inpaint (fix QC-01 through QC-08 blockers per `qc_checklist.md`).
- [ ] Re-export the PNG keyframe and re-place it in the animatic.
- [ ] Do NOT generate video to fix a framing, pacing, or look problem.

### Step 7 — Animatic approval gate

Before any video I2V credit is spent, all of the following must be true:

- [ ] All 8 keyframes QC-passed (plastic skin, painted smile, era lock, palette, lighting, no seams, clean anatomy).
- [ ] Animatic plays at target runtime (~36-40s).
- [ ] Pacing feels unhurried and dreamlike (atomic-age stillness).
- [ ] Sound design carries emotional tension (wind, siren, beep, silence, rumble, score).
- [ ] Visual DNA consistent across all frames (Kodachrome/Technicolor, pastel palette, waxy plastic skin, [YEAR]s era lock).

When all boxes are checked → **GATE OPEN** → proceed to Wave 4 video I2V generation (one 4-6s clip at a time, compared against its animatic counterpart).

---

## Transition to Wave 4 (Video I2V)

Only after animatic approval:

1. Take each approved still as input to Higgsfield I2V.
2. Apply motion directives from `production/05_Video_Motion_Notes/`.
3. Generate one 4-6s clip at a time.
4. Compare each clip to its animatic counterpart.
5. Only keep clips that match the still's look and motion intent.

**Credit reminder:** Phase 4 Part 3 (free animatic) = $0. No video credits are spent until this animatic is approved. See `production/credit_gate.md` and `production/05_Video_Motion_Notes/credit_gate_reminder.md`.

---

*File: production/04_Storyboard_Keyframes/animatic_instructions.md — Do not edit research/ or BLUEPRINT.md files.*
