# Animatic Assembly Instructions — "{{project_name}}" (Free 2D Animatic, Zero Video Credits)

**Project:** {{project_name}} — {{setting}}. {{hook}}.
**Platform:** {{nle_platform}} — free NLE (CapCut / DaVinci Resolve free / alternative)
**Folder:** {{folder}}
**Status:** {{status}} — documentation only. No images or video generated here.
**Source of truth:** {{storyboard_composites_source}} (keyframes), {{shot_bible_source}} (durations), {{sound_cue_sheet_source}} (sound design)

---

## Purpose

Build a free 2D animatic from the {{keyframe_count}} approved storyboard keyframes (PNG) to validate pacing, shot duration, and emotional tension **before spending a single video credit**. The animatic simulates image-to-video (I2V) motion using Ken Burns camera moves on stills.

**Rule:** Zero video credits. Stills only. If a shot feels wrong, iterate on the still — never generate video to fix it.

---

## Prerequisites

Before opening the NLE, confirm:

- [ ] All {{keyframe_count}} storyboard keyframes exist as PNG in `{{folder}}` (lossless export per {{storyboard_composites_source}}, Step 6).
- [ ] All {{keyframe_count}} keyframes have passed QC (`{{qc_checklist_source}}`) — material logic, era lock, palette, lighting, no seams, clean anatomy.
- [ ] `{{sound_cue_sheet_source}}` (`{{sound_cue_sheet_folder}}`) is ready with the sound design cue sheet.
- [ ] Shot durations confirmed against `{{shot_bible_source}}` (see duration table below).

Naming convention for keyframes: `{{keyframe_naming_convention}}` (e.g. `{{keyframe_naming_example}}`).

---

## Tools (Free)

| Tool | Best for |
|------|----------|
| **CapCut** (desktop or mobile) | Fastest animatic assembly; quick Ken Burns and sound layering |
| **DaVinci Resolve** (free version) | More control for multi-layer sound design and mixing |
| **Alternative:** iMovie, Shotcut, OpenShot | Any free NLE that supports stills on a timeline + audio tracks |

---

## Step-by-Step Assembly

### Step 1 — Import all {{keyframe_count}} keyframes in storyboard order

Import the PNG keyframes into the timeline in this exact order (1 → {{keyframe_count}}). Do not reorder; the storyboard order IS the film's emotional arc.

{{keyframe_import_list}}

### Step 2 — Set clip durations per {{shot_bible_source}}

Apply the duration from the table below to each clip. Total should land at {{target_runtime}} seconds ({{target_runtime_s}}s target).

{{duration_table}}

**Target runtime: {{target_runtime}}.** {{duration_guidance}}

### Step 3 — Apply Ken Burns camera motion (simulates I2V without credits)

Add slow camera moves to each still so the animatic reads as motion, not a slideshow. {{pace_description}}.

{{ken_burns_table}}

**Motion rule:** {{motion_rule}}

### Step 4 — Layer sound design per {{sound_cue_sheet_source}}

Add audio on separate tracks beneath the picture. Follow `{{sound_cue_sheet_source}}` for the full cue table (cue_id, shot_id, sound_type, description, duration_s, timing_in_shot, source, layer_level).

Core layers, in mix order:

{{sound_core_layers}}

Mix low: ambience and periodic cues sit beneath the score; score carries the emotional tension; dialogue is upfront and {{dialogue_tone}}.

### Step 5 — Test the emotional arc

Play the full animatic (picture + sound) and ask:

{{emotional_arc_checklist}}

### Step 6 — Iterate on stills, not video

If a shot feels wrong:

- [ ] Return to the source still in `{{folder}}`.
- [ ] Adjust the prompt or inpaint (fix QC blockers per `{{qc_checklist_source}}`).
- [ ] Re-export the PNG keyframe and re-place it in the animatic.
- [ ] Do NOT generate video to fix a framing, pacing, or look problem.

### Step 7 — Animatic approval gate

Before any video I2V credit is spent, all of the following must be true:

{{approval_gate_conditions}}

When all boxes are checked → **GATE OPEN** → proceed to video I2V generation (one {{clip_duration}}s clip at a time, compared against its animatic counterpart).

---

## Transition to Video I2V

Only after animatic approval:

1. Take each approved still as input to Higgsfield I2V.
2. Apply motion directives from `{{motion_directives_source}}`.
3. Generate one {{clip_duration}}s clip at a time.
4. Compare each clip to its animatic counterpart.
5. Only keep clips that match the still's look and motion intent.

**Credit reminder:** The free animatic = $0. No video credits are spent until this animatic is approved. See `credit_gate_reminder.md`.

---

*File: {{folder}}/animatic_instructions.md — Template. Replace {{variables}} for your project. Little Boy examples appear as inline comments above.*
