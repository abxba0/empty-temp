# PHASE 4 — Low-Credit Learning & Validation Roadmap

**Project:** Seven Days | **Platform:** Higgsfield AI (Soul Cinema / Cinema Studio)  
**Constraint:** Stills-first, zero video credits until all locked assets approved.  
**Goal:** Validate the look and pacing on the cheapest possible assets before spending a single video credit.

---

## PART 1 — Minimum Viable Test (First 2–4 Stills)

Generate these exact anchor images first. They are the smallest set that validates the entire film's visual DNA. If these 4 look right, the rest of the production can proceed with confidence.

| # | Element | Folder | Shot Type | Focal Length | Lighting | What It Validates | Credit Tier |
|---|---------|--------|-----------|--------------|----------|-------------------|-------------|
| 1 | **The Seven Days child** (CHAR_001) | `01_Characters/` | ECU portrait | 85mm, f/2.8 | Harsh golden-hour, waxy skin | Plastic skin material, painted smile, Kodachrome look, child + bomb codename duality | Low |
| 2 | **Plastic Family Dinner** (CHAR_002-004 + ENV_002) | `01_Characters/` + `02_Environments/` | MS table scene | 35mm, f/5.6 | Warm interior pastel glow | Family group consistency, shared plastic material, cheerfulness-vs-dread mood | Low |
| 3 | **Desert Town Establishing** (ENV_001) | `02_Environments/` | Wide | 24mm, f/8 | Harsh desert sun, big sky | Town architecture, pastel palette, army-built symmetry, era lock ([YEAR]) | Low |
| 4 | **"Big Day" Countdown Object** (PROP_001) | `03_Props/` | ECU macro | 100mm, f/11 | Neutral studio, pastel | Prop design, atomic-age styling, dread signal without video | Low |

**Execution order:**
1. Generate CHAR_001 (Seven Days child) first — if the plastic skin/painted smile doesn't read as intentional uncanny valley, stop and adjust prompt before generating anything else.
2. Generate CHAR_002-004 + ENV_002 as a composite — validates group consistency and interior lighting.
3. Generate ENV_001 — validates the worldbuilding hook and color palette at scale.
4. Generate PROP_001 — validates the "tomorrow is the big day" dread object in isolation.

**Approval gate:** All 4 must pass QC (Part 2) before generating any additional stills or spending video credits.

---

## PART 2 — 2D Quality Control Rules

Inspect every still at 100% zoom while it is still a cheap 2D image. Fix via inpainting in Higgsfield Cinema Studio Image Mode (or external editor) before upscaling to 2K or using as a Soul ID Element.

### Visual Artifacts to Inspect (Priority Order)

| Artifact | What to Look For | Fix Method | Blocker? |
|----------|-----------------|------------|----------|
| **Skin material inconsistency** | Real skin pores, wrinkles, or organic texture on plastic family members | Inpaint with "waxy plastic skin, glossy, mold seams, painted smile" | YES — breaks consistency |
| **Smile logic failure** | Asymmetric, fading, or missing permanent painted smile on plastic family | Inpaint smile; lock as shared style reference | YES — core visual DNA |
| **Anachronistic elements** | Modern clothing, LED lights, contemporary signage, smartphones, modern cars | Inpaint out or regenerate with era-locked prompt | YES — breaks [YEAR] era lock |
| **Anatomy errors (non-plastic)** | Extra fingers, twisted limbs, merged faces on Army Officer (human skin) | Inpaint; human characters need clean anatomy | YES for human chars |
| **Morphing/seams** | Visible seams where plastic meets clothing or background | Inpaint edge blending; adjust lighting match | YES if visible at 100% |
| **Palette drift** | Colors shifting away from pastel pink/mint/mustard/sand/army-olive | Re-grade or regenerate with locked color palette | MED — fix before 2K upscale |
| **Lighting mismatch** | Inconsistent light direction between character and environment | Match lighting direction; regenerate with shared lighting reference | MED — fix before compositing |
| **Film grain/noise** | Excessive digital noise or missing Kodachrome grain texture | Add grain in post or regenerate with film-stock prompt | LOW — can fix in post |

