# Sound Cue Sheet — "Anime Production" ([LOCATION], [YEAR])

**Project:** Anime Production — army-built desert town, smiling plastic families, "[placeholder hook]."
**Folder:** `production/05_Video_Motion_Notes/`
**Status:** Wave 3, Sub-task 2 — documentation only. No audio generated here.
**Source of truth:** `research/higgsfield_guide.md` Section 4.6 ("Audio is half the film") and Section 5 Phase 6 Sound; `research/film_analysis.md` Sections 4-5 (style frames, 12-shot video clip list); `BLUEPRINT.md` Pillar 4 (Pacing & Sound Psychology); `research/phase4_roadmap.md` Part 3 (Free 2D Animatic Test); `production/04_Storyboard_Keyframes/animatic_instructions.md`

---

## Purpose

Complete sound design cue sheet for the film. Sound carries half the emotional tension: cheerful plastic tones and period score contrast with dread (siren, silence, atomic rumble). All cues are free-library or self-recorded — zero cost, zero credits.

**Mix philosophy:** Ambience beds run under everything. Beat cues (siren, beep, silence, rumble) create the countdown-to-dread arc. Score (theremin/music-box/lush strings) provides the uncanny cheerfulness-vs-dread contrast. Dialogue is a placeholder recorded in period announcer + unnervingly cheerful plastic tones, lip-synced to fixed smiles in post.

---

## Shot Reference (8 animatic keyframes)

| Shot ID | Keyframe | Description | Duration (s) |
|---------|----------|-------------|--------------|
| SH_001 | KF-1 | Opening desert town establishing (WS, 24mm) | 6 |
| SH_002 | KF-2 | Anime Production protagonist portrait (ECU, 85mm) | 4 |
| SH_003 | KF-3 | Plastic family dinner table (MS, 35mm) | 5 |
| SH_004 | KF-4 | Army officer close-up (ECU, 85mm) | 4 |
| SH_005 | KF-5 | Main Street with plastic townspeople (WS, 28mm) | 5 |
| SH_006 | KF-6 | Countdown object on table (ECU, 100mm macro) | 4 |
| SH_007 | KF-7 | Army base at dusk (WS, 35mm) | 5 |
| SH_008 | KF-8 | Atomic flash hint / "[placeholder hook]" (WS, 24mm) | 3 |

**Total animatic runtime: ~36s (target 36-40s).**

---

## Layer Definitions

| Layer | Role | Mix level |
|-------|------|-----------|
| **Ambience** | Continuous environmental bed (wind, radio hum/static) | Under everything, low |
| **Beat** | Discrete tension markers (siren, beep, silence, rumble) | Low in mix, punchy on hits |
| **Score** | Musical underscore (theremin/music-box/lush strings) | Under picture, carries emotion |
| **Dialogue** | Placeholder voiceover / family lines | Upfront, plastic-cheerful |

---

## Ambience Beds

**A1 — Desert wind (under ALL shots)**
- Plays continuously beneath every keyframe, ~36s total.
- Harsh [LOCATION] desert wind, subtle, constant. Sells isolation and the army-built town in the middle of nowhere.
- Source: free library (Freesound / similar) or field-recorded wind.
- Layer level: ambience.

**A2 — 1950s radio hum/static (interior shots)**
- Under KF-3 (family dinner MS, 5s) and KF-6 (countdown object ECU, 4s).
- Warm tube-radio hum with light static, test-pattern TV bleed. Period interior texture.
- Source: free library (old radio / vinyl hum) or record a vintage radio.
- Layer level: ambience.

---

## Periodic Cues

**P1 — Distant Civil Defense siren (low in mix)**
- Enters periodically, low in the mix, roughly every 8-10s across the animatic.
- Under KF-1 (opening town), KF-5 (Main Street), and KF-8 (atomic flash hint) leading into the climax.
- Distant, wailing, [YEAR]s Civil Defense air-raid siren — the dread signal that something is coming.
- Source: free library (Civil Defense siren) or record/process a siren.
- Layer level: beat.

---

## Beat Cues

**B1 — Countdown beep (on countdown object shots)**
- Under KF-6 (countdown object ECU, 4s).
- Steady atomic-style countdown beep/tick through the shot, macro and insistent. The structural spine of the film.
- Source: free library (metronome/beep) or self-recorded beep.
- Layer level: beat.

**B2 — Pre-flash silence (1s before atomic flash hint)**
- The final 1s before KF-8 cuts in. All beds (wind, siren, score) mute or drop to near-zero.
- Creates the breath-hold before the flash. Dread via absence.
- Source: N/A (mute / automate volume to zero).
- Layer level: beat.

**B3 — Atomic rumble (on flash hint)**
- Under KF-8 (atomic flash hint WS, 3s).
- Distant low-frequency atomic-test rumble / thunder, building through the flash hint shot. The climax sound.
- Source: free library (distant rumble / low-frequency thunder) or self-recorded processed rumble.
- Layer level: beat.

---

## Score

**S1 — Theremin or music-box score (under cheerful shots)**
- Under KF-1 (opening town), KF-2 (Anime Production portrait), KF-3 (family dinner), KF-5 (Main Street).
- Creepy, uncanny cheerfulness — theremin warble or music-box lullaby. Contrasts the pastel plastic smiles with underlying dread.
- Source: free library (theremin / music-box) or sample.
- Layer level: score.

**S2 — Lush strings (under dread / tense shots)**
- Under KF-4 (officer close-up), KF-7 (base at dusk), KF-8 (atomic flash hint).
- Warm but anxious lush strings that swell as dread mounts. Counterpoint to the theremin/music-box cheer.
- Source: free library (strings) or sample.
- Layer level: score.

---

## Voiceover / Dialogue Placeholder

