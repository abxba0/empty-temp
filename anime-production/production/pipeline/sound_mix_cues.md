# Sound Mix Cues — "Anime Production" ([LOCATION], [YEAR])

**Project:** Anime Production — army-built desert town, smiling plastic families, "[placeholder hook]."  
**File:** `production/pipeline/sound_mix_cues.md`  
**Phase:** Wave 5 — Phase 5 Editing / Phase 6 Sound  
**Source of truth:** `production/05_Video_Motion_Notes/sound_cue_sheet.md` (cue table SC-01…SC-18)  
**Status:** Documentation only. No audio is generated or mixed in this sandbox.

---

## Mix philosophy

Sound carries half the emotional tension of the film. Cheerful plastic tones and period score contrast with dread (Civil Defense siren, pre-flash silence, atomic rumble). The mix is built in four layers:

| Layer | Role | Sources | Typical mix level |
|-------|------|---------|-------------------|
| **Ambience** | Continuous environmental bed under everything | Desert wind (A1), [YEAR]s radio hum/static (A2) | Under everything, low (−30 to −24 dBFS RMS) |
| **Beat** | Discrete tension markers | Civil Defense siren (P1), countdown beep (B1), pre-flash silence (B2), atomic rumble (B3) | Low in mix, punchy on hits (−20 to −12 dBFS on hits) |
| **Score** | Musical underscore carrying emotion | Theremin / music-box (S1), lush strings (S2) | Under picture (−26 to −18 dBFS) |
| **Dialogue** | Voiceover + family lines | Period announcer + family lines (D1), lip-synced | Upfront, plastic-cheerful (−18 to −12 dBFS, dialogue-critical) |

**Golden rule:** never run score and ambience at full volume on the same shot; never run theremin/music-box and lush strings at full volume together. The cheer-vs-dread contrast is the mix's emotional engine.

---

## Voiceover / dialogue

**D1 — Period announcer + family lines (unnervingly cheerful plastic tones)**
- Recorded separately (ElevenLabs or similar period TTS / voice actor), delivered in a [YEAR]s radio-announcer cadence.
- Family lines delivered in unnervingly cheerful, plastic tones — upbeat, even during dread beats.
- Key line: "[placeholder hook]" (announcer VO under SH_003 dinner; family lines under SH_003).
- Dialogue sits upfront in the mix; compression + gentle presence lift so it cuts through the ambience bed without sounding modern.

## Lip-sync

- Plastic family mouths are fixed painted smiles; dialogue is lip-synced to the fixed smiles in post so the mouths move but the expressions never change — the core uncanny effect.
- **Preferred:** Higgsfield audio-driven animation (lip-sync model driven by the dialogue track), preserving facial identity (Soul ID) per shot.
- **Fallback:** post-production lip-sync tool (manual or automated mouth replacement on the plastic family shots).
- Lip-sync is locked before the final mix; dialogue timing drives any beat-cue placement (e.g., countdown beep aligned to dialogue cadence).

## Sound design layers

### A1 — Desert wind (under ALL shots)
- Continuous [LOCATION] desert wind, subtle, constant. Sells isolation of the army-built town.
- Runs under the entire timeline (~36–40 s animatic equivalent; scaled to final master runtime).
- Layer: ambience. Level: low, constant.

### A2 — [YEAR]s radio hum / static (interior shots)
- Under SH_003 (family dinner) and SH_006 (countdown object); any interior/living-room shots.
- Warm tube-radio hum with light static, test-pattern TV bleed.
- Layer: ambience. Level: low, present only under interiors.

### P1 — Distant Civil Defense siren (low in mix)
- Enters periodically, roughly every 8–10 s, under SH_001 (opening), SH_005 (Main Street), SH_008 (atomic flash hint) leading into the climax.
- Distant, wailing [YEAR]s Civil Defense air-raid siren — the dread signal.
- Layer: beat. Level: low, felt more than heard; peaks into KF-8.

### B1 — Countdown beep (on countdown object shots)
- Under SH_006 (countdown object ECU). Steady atomic-style beep/tick, macro and insistent — the structural spine of the film.
- Layer: beat. Level: audible and insistent during SH_006.

### B2 — Pre-flash silence (1 s before atomic flash hint)
- Final 1 s before SH_008 cuts in. All beds (wind, siren, score) duck or mute to near-zero.
- Breath-hold before the flash; dread via absence.
- Layer: beat. Level: near-zero (automated volume dip).

### B3 — Atomic rumble (on flash hint)
- Under SH_008 (atomic flash hint WS). Distant low-frequency atomic-test rumble / low thunder, building through the flash. The climax sound.
- Layer: beat. Level: punchy on hits; sub-heavy, high-passed so it doesn't mask dialogue.