### QC Workflow Per Still
1. Generate at 1K draft (1024x1024)
2. View at 100% zoom; check all artifacts above
3. If blocker found → inpaint or regenerate; do NOT proceed
4. If pass → mark as "APPROVED_DRAFT"
5. Upscale hero stills to 2K (2048x2048) only after approval
6. Register approved stills as Soul ID / Element in Higgsfield Cinema Studio

### Approval Checklist (per still)
- [ ] Plastic skin reads as intentional (not a generation error)
- [ ] Permanent painted smile present on plastic family
- [ ] No anachronistic elements ([YEAR] era lock)
- [ ] Color palette matches: pastel pink/mint/mustard/sand/army-olive
- [ ] Lighting matches film's golden-hour/neon-dusk temperature
- [ ] No visible morphing seams at 100% zoom
- [ ] Human characters (Army Officer) have clean anatomy

---

## PART 3 — Free 2D Animatic Test (Zero Video Credits)

Before spending any Higgsfield video credits, assemble the locked stills into a free animatic to test pacing, shot duration, and emotional tension.

### Tools (Free)
- **CapCut** (desktop or mobile) — fastest for quick animatic
- **DaVinci Resolve** (free version) — more control for sound layering
- **Alternative:** Any free NLE (iMovie, Shotcut, OpenShot)

### Animatic Assembly Steps

1. **Import all approved stills** from `04_Storyboard_Keyframes/` into the timeline in storyboard order (8 frames).

2. **Set clip durations:**
   - Opening town wide: 6 seconds
   - Character close-ups (Seven Days child, Officer): 4 seconds each
   - Family dinner MS: 5 seconds
   - Main Street WS: 5 seconds
   - Countdown object ECU: 4 seconds
   - Base at dusk WS: 5 seconds
   - Atomic flash hint: 3 seconds
   - **Total target runtime: ~36-40 seconds**

3. **Apply Ken Burns camera motion** (simulates Higgsfield I2V motion without spending credits):
   - Slow push-in on character close-ups (2-5% scale over duration)
   - Slow pan across town establishing shot
   - Subtle zoom on countdown object
   - Static tripod feel for most shots (atomic-age unhurried pace)

4. **Layer sound design** (free sound libraries or record your own):
   - Desert wind ambience (under all shots)
   - Distant siren (periodically, low in mix)
   - 1950s radio hum / static (interior shots)
   - Countdown beep (on countdown object shots)
   - Pre-flash silence (1 second before atomic flash hint)
   - Atomic rumble (on flash hint)
   - Theremin or music-box score (under cheerful shots for uncanny contrast)
   - Lip-synced cheerful dialogue placeholder (fixed smiles, upbeat tone)

5. **Test the emotional arc:**
   - Does cheerfulness vs. dread land?
   - Does the countdown object create tension?
   - Is the pacing unhurried enough (atomic-age dreamlike)?
   - Do the 4-6 second durations feel right?

6. **Iterate on stills, not video:**
   - If a shot feels wrong → go back to the still, adjust prompt/inpaint, re-export
   - Do NOT generate video until the animatic works

### Animatic Approval Gate
Before spending video credits:
- [ ] All 8 keyframes approved in QC (Part 2)
- [ ] Animatic plays at target runtime (~36-40s)
- [ ] Pacing feels unhurried and dreamlike
- [ ] Sound design carries emotional tension
- [ ] Visual DNA (plastic skin, palette, lighting) reads consistently across all frames

### Transition to Video (Phase 5, not in scope yet)
Once the animatic is approved:
1. Take each approved still as input to Higgsfield I2V
2. Apply motion directives from `05_Video_Motion_Notes/`
3. Generate one 4-6s clip at a time
4. Compare each clip to its animatic counterpart
5. Only keep clips that match the still's look and motion intent

---

## Credit Budget Summary

| Phase | Asset Type | Credit Cost | Status |
|-------|-----------|-------------|--------|
| Phase 4 Part 1 | 4 MVP stills (1K draft) | ~Low | Ready to execute |
| Phase 4 Part 2 | QC + inpainting (2D only) | ~Low (inpainting credits) | Ready to execute |
| Phase 4 Part 3 | Free animatic (CapCut/Resolve) | $0 | Ready to execute |
| Phase 5 (future) | Video I2V clips | High (per clip) | Wait for animatic approval |

**Rule:** Do not generate a single video frame until all 4 MVP stills pass QC and the free animatic is approved. This is the core low-credit discipline.
