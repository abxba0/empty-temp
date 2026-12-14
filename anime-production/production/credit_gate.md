# Credit Gate — Low-Credit Discipline (Anime Production)

**Project:** Anime Production | **Platform:** Higgsfield AI (Soul Cinema / Cinema Studio)  
**Source:** research/phase4_roadmap.md (Parts 1–3 + Credit Budget Summary)  
**Strategy:** Stills-first, low-credit. Zero video credits until all locked assets approved.

## Credit Discipline Rule

**Do not generate a single video frame until all three conditions are met:**

1. **(a) All MVP stills pass QC** — CHAR_001 (Anime Production), Plastic Family Dinner (CHAR_002–004), Desert Town Establishing (ENV_001), and "Big Day" Countdown Object (PROP_001) must pass the 2D QC checklist (`qc_checklist.md`) at 100% zoom, with all YES-blockers resolved, before any additional stills are generated.

2. **(b) Animatic approved** — The free 2D animatic (CapCut / DaVinci Resolve) built from the 8 approved storyboard keyframes must play at the target runtime (~36–40s), with pacing, sound design, and visual DNA validated (`research/phase4_roadmap.md` Part 3).

3. **(c) Each still registered as Soul ID / Element** — Every approved still must be upscaled to 2K hero and registered as a persistent Element / Soul ID in Higgsfield Cinema Studio before it is used as an image-to-video (I2V) input.

Only after (a) + (b) + (c) may video I2V clips be generated — one 4–6s clip at a time, compared against its animatic counterpart.

## Credit Budget

| Phase | Asset Type | Credit Cost | Status |
|---|---|---|---|
| Phase 4 Part 1 | 4 MVP stills (1K draft) | ~Low | Ready to execute |
| Phase 4 Part 2 | QC + inpainting (2D only) | ~Low (inpainting credits) | Ready to execute |
| Phase 4 Part 3 | Free animatic (CapCut / Resolve) | $0 | Ready to execute |
| Phase 5 (future) | Video I2V clips | High (per clip) | Wait for animatic approval |

## Enforcement

- Stills + QC + animatic: Low to Zero cost. Generate anchors once, lock as Soul IDs, reuse via reference — do not re-generate hero shots after style lock.
- Video I2V clips: High cost. One clip at a time, only after approval. Expect roughly a 10:1 reject-to-keep ratio for hero shots — cherry-pick temporally coherent takes.
- Zero video credits are spent in the asset-locking and storyboard phases. `05_Video_Motion_Notes/` is intentionally the last folder touched.

## Gate Checklist

- [ ] CHAR_001 Anime Production passes QC (plastic skin, painted smile, Kodachrome look)
- [ ] Plastic Family Dinner passes QC (group consistency, shared material)
- [ ] [Setting] Town Establishing passes QC (architecture, palette, era lock)
- [ ] "Big Day" Countdown Object passes QC (prop design, dread signal)
- [ ] All 8 storyboard keyframes pass QC
- [ ] Free animatic approved (~36–40s runtime, sound design carries tension)
- [ ] All approved stills upscaled to 2K and registered as Soul ID / Element
- [ ] **GATE OPEN** — Video I2V generation permitted, one clip at a time