**D1 — Period announcer + family lines (unnervingly cheerful plastic tones)**
- Placeholder only; recorded separately (ElevenLabs or similar), then lip-synced to the fixed plastic smiles in post.
- Period [YEAR]s radio announcer cadence delivering "[placeholder hook]" plus family lines delivered in unnervingly cheerful, plastic tones.
- Lip-synced to frozen smiles; the mouths move but the expressions never change — core uncanny effect.
- Source: record or free TTS; lip-sync via Higgsfield audio-driven animation or post tool.
- Layer level: dialogue.

---

## Cue Table

| cue_id | shot_id | sound_type | description | duration_s | timing_in_shot | source | layer_level |
|--------|---------|------------|-------------|------------|----------------|--------|-------------|
| SC-01 | ALL | ambience | Desert wind bed under all shots | 36 | throughout animatic | free library (Freesound) or field-recorded wind | ambience |
| SC-02 | SH_003 | ambience | 1950s radio hum/static under family dinner interior | 5 | throughout shot | free library (old radio) or record vintage radio | ambience |
| SC-03 | SH_006 | ambience | 1950s radio hum/static near countdown object | 4 | throughout shot | free library (old radio) or record vintage radio | ambience |
| SC-04 | SH_001 | beat | Distant Civil Defense siren, low in mix, periodic | 6 | enters ~8-10s cycles | free library (Civil Defense siren) or record/process | beat |
| SC-05 | SH_005 | beat | Distant Civil Defense siren, low in mix | 5 | throughout shot | free library (Civil Defense siren) or record/process | beat |
| SC-06 | SH_008 | beat | Distant Civil Defense siren, low in mix, leads into flash | 3 | throughout shot | free library (Civil Defense siren) or record/process | beat |
| SC-07 | SH_006 | beat | Countdown beep on countdown object shots | 4 | throughout shot, steady tick | free library (metronome/beep) or self-recorded | beat |
| SC-08 | SH_008 | beat | Pre-flash silence — 1s mute before atomic flash hint | 1 | final 1s before KF-8 cut | N/A (mute all beds / volume to zero) | beat |
| SC-09 | SH_008 | beat | Atomic rumble on flash hint | 3 | throughout flash hint shot | free library (distant rumble/thunder) or self-recorded | beat |
| SC-10 | SH_001 | score | Theremin or music-box under cheerful opening shot | 6 | throughout shot | free library (theremin/music-box) or sample | score |
| SC-11 | SH_002 | score | Theremin or music-box under Anime Production portrait | 4 | throughout shot | free library (theremin/music-box) or sample | score |
| SC-12 | SH_003 | score | Theremin or music-box under family dinner | 5 | throughout shot | free library (theremin/music-box) or sample | score |
| SC-13 | SH_005 | score | Theremin or music-box under Main Street | 5 | throughout shot | free library (theremin/music-box) or sample | score |
| SC-14 | SH_004 | score | Lush strings under officer close-up (dread) | 4 | throughout shot | free library (strings) or sample | score |
| SC-15 | SH_007 | score | Lush strings under base at dusk (dread) | 5 | throughout shot | free library (strings) or sample | score |
| SC-16 | SH_008 | score | Lush strings swell under atomic flash hint | 3 | throughout shot | free library (strings) or sample | score |
| SC-17 | SH_003 | dialogue | Period announcer VO placeholder — "[placeholder hook]" | 5 | throughout dinner shot | record or free TTS | dialogue |
| SC-18 | SH_003 | dialogue | Family lines in unnervingly cheerful plastic tones | 5 | throughout dinner shot, lip-sync to fixed smiles | record | dialogue |

**Total cues: 18**

---

## Mix Notes

- Ambience (SC-01 wind) is the foundation; keep it present even under score and dialogue.
- Siren (SC-04/05/06) stays low in the mix — felt more than heard — until it peaks into KF-8.
- Countdown beep (SC-07) is the structural spine; keep it audible and insistent during KF-6.
- Pre-flash silence (SC-08) is a deliberate mix move: duck/fade all beds for 1s before KF-8, then atomic rumble (SC-09) hits.
- Score contrast: theremin/music-box (SC-10/11/12/13) under cheerful pastel shots; lush strings (SC-14/15/16) under dread shots. Never both at full volume on the same shot.
- Dialogue (SC-17/18) is placeholder; record in unnervingly cheerful plastic tones, lip-sync to fixed smiles in post (Higgsfield audio-driven animation or post tool).

---

## References

- `research/higgsfield_guide.md` §4.6 — "Audio is half the film": [YEAR]s radio announcer, Civil Defense siren, distant atomic-test rumble, creepy music box / theremin score.
- `research/higgsfield_guide.md` §5 Phase 6 Sound — record/generate VO in unnervingly cheerful plastic tones; layer Civil Defense siren, distant atomic rumble, desert wind, [YEAR]s score (theremin, music box, lush strings).
- `research/film_analysis.md` §4-5 — style frames (title card, town establishing, family portrait, dinner, officer close-up, checkpoint, bunker, atomic test, countdown graphic) and 12-shot video clip list with camera/motion notes.
- `BLUEPRINT.md` Pillar 4 — Pacing & Sound Psychology: 4-6s clips, plastic stillness vs. camera-driven movement, ambient audio carries half the emotional tension.
- `research/phase4_roadmap.md` Part 3 — animatic sound layering list (wind, siren, radio hum, countdown beep, pre-flash silence, atomic rumble, theremin score, cheerful dialogue).
- `production/04_Storyboard_Keyframes/animatic_instructions.md` — animatic assembly steps and duration table.

*File: production/05_Video_Motion_Notes/sound_cue_sheet.md — Do not edit research/ or BLUEPRINT.md files.*
