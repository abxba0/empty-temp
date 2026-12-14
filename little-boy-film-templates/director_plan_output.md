# Director's Plan — Template & Little Boy Example

This document shows (1) the `{{variable_name}}` template form and (2) the fully instantiated "Little Boy" example so you see the end result. Copy `director_plan.template.md` (in `scaffolds/`) for your own project and replace the placeholders.

---

## Part 1 — Template ({{variable_name}} placeholders)

### Header
| Field | Value |
|-------|-------|
| Project name | {{project_name}} |
| Setting | {{setting}} |
| Era | {{era}} |
| Aesthetic | {{aesthetic}} |
| Target runtime | {{target_runtime}} |

### Shot-by-shot table (template row)
| Shot ID | Scene | Shot Type | Description | Camera (focal/aperture/move) | Subject Motion | Duration (s) | Lighting | Mood | Composited Elements | Style Frame Ref | Negative Prompt | Status |
|---------|-------|-----------|-------------|------------------------------|----------------|--------------|----------|------|---------------------|-----------------|-----------------|--------|
| {{shot_id}} | {{scene}} | {{shot_type}} | {{description}} | {{focal_length}} {{aperture}} {{camera_move}} | {{subject_motion}} | {{duration_s}} | {{lighting}} | {{mood}} | {{composited_elements}} | {{style_frame_ref}} | {{negative_prompt}} | {{status}} |

### Camera grammar (template)
- Wide (WS): {{wide_focal}}mm — establishing, environments, groups
- Medium (MS): {{medium_focal}}mm — dialogue, two-shots, medium action
- Close-up (CU) / ECU: {{closeup_focal}}mm+ — faces, props, detail

### Motion brush regions (template)
- {{region_face}}: {{motion_face}}
- {{region_hair}}: {{motion_hair}}
- {{region_fabric}}: {{motion_fabric}}
- {{region_environment}}: {{motion_environment}}

### Sound cue summary (template)
- {{sound_ambient}} — {{sound_ambient_desc}}
- {{sound_signal}} — {{sound_signal_desc}}
- {{sound_score}} — {{sound_score_desc}}

### Credit gate checklist (gate conditions a–d)
- [ ] (a) All MVP stills pass 2D QC — {{qc_mvp_stills}}
- [ ] (b) All storyboard keyframes QC-passed + exported as PNG — {{qc_keyframes}}
- [ ] (c) Free animatic approved — {{qc_animatic}}
- [ ] (d) All approved stills upscaled to 2K + registered as Soul ID / Element — {{qc_soul_ids}}

**GATE OPEN** — Video I2V generation permitted, one clip at a time: {{gate_open}}

---

## Part 2 — Fully Instantiated Example: "Little Boy" (Nevada 1955)

### Header
| Field | Value |
|-------|-------|
| Project name | Little Boy |
| Setting | Army-built desert town, Nevada |
| Era | 1955 |
| Aesthetic | 1950s Kodachrome / Technicolor; pastel desert palette (mint, peach, pale yellow, sky blue); waxy plastic skin; harsh midday sun + golden-hour "tomorrow" beat |
| Target runtime | ~36–40s (8-keyframe animatic; 12-shot shot bible) |

### Shot-by-shot table (Little Boy, fully instantiated)

