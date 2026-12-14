# assets/characters/

Character prompt library for **"Benhamin"** — Phase 1 of the AI film project
(Higgsfield.ai).

## Film brief
[SETTING: LOCATION, YEAR]. The army built a perfect desert town filled with smiling plastic
families. Tomorrow is the big day.
Aesthetic: 1950s atomic-age retro sci-fi, desert town, surreal plastic
families, military presence.

## Folder purpose
This folder contains detailed text-prompt files for generating consistent
characters across images (Midjourney / Flux / Higgsfield image) and video
(Higgsfield text-to-video / image-to-video). Each prompt includes:

- Image generation prompt
- Video generation prompt (motion, camera movement)
- Negative prompt / what to avoid
- Suggested settings (aspect ratio, model, motion strength)

## Files

| File | Description |
|------|-------------|
| `the_little_boy_prompt.txt` | Protagonist — young boy, 1955 Nevada, plastic-family style, atomic-age clothing |
| `plastic_family_prompt.txt` | Smiling plastic mother-father-sister family mannequins, retro 1950s suburban look |
| `army_personnel_prompt.txt` | 1955 US Army soldiers/officers in desert base uniforms |
| `townspeople_prompt.txt` | Background desert town residents, plastic-family aesthetic |
| `character_consistency_notes.txt` | How to keep characters consistent across images and video in Higgsfield (character reference, seed, style reference) |

## Usage
1. Generate a canonical base image per character using its prompt file.
2. Use that base image as a character reference (`--cref` / image reference) for all subsequent shots of that character.
3. Lock and reuse the seed per character (see `character_consistency_notes.txt`).
4. Apply the shared atomic-age/Kodachrome style reference on every generation.
5. For video, prefer image-to-video with the base image as input frame; keep motion strength low-medium so mannequins stay largely static.

## Consistency
Read `character_consistency_notes.txt` before generating any character asset. It
defines the character-reference, seed-locking, and style-reference workflow that
keeps the Benhamin, the plastic family, army personnel, and townspeople
visually consistent across the whole film.

## Generated assets
Rendered images and videos should be saved under `assets/characters/generated/`
following the naming convention in `character_consistency_notes.txt`.