### S1 — Theremin or music-box score (under cheerful shots)
- Under SH_001 (opening), SH_002 (Anime Production portrait), SH_003 (family dinner), SH_005 (Main Street).
- Creepy, uncanny cheerfulness — theremin warble or music-box lullaby. Contrasts pastel plastic smiles with underlying dread.
- Layer: score. Level: under picture.

### S2 — Lush strings (under dread / tense shots)
- Under SH_004 (officer close-up), SH_007 (base at dusk), SH_008 (atomic flash hint).
- Warm but anxious lush strings swelling as dread mounts. Counterpoint to the theremin/music-box cheer.
- Layer: score. Level: under picture; swells into the climax.

---

## Cue timing (from sound_cue_sheet.md)

| Cue | Shot | Type | Description | Duration | Timing in shot |
|-----|------|------|-------------|----------|----------------|
| SC-01 | ALL | ambience | Desert wind bed under all shots | ~full runtime | throughout |
| SC-02 | SH_003 | ambience | [YEAR]s radio hum/static under family dinner | 5 s | throughout shot |
| SC-03 | SH_006 | ambience | [YEAR]s radio hum/static near countdown object | 4 s | throughout shot |
| SC-04 | SH_001 | beat | Distant Civil Defense siren, low, periodic | 6 s | enters ~8–10 s cycles |
| SC-05 | SH_005 | beat | Distant Civil Defense siren, low | 5 s | throughout shot |
| SC-06 | SH_008 | beat | Distant Civil Defense siren, leads into flash | 3 s | throughout shot |
| SC-07 | SH_006 | beat | Countdown beep, steady tick | 4 s | throughout shot |
| SC-08 | SH_008 | beat | Pre-flash silence, mute beds | 1 s | final 1 s before flash cut |
| SC-09 | SH_008 | beat | Atomic rumble on flash hint | 3 s | throughout flash shot |
| SC-10 | SH_001 | score | Theremin / music-box under opening | 6 s | throughout shot |
| SC-11 | SH_002 | score | Theremin / music-box under Anime Production portrait | 4 s | throughout shot |
| SC-12 | SH_003 | score | Theremin / music-box under family dinner | 5 s | throughout shot |
| SC-13 | SH_005 | score | Theremin / music-box under Main Street | 5 s | throughout shot |
| SC-14 | SH_004 | score | Lush strings under officer close-up | 4 s | throughout shot |
| SC-15 | SH_007 | score | Lush strings under base at dusk | 5 s | throughout shot |
| SC-16 | SH_008 | score | Lush strings swell under atomic flash hint | 3 s | throughout shot |
| SC-17 | SH_003 | dialogue | Period announcer VO placeholder — "[placeholder hook]" | 5 s | throughout dinner |
| SC-18 | SH_003 | dialogue | Family lines, unnervingly cheerful plastic tones | 5 s | throughout dinner shot, lip-synced |

## Mix build (editing timeline)

1. **Ambience bed first:** lay A1 desert wind under the entire master; add A2 radio hum/static under interior shots only.
2. **Beat cues:** place P1 siren, B1 countdown beep, B3 atomic rumble at their cue timestamps; automate B2 pre-flash silence (duck all beds to near-zero for 1 s before SH_008).
3. **Score:** S1 theremin/music-box under cheerful shots; S2 lush strings under dread shots; duck score under dialogue so announcer/family lines remain intelligible.
4. **Dialogue:** D1 announcer + family lines upfront; lip-sync locked; light compression + presence.
5. **Balance:** ambience lowest, beat punchy but sparse, score under picture, dialogue upfront. Check that siren and rumble don't mask dialogue.

## Final mix and master

- **Mix bus:** sum ambience + beat + score + dialogue; light mix-bus glue compression; gentle high-shelf lift for period air; low-cut rumble below 40 Hz on non-LFE elements.
- **Master:** true-peak limiter ceiling −1.0 dBTP; integrated loudness target approx −16 to −14 LUFS (short-form web/ festival); no clipping.
- **QC:** listen on headphones and one consumer speaker set; confirm dialogue intelligibility, siren/rumble dread impact, and score contrast.
- **Export:** final master audio embedded in `data/exports/final_master.mp4` (AAC, 48 kHz) by `assemble_edit.py`. A separate audio master (WAV 48 kHz/24-bit) may be archived alongside for deliverables.

## Notes

- All sound sources are free-library or self-recorded — zero cost, zero Higgsfield credits (consistent with the stills-first, low-credit discipline).
- `assemble_edit.py` reads `sound_cue_sheet.md` for cue timing in dry-run mode and documents the layering plan; actual audio asset files must be produced separately before the final mix is rendered for real.
