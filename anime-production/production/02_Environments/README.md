# 02_Environments/

Folder for **"Anime Production"** environment prompt assets and locked environment style frames.
Phase 2: PROJECT WORKSPACE & FOLDER TAXONOMY (Higgsfield AI — Soul Cinema / Cinema Studio).

## Purpose

Holds all text-prompt assets for generating and locking the recurring locations of the film: the army-built desert town, model home, front porch, Main Street, base perimeter, observation bunker, and distant atomic test site. Environments are locked as style references BEFORE any video is generated (stills-first, low-credit workflow).

Source: `assets/environments/` — mapped via symlinks in this folder (see `ENVIRONMENT_MAPPING.md`).

## What goes inside

| Location (story function) | Source asset (mapped) | Visual signature |
|---------------------------|----------------------|------------------|
| Desert town — establishing / the fake world | `desert_town_prompt.txt` | Identical pastel ranch homes, white picket fences, Quonset huts, guard towers, barbed wire |
| Army base — military presence / perimeter | `army_base_prompt.txt` | Barracks, hangars, canvas tents, jeeps, watchtowers, sandbagged positions |
| Town interiors — family dinner / plastic perfection | `town_interiors_prompt.txt` | Formica kitchen, rotary phone, test-pattern TV, pastel furniture, no condensation |
| Desert landscape — open desert, big sky | `desert_landscape_prompt.txt` | Dusty roads, layered ridgelines, Joshua trees, scrub, atmospheric perspective |
| Street scene — Main Street / convoys | `street_scene_prompt.txt` | [YEAR]s cars, storefronts, street lamps, plastic families frozen on sidewalks |

## Naming convention (files)

Generated environment assets follow the pattern below. Prompt `.txt` files are mapped read-only from `assets/environments/` and must NOT be edited here — edit the source in `assets/` instead.

```
{NNN}_{location}_{shot_type}_v{VERSION}{SUFFIX}.{ext}
```

- `{NNN}` — zero-padded shot sequence number (001, 002, ...)
- `{location}` — snake_case location key (e.g., `desert_town`, `army_base`, `town_interior`, `desert_landscape`, `street_scene`, `front_porch`, `base_perimeter`, `observation_bunker`, `test_site`)
- `{shot_type}` — `establishing`, `wide`, `medium`, `closeup`, `detail`, `plate`
- `{VERSION}` — `v1`, `v2`, ... increment per regeneration
- `{SUFFIX}` — optional marker:
  - `_ANCHOR` — canonical locked style frame for the location; reused as Higgsfield style reference so re-generating a shot months later matches
  - `_REF` — style reference applied across cuts in the same location
  - `_PLATE` — still plate intended as image-to-video input frame
- `{ext}` — `.png` for stills/style frames

Examples:
- `001_desert_town_establishing_v1_ANCHOR.png` — canonical town establishing style frame
- `002_army_base_wide_v1_ANCHOR.png` — canonical army base wide shot
- `003_town_interior_medium_v1.png` — living room medium shot
- `004_desert_landscape_wide_v1_PLATE.png` — desert plate for I2V input

## Consistency rules

- Each environment gets its own style frame(s) and style-reference image so lighting, architecture, and palette match across cuts.
- Record scene number, shot type, camera move, motion strength, references, style reference, prompt, and seed per shot (shot bible).
- Lock color palette: pastel pink, mint, mustard, desert sand, army olive.

## Credit budget note

Environment stills are cheap; environment video is expensive. Every location must have a locked `_ANCHOR` style frame approved before video credits are spent on that location. The `_ANCHOR` suffix marks credit-protected assets.
