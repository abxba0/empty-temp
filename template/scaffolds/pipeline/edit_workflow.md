# Edit Workflow — {{project_name}}

Template for edit workflow documentation. Defines the manual assembly steps
for {{project_name}} before FFmpeg automation is added.

Variable naming convention: {{camelCase}} or {{snake_case}}

---

## Assembly Steps

1. **Import locked stills** — import all {{keyframe_count}} PNG keyframes from {{storyboard_folder}} into CapCut / DaVinci Resolve
2. **Arrange in shot order** — SH_001 → SH_NN per {{shot_order}}
3. **Set clip durations** — {{clip_durations}} per shot (4–6s typical)
4. **Add cross-dissolves** — 0.5s between takes to hide morphing
5. **Add Ken Burns motion** — 2–5% push-ins on each keyframe
6. **Apply color grade** — Kodachrome/Technicolor LUT (see color_grade_notes.md)
7. **Apply film texture** — grain (sigma≈6), gate weave (±1.0px, ±0.35°), chromatic aberration (±1px x, ±0.6px y red/blue)
8. **Insert title card** — "{{project_name}}" in 1950s atomic typography
9. **Insert countdown graphic** — "{{hook}}" bomb-style ticker
10. **Layer sound** — per {{sound_cue_sheet}} (4 layers: ambience, beat, score, dialogue)
11. **Export** — data/exports/final_master.mp4 (H.264 + AAC 48kHz)

---

## Instantiation checklist

- [ ] Replace all {{variables}} with project values
- [ ] All {{keyframe_count}} keyframes imported and arranged
- [ ] Color grade applied and validated against {{style_reference}}
- [ ] Sound mixed per {{sound_cue_sheet}}
- [ ] Final master exported: {{final_master}}