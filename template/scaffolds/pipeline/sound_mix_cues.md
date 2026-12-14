# Sound Mix Cues — {{project_name}}

Template for sound mix cue documentation. Defines the 4-layer sound mix
(ambience, beat, score, dialogue) for {{project_name}}.

Variable naming convention: {{camelCase}} or {{snake_case}}

---

## Mix Layers

| Layer | Role | Source | Mix Level |
|-------|------|--------|-----------|
| Ambience | Continuous environmental bed | {{ambience_source}} | Under everything, low |
| Beat | Discrete tension markers | {{beat_source}} | Low in mix, punchy on hits |
| Score | Musical underscore | {{score_source}} | Under picture, carries emotion |
| Dialogue | Placeholder voiceover | {{dialogue_source}} | Upfront, {{dialogue_tone}} |

---

## Key Mix Moves

- {{countdown_beep_note}} — structural spine, countdown dread
- {{pre_flash_silence_note}} — 1s mute before climax
- {{atomic_rumble_note}} — climax low-end impact
- Never run score and ambience at full volume on same shot
- Never run {{score_instruments_a}} and {{score_instruments_b}} at full volume together

---

## Final Mix

- True-peak limiter ceiling: −1.0 dBTP
- Integrated loudness: −16 to −14 LUFS
- Export: AAC 48kHz in {{final_master}}, WAV 48kHz/24-bit archive

---

## Instantiation checklist

- [ ] Replace all {{variables}} with project values
- [ ] All 4 layers present in mix
- [ ] Countdown beep as structural spine
- [ ] Pre-flash silence before climax
- [ ] Final mix meets loudness spec