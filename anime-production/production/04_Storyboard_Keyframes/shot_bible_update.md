# Shot Bible Update — Storyboard Keyframe → Shot Mapping

**Project:** Anime Production  
**Phase:** 3 (Storyboard Keyframes) → Phase 5 (Video Motion Notes)  
**Source:** `production/04_Storyboard_Keyframes/storyboard_matrix.md` (Part B), `production/shot_status.csv`, `production/asset_registry.json`, `research/film_analysis.md` Section 5  
**Constraint:** Documentation only. No edits to blueprint/research files. All Soul IDs / reference_image_ids remain null until anchor stills are approved, upscaled to 2K, and registered as Elements in Higgsfield Cinema Studio.

---

## 1. Storyboard Keyframe → Shot Mapping (KF_001–008 → SH_001–012)

Eight storyboard keyframes (Part B) mapped to the twelve shots (SH_001–012) from `shot_status.csv`. Several shots share a keyframe/style frame; one keyframe (KF_008) serves two shots (SH_009 horizon + SH_011 family reaction).

| Keyframe | Shot ID | Shot Name (shot_status.csv) | Shot Type | Focal / Aperture | Style Frame Ref | Style Frame Name (asset_registry.json) |
|----------|---------|-----------------------------|-----------|------------------|-----------------|----------------------------------------|
| KF_001 | SH_001 | Opening Establishing | WS | 24mm / f/8 | SF_002 | Town establishing |
| KF_002 | SH_002 | Porch | MS | 85mm / f/2.8 | SF_003 | Family portrait |
| KF_003 | SH_003 | Dinner Table | MS | 35mm / f/5.6 | SF_004 | Living room dinner |
| KF_004 | SH_004 | Officer Close-up | ECU | 85mm / f/2.8 | SF_005 | Military close-up |
| KF_005 | SH_001 | Opening Establishing (Main Street angle) | WS | 28mm / f/8 | SF_002 | Town establishing |
| KF_006 | SH_010 | Countdown Graphic | ECU | 100mm macro / f/11 | SF_009 | Countdown graphic |
| KF_007 | SH_005 | Checkpoint | WS | 35mm / f/5.6 | SF_006 | Checkpoint |
| KF_008 | SH_009 | Horizon Atomic Flash | WS | 24mm / f/8 | SF_008 | Distant atomic test |

Notes:
- SH_001 is supported by two keyframes: KF_001 (town-wide establishing) and KF_005 (Main Street angle).
- KF_008 (atomic flash hint) serves both SH_009 (Horizon Atomic Flash) and SH_011 (Family Reaction — faces lit by atomic flash).
- SH_006 Observation Bunker and SH_008 Lemonade Close-up have no dedicated storyboard keyframe in the 8-frame set; SH_008 is covered by the material close-up style frame (SF_010).
- SH_007 TV Test Pattern and SH_003 Dinner Table share the living room dinner style frame (SF_004) — see §2.

---

## 2. Style Frame Sharing (per shot_bible findings)

Shots that share a single style frame (one locked look reused across cuts):

| Shot IDs | Shared Style Frame | Style Frame ID | Style Frame Name | Rationale |
|----------|-------------------|----------------|------------------|-----------|
| SH_003, SH_007 | Living room dinner | SF_004 | Living room dinner | SH_007 TV Test Pattern is the test-pattern TV that appears in the SH_003 dinner scene (ENV_002 model home interior includes the TV). |
| SH_008 | Material close-up | SF_010 | Material close-up | SH_008 Lemonade Close-up is an ECU macro of plastic skin/hand/glass — the uncanny material detail. |
| SH_009, SH_011 | Distant atomic test | SF_008 | Distant atomic test | SH_009 (horizon flash) and SH_011 (family faces lit by flash) both depict the atomic climax from SF_008. |
| SH_012 | Title card | SF_001 | Title card | SH_012 End Fade to White closes on the pastel-white/test-pattern title motif from SF_001. |

Additional style frame → shot links derived from the storyboard matrix:
- SH_001 / SH_005 → Town establishing (SF_002) — KF_001 / KF_005
- SH_002 → Family portrait (SF_003) — KF_002
- SH_003 → Living room dinner (SF_004) — KF_003
- SH_004 → Military close-up (SF_005) — KF_004
- SH_005 → Checkpoint (SF_006) — KF_007
- SH_010 → Countdown graphic (SF_009) — KF_006

---

## 3. Shot → Element / Style-Frame Summary (all 12 shots)

| Shot | Scene | Keyframe(s) | Style Frame | Composited Elements | Motion Category (05_Video_Motion_Notes) |
|------|-------|-------------|-------------|---------------------|-----------------------------------------|
| SH_001 | Opening Establishing | KF_001, KF_005 | SF_002 | ENV_001, PROP_002 / ENV_003, CHAR_006, PROP_002 | environmental |
| SH_002 | Porch | KF_002 | SF_003 | CHAR_001 | plastic_family |
| SH_003 | Dinner Table | KF_003 | SF_004 | CHAR_001–004, ENV_002, PROP_004 | plastic_family |
| SH_004 | Officer Close-up | KF_004 | SF_005 | CHAR_005, ENV_004 | military |
| SH_005 | Checkpoint | KF_007 | SF_006 | ENV_004, CHAR_006 | environmental |
| SH_006 | Observation Bunker | — | (ENV_005 bunker plate) | ENV_005, CHAR_006/CHAR_007 | military |
| SH_007 | TV Test Pattern | (via KF_003) | SF_004 | ENV_002 (test-pattern TV) | environmental |
| SH_008 | Lemonade Close-up | — | SF_010 | PROP_004 (lemonade glass/plastic hand) | plastic_family |
| SH_009 | Horizon Atomic Flash | KF_008 | SF_008 | ENV_001, ENV_004 | environmental |
| SH_010 | Countdown Graphic | KF_006 | SF_009 | PROP_001, PROP_004 | countdown_title |
| SH_011 | Family Reaction | KF_008 | SF_008 | ENV_001, ENV_004 | plastic_family |
| SH_012 | End Fade to White | — | SF_001 | (title card graphic) | countdown_title |

---

## 4. Open Items

- `reference_image_id` / Soul ID: null for every shot and keyframe until anchor stills pass QC (`qc_checklist.md`), are upscaled to 2K, and are registered as Elements in Higgsfield Cinema Studio (`asset_registry.json` `soul_id` field).
- SH_006 Observation Bunker and SH_008 Lemonade Close-up lack dedicated 8-frame keyframes; consider adding them if the storyboard expands beyond 8 frames.
- All 12 motion directives are `pending` in `motion_directives.yaml`; video generation is gated on the animatic approval per `credit_gate.md`.
