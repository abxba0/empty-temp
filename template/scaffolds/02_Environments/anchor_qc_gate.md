# Anchor QC Gate — {{project_name}}

Template for environment anchor QC gate documentation. Defines the QC rules
and blocker classification (YES / MEDIUM / NO) for environment anchors before
they are registered as Soul IDs / Elements.

Variable naming convention: {{camelCase}} or {{snake_case}}

---

## QC Rules (QC-01 to QC-08)

| Rule | Check | Classification | Fix Method |
|------|-------|----------------|------------|
| QC-01 | Era lock — no post-{{era}} technology or clothing | YES blocker | Regenerate with era-correct props |
| QC-02 | Palette match — no palette drift from {{palette}} | YES blocker | Regenerate with correct palette |
| QC-03 | Lighting match — constant {{lighting}} direction/temperature | YES blocker | Regenerate with matching lighting |
| QC-04 | Skin material consistency — {{skin_material}} only where applicable | YES blocker | Regenerate with correct material |
| QC-05 | Smile logic — {{expression}} only where applicable | YES blocker | Regenerate with correct expression |
| QC-06 | Focal length — {{focal_length}} used correctly for shot type | MEDIUM | Note in shot bible, adjust next take |
| QC-07 | Aperture — {{aperture}} used correctly | MEDIUM | Note in shot bible, adjust next take |
| QC-08 | Anachronism check — no flat screens, modern vehicles, neon | YES blocker | Regenerate, inpaint blockers |

---

## Per-Anchor Approval Checklist

Duplicate this block for each environment anchor.

### {{env_id}} — {{environment_name}}

- [ ] QC-01: Era lock — PASS / FAIL
- [ ] QC-02: Palette match — PASS / FAIL
- [ ] QC-03: Lighting match — PASS / FAIL
- [ ] QC-04: Skin material consistency — PASS / FAIL
- [ ] QC-05: Smile logic — PASS / FAIL
- [ ] QC-06: Focal length — PASS / FAIL
- [ ] QC-07: Aperture — PASS / FAIL
- [ ] QC-08: Anachronism check — PASS / FAIL

**All YES-blockers resolved:** {{qc_all_passed}}
**Ready for 2K upscale and {{soul_id}} registration:** {{qc_ready}}

---

## Instantiation checklist

- [ ] Replace all {{variables}} with project values
- [ ] Duplicate the Per-Anchor Approval Checklist for each anchor
- [ ] All YES-blockers must be resolved before registration