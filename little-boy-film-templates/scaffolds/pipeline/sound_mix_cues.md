# Sound Mix Cues — {{project_title}}

**Project:** {{project_title}}  
**File:** `production/pipeline/sound_mix_cues.md`  
**Phase:** Wave 5 — Phase 5 Editing / Phase 6 Sound  
**Source of truth:** {{sound_cue_sheet}} (cue table {{cue_id_range}})  
**Status:** Documentation only. No audio is generated or mixed in this sandbox.

---

## Mix philosophy

Sound carries half the emotional tension of the film. {{cheerful_tone}} contrast with dread ({{dread_signals}}). The mix is built in four layers:

| Layer | Role | Sources | Typical mix level |
|-------|------|---------|-------------------|
| **Ambience** | Continuous environmental bed under everything | {{ambience_sources}} | Under everything, low ({{ambience_level}}) |
| **Beat** | Discrete tension markers | {{beat_sources}} | Low in mix, punchy on hits ({{beat_level}}) |
| **Score** | Musical underscore carrying emotion | {{score_sources}} | Under picture ({{score_level}}) |
| **Dialogue** | Voiceover + family lines | {{dialogue_sources}} | Upfront, {{dialogue_tone}} ({{dialogue_level}}, dialogue-critical) |

**Golden rule:** never run score and ambience at full volume on the same shot; never run {{score_conflict_1}} and {{score_conflict_2}} at full volume together. The {{emotional_contrast}} is the mix's emotional engine.

---

## Voiceover / dialogue

**{{dialogue_id}} — {{dialogue_role}} ({{dialogue_tone}})**
- Recorded separately ({{dialogue_source}}), delivered in a {{dialogue_cadence}} cadence.
- {{dialogue_lines}}.
- Key line: "{{tomorrow_line}}" ({{key_line_context}}).
- Dialogue sits upfront in the mix; compression + gentle presence lift so it cuts through the ambience bed without sounding modern.

## Lip-sync

- {{lip_sync_notes}}.
- **Preferred:** {{platform}} audio-driven animation (lip-sync model driven by the dialogue track), preserving facial identity (Soul ID) per shot.
- **Fallback:** post-production lip-sync tool (manual or automated mouth replacement on the synthetic family shots).
- Lip-sync is locked before the final mix; dialogue timing drives any beat-cue placement (e.g., countdown beep aligned to dialogue cadence).

## Sound design layers

{{sound_design_layers}}

---

## Cue timing (from {{sound_cue_sheet}})

| Cue | Shot | Type | Description | Duration | Timing in shot |
|-----|------|------|-------------|----------|----------------|
{{cue_table_rows}}

## Mix build (editing timeline)

1. **Ambience bed first:** lay {{ambience_primary}} under the entire master; add {{ambience_secondary}} under interior shots only.
2. **Beat cues:** place {{beat_primary}}, {{beat_secondary}}, {{beat_tertiary}} at their cue timestamps; automate {{beat_quaternary}} (duck all beds to near-zero for {{beat_quaternary_duration}} before {{climax_shot}}).
3. **Score:** {{score_cheerful}} under cheerful shots; {{score_dread}} under dread shots; duck score under dialogue so announcer/family lines remain intelligible.
4. **Dialogue:** {{dialogue_primary}} upfront; lip-sync locked; light compression + presence.
5. **Balance:** ambience lowest, beat punchy but sparse, score under picture, dialogue upfront. Check that {{dread_signal_1}} and {{dread_signal_2}} don't mask dialogue.

## Final mix and master

- **Mix bus:** sum ambience + beat + score + dialogue; light mix-bus glue compression; gentle high-shelf lift for period air; low-cut rumble below {{low_cut_hz}} Hz on non-LFE elements.
- **Master:** true-peak limiter ceiling {{true_peak_ceiling}} dBTP; integrated loudness target approx {{loudness_target}} LUFS (short-form web/festival); no clipping.
- **QC:** listen on headphones and one consumer speaker set; confirm dialogue intelligibility, {{dread_signal_1}}/{{dread_signal_2}} dread impact, and score contrast.
- **Export:** final master audio embedded in `{{export_dir}}/final_master.mp4` ({{audio_codec}}, {{audio_sample_rate}}) by `assemble_edit.py`. A separate audio master ({{audio_master_format}}) may be archived alongside for deliverables.

## Notes

- All sound sources are free-library or self-recorded — zero cost, zero {{platform}} credits (consistent with the stills-first, low-credit discipline).
- `assemble_edit.py` reads {{sound_cue_sheet}} for cue timing in dry-run mode and documents the layering plan; actual audio asset files must be produced separately before the final mix is rendered for real.
