# 03_Props/

Folder for **"Anime Production"** prop/object prompt assets and locked prop reference stills.
Phase 2: PROJECT WORKSPACE & FOLDER TAXONOMY (Higgsfield AI — Soul Cinema / Cinema Studio).

## Purpose

Holds all text-prompt assets for generating and locking hero props and recurring objects: plastic-family accessories, atomic-age decor, military signage/equipment, [YEAR]s era tech, and "[placeholder hook]" countdown/test-site objects. Props are locked as consistent stills BEFORE any video is generated (stills-first, low-credit workflow).

Source: `assets/props_objects/` — mapped via symlinks in this folder (see `PROP_MAPPING.md`).

## What goes inside

| Prop category | Source asset (mapped) | Consistency note |
|---------------|----------------------|------------------|
| Plastic family accessories | `plastic_props_prompt.txt` | Dolls, toy trucks, lemonade glasses, picnic baskets; no condensation, no crumbs, molded plastic like the family |
| Atomic-age decor | `atomic_age_decor_prompt.txt` | Starburst clocks, boomerang shapes, atom motifs; recurs in town and home, ties family to the bomb |
| Military props | `military_props_prompt.txt` | Radios, ammo crates, "RESTRICTED AREA" signage, barbed wire; olive-drab stencil typography |
| Era objects ([YEAR]s tech) | `era_objects_prompt.txt` | Rotary phone, B&W TV with test pattern, slide rules, clipboards, Geiger counters; era lock, no anachronisms |
| Big-day objects | `the_big_day_objects_prompt.txt` | Countdown calendar, test-site signage, dosimeter badges, fallout shelter brochures; structural spine |

## Naming convention (files)

Generated prop assets follow the pattern below. Prompt `.txt` files are mapped read-only from `assets/props_objects/` and must NOT be edited here — edit the source in `assets/` instead.

```
{NNN}_{prop_category}_{object}_v{VERSION}{SUFFIX}.{ext}
```

- `{NNN}` — zero-padded shot sequence number (001, 002, ...)
- `{prop_category}` — snake_case category (e.g., `plastic_prop`, `atomic_decor`, `military_prop`, `era_object`, `big_day_object`)
- `{object}` — snake_case specific object (e.g., `lemonade_glass`, `starburst_clock`, `restricted_area_sign`, `geiger_counter`, `countdown_calendar`)
- `{VERSION}` — `v1`, `v2`, ... increment per regeneration
- `{SUFFIX}` — optional marker:
  - `_ANCHOR` — canonical locked prop still; reused so the same lemonade glass/countdown graphic/recurring object matches across cuts
  - `_REF` — reference still used for compositing into shots
  - `_PLATE` — still plate intended as image-to-video input frame
- `{ext}` — `.png` for stills

Examples:
- `001_plastic_prop_lemonade_glass_v1_ANCHOR.png` — canonical lemonade glass (appears on porch and at table)
- `002_big_day_object_countdown_calendar_v1_ANCHOR.png` — canonical countdown graphic (structural spine)
- `003_military_prop_restricted_area_sign_v1.png` — checkpoint signage
- `004_atomic_decor_starburst_clock_v1.png` — living-room decor

## Consistency rules

- Props must be consistent across cuts: the same lemonade glass, countdown graphic, and test-pattern TV recur.
- Record seed per prop family so texture, color, and stencil lettering stay stable.
- No anachronisms: technology and costume locked to [YEAR].

## Credit budget note

Prop stills are cheap; prop video is expensive. Every recurring prop must have a locked `_ANCHOR` still approved before video credits are spent. The `_ANCHOR` suffix marks credit-protected assets — the same prop image is reused across cuts instead of regenerating.