| Shot ID | Scene | Shot Type | Description | Camera (focal/aperture/move) | Subject Motion | Duration (s) | Lighting | Mood | Composited Elements | Style Frame Ref | Negative Prompt | Status |
|---------|-------|-----------|-------------|------------------------------|----------------|--------------|----------|------|---------------------|-----------------|-----------------|--------|
| SH_001 | Establishing | Wide shot | Army-built desert town at high noon; pastel ranch homes; military convoy on Main Street | 24mm / f/8 / slow drone push-in | Static (town), convoy drifts | 6 | Harsh midday sun | Dread beneath cheer | ENV_001 Desert Town + military convoy | SF-02 Town Establishing | modern clothing, flat screens, anime, 3D render, CGI | storyboarded |
| SH_002 | Porch | Medium shot | Plastic family waves from front porch; frozen smiles | 35mm / f/5.6 / static tripod | Subtle wind in hair & clothes | 4 | Golden hour | Unnerving cheer | CHAR_002–004 Plastic Family + ENV_002 porch | SF-03 Family Portrait | anatomy errors, morphing, smile reaching eyes | storyboarded |
| SH_003 | Dinner | Medium shot | Family at Formica table; unnerving cheer; rotary phone | 35mm / f/5.6 / slow dolly-in | Minimal character motion | 5 | Harsh midday sun + window light | Tense domestic perfection | CHAR_002–004 + PROP rotary phone, TV test pattern | SF-04 Living Room Dinner | flat screens, modern furniture | storyboarded |
| SH_004 | Officer | Close-up | Army liaison; grave expression; olive drab, sunglasses | 85mm / f/2.8 / static, slight push-in | Minimal (head turn, blink) | 4 | Hard desert light | Grave, real-human contrast | CHAR_005 Army Officer | SF-05 Military Close-up | plastic skin on officer, smile | storyboarded |
| SH_005 | Checkpoint | Wide shot | MP at gate; desert beyond; barbed wire | 28mm / f/8 / static | Dust particles in light | 5 | Harsh midday sun | Restricted, boundary | ENV_004 Army Base perimeter + MP | SF-06 Checkpoint/Perimeter | modern weapons, civilians | storyboarded |
| SH_006 | Bunker | Medium shot | Scientists watching instruments; blinking lights | 35mm / f/5.6 / subtle handheld shake | Blinking lights, clipboard checks | 5 | Concrete interior, instrument glow | Clinical tension | CHAR_006 Scientist + ENV_005 Observation Bunker | SF-07 Observation Bunker | modern monitors, digital displays | storyboarded |
| SH_007 | TV test pattern | Extreme close-up | B&W TV with static / test pattern | 100mm / f/11 / static | Slight flicker | 4 | Dim room, TV glow | Eerie, broadcast | PROP test-pattern TV | SF-04 Living Room Dinner (detail) | color TV, modern screen | storyboarded |
| SH_008 | Lemonade | Extreme close-up | Condensation-less glass; plastic hand | 100mm / f/11 / macro | Extremely subtle | 4 | Harsh sun through glass | Artificial, uncanny | PROP_003 lemonade glass + plastic hand | SF-10 Material Close-up | condensation, ice, real skin | storyboarded |
| SH_009 | Horizon | Wide shot | Mushroom cloud flash on desert horizon | 24mm / f/8 / static wide, light pulse | Light pulse, slow build | 6 | Atomic flash key light | Climax, dread | ENV_006 Open Desert + atomic flash | SF-08 Distant Atomic Test | modern city, skyscrapers | storyboarded |
| SH_010 | Countdown | Graphic | "TOMORROW IS THE BIG DAY" ticker | N/A / N/A / zoom or rack focus | Typographic animation | 5 | Flash-lit graphic | Urgent | PROP_001 countdown object | SF-09 Countdown Graphic | live actors, photography | storyboarded |
| SH_011 | Reaction | Medium shot | Family watching the flash; smiles intact; faces lit by atomic light | 35mm / f/5.6 / static | Faces lit by flash, no motion | 5 | Atomic flash on faces | Dread under smile | CHAR_002–004 Plastic Family | SF-03 Family Portrait | smiles dropping, emotion | storyboarded |
| SH_012 | End | Wide shot | Fade to pastel white / test pattern | 24mm / f/8 / dip to white | Hold | 3 | Pastel white | Resolution | Title card + test pattern | SF-01 Title Card | modern end cards | storyboarded |

### Camera grammar (Little Boy values)

| Band | Focal length | Use |
|------|-------------|-----|
| Wide (WS) | 24–28mm | Establishing shots, environments, groups, desert, military convoy |
| Medium (MS) | 35–50mm | Dialogue, family dinner, two-shots, medium action |
| Close-up (CU) / ECU | 85mm+ (85mm–100mm) | Faces (Little Boy, officer), props (lemonade, countdown), material detail |

Camera moves: slow push-ins (dolly-in for tension), static tripod shots (plastic stillness), minimal atomic-age motion; cross-dissolves between takes to hide morphing.

### Motion brush regions (Little Boy values)

