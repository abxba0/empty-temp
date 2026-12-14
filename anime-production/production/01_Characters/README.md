# 01_Characters/

Folder for **"Anime Production"** character prompt assets and locked character reference sheets.
Phase 2: PROJECT WORKSPACE & FOLDER TAXONOMY (Higgsfield AI — Soul Cinema / Cinema Studio).

## Purpose

Holds all text-prompt assets for generating and locking recurring characters so they stay visually consistent across every still image and every image-to-video shot. Characters are locked BEFORE any video is generated (stills-first, low-credit workflow).

Source: `assets/characters/` — mapped via symlinks in this folder (see `CHARACTER_MAPPING.md`).

## What goes inside

| Subcategory | Source asset (mapped) | Role |
|-------------|----------------------|------|
| Protagonist | `anime_production_prompt.txt` | Hero [child] — knickerbockers/short pants, cowlick, oversized painted smile, waxy skin |
| Plastic family | `plastic_family_prompt.txt` | Father, mother, sister — mannequins, permanent painted smiles, plastic skin |
| Military | `army_personnel_prompt.txt` | Soldiers/officers — olive drab, normal skin, grave expression; the only "real" humans |
| Background | `townspeople_prompt.txt` | Background desert-town residents — plastic aesthetic, varied pastel palettes |
| Consistency notes | `character_consistency_notes.txt` | Character reference, seed locking, style reference, per-character file naming |

## Naming convention (files)

Generated character assets follow the pattern below. Prompt `.txt` files are mapped read-only from `assets/characters/` and must NOT be edited here — edit the source in `assets/` instead.

```
{NNN}_{subject}_{shot_type}_v{VERSION}{SUFFIX}.{ext}
```

- `{NNN}` — zero-padded shot sequence number (001, 002, ...)
- `{subject}` — snake_case character name (e.g., `anime_production`, `plastic_family`, `army_officer`, `townspeople`)
- `{shot_type}` — `portrait`, `closeup`, `full_body`, `3_4_view`, `profile`, `group`
- `{VERSION}` — `v1`, `v2`, ... increment per regeneration
- `{SUFFIX}` — optional marker:
  - `_ANCHOR` — canonical base/reference image locked as the character's permanent look (Soul ID / Element). Never regenerate without recording a new seed.
  - `_REF` — style/character reference used across shots
  - `_SHEET` — reference-sheet composite (front, 3/4, profile, expression variants)
- `{ext}` — `.png` for stills, `.mp4` for any video (video only after stills are locked)

Examples:
- `001_anime_production_portrait_v1_ANCHOR.png` — canonical locked base portrait of Anime Production
- `002_plastic_family_group_v1_ANCHOR.png` — canonical family portrait on the porch
- `003_army_officer_portrait_v1.png` — officer portrait, non-anchor variant
- `004_anime_production_closeup_v2.png` — regenerated close-up (seed recorded)

## Consistency rules

- Generate ONE canonical base image per character first; mark it `_ANCHOR`.
- Reuse that base image as Higgsfield character reference / Soul ID for all subsequent shots.
- Record and reuse the same seed per character (see `character_consistency_notes.txt`).
- Apply the shared atomic-age/Kodachrome style reference on every generation.
- Prefer image-to-video with the anchor image as input frame; never text-to-video for recurring characters.

## Credit budget note

Character stills are cheap; character video is expensive. Every character shot must have a locked `_ANCHOR` still approved before a single video credit is spent. The `_ANCHOR` suffix marks credit-protected assets: once locked, regenerate only when the story demands a deliberate change.