| Region | Painted motion | Notes |
|--------|---------------|-------|
| Face | Static | Plastic family faces hold expression; no drifting features |
| Hair | Upward drift | Subtle wind lift on cowlick / coiffed hair |
| Fabric | Flutter | Pastel dresses, suits, curtains in light breeze |
| Environment | Dust / flags / smoke | Desert dust, Main Street bunting, atomic smoke (environmental clips only) |
| Military | Normal human motion, restrained | Officers/MPs move more than plastic family, but slow and grave |

Plastic family clips: low motion strength — subtle blinking, head tilts, fabric flutter. Never full-body locomotion (breaks the plastic illusion).

### Sound cue summary (Little Boy values)

Sound carries 50% of the emotional tension. Design sound in parallel with visuals.

| Cue | Source | Role |
|-----|--------|------|
| Desert wind | Ambient | Bed under desert exteriors |
| Civil Defense siren | Signal | Dread signal; town alert |
| 1950s radio hum | Ambient | Interior / living room texture |
| Countdown beep | Signal | "Tomorrow is the big day" tension |
| Pre-flash silence | Silence | Beat before the atomic flash |
| Atomic rumble | Impact | Climax low-end |
| Theremin / music-box score | Score | Uncanny, cheery-yet-creepy underscore |
| Cheerful plastic dialogue | Voiceover | Broadcast-announcer cadence; lip-synced in post |

### Credit gate checklist (gate conditions a–d)

- [ ] (a) All MVP stills pass 2D QC — CHAR_001 Little Boy, Plastic Family Dinner (CHAR_002–004), Desert Town Establishing (ENV_001), "Big Day" Countdown Object (PROP_001): all YES-blockers resolved at 100% zoom
- [ ] (b) All 8 storyboard keyframes QC-passed + exported as PNG — composites status = locked, Kodachrome/Technicolor style reference + 1955 palette locked
- [ ] (c) Free animatic approved — CapCut / DaVinci Resolve, ~36–40s runtime, pacing + sound design + visual DNA validated (keyframe durations 6/4/5/4/5/4/5/3 s)
- [ ] (d) All approved stills upscaled to 2K + registered as Soul ID / Element — soul_id filled in asset registry; reference_image_id set in shot bible & motion directives

**GATE OPEN** — Video I2V generation permitted, one 4–6s clip at a time, compared against its animatic counterpart. Expect ~10:1 reject-to-keep on hero shots.

---

## How to Review and Approve Each Shot Before Video Generation

1. **Confirm the credit gate is open.** Gates (a)–(d) above are all checked. `approved_for_video=true` and `qc_passed=true` are set in `shot_status.csv`. No gate = no video credits.
2. **Review the shot row.** For each `SH_###`, verify: Shot ID, Scene, Shot Type, Description, Camera (focal/aperture/move), Subject Motion, Duration, Lighting, Mood, Composited Elements, Style Frame Ref, Negative Prompt, and Status. Every composited element must reference a locked Soul ID / Element.
3. **Check the style frame.** Open `{{style_frame_ref}}` and confirm it matches the shot's focal length, lighting, and mood. The I2V input is this exact locked frame — never T2V.
4. **Check motion brush regions.** Confirm painted regions (face static, hair drift, fabric flutter, environment dust/flags) match the intended motion strength for that shot category (plastic family = low motion; military = restrained normal; environmental = higher).
5. **Check the negative prompt.** Confirm excluded items (modern clothing, flat screens, anime, CGI, etc.) are appropriate for the era and aesthetic.
6. **Approve or reject.** Mark `Status` = `approved_for_video` to proceed, or return to stills/QC and re-export. Do not generate video for a shot whose status is not `approved_for_video`.
7. **Run one shot at a time.** Use the dry-run first (`--dry-run`), then real mode for the approved shot only (`--no-dry-run --shot SH_001`). Cherry-pick the temporally coherent take (~10:1 reject-to-keep ratio expected on hero shots).
8. **Update status.** After generation, set `status → video_generated`, record `clip_path`, `take_number`, `video_credits_spent` in `shot_status.csv`.

Only proceed to edit + sound mix (`assemble_edit.py`) after all approved shots are generated.

---

*End of director's plan. Template variables are in Part 1; the Little Boy end-to-end example is in Part 2. Do not edit files outside /workspace/app/little-boy-film-templates/.*
