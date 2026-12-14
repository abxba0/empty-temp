# Storyboard Mapping — {{project_name}}

Template for storyboard mapping documentation. Maps the shot bible to
animatic keyframes and composite instructions. Zero video credits used in
this phase.

Variable naming convention: {{camelCase}} or {{snake_case}}

---

## PART A — Base Elements

Generate anchor stills on neutral backgrounds (zero video credits):
- Characters: {{characters}}
- Environments: {{environments}}
- Props: {{props}}

## PART B — Storyboard Keyframes

Composite {{keyframe_count}} storyboard keyframes in Cinema Studio Image Mode.
Set focal length, aperture, blocking per frame. Lock {{style_reference}} +
{{palette}}. Export PNG keyframes for the free animatic.

| Keyframe | Shot ID | Scene | Type | Focal | Aperture | Duration |
|----------|---------|-------|------|-------|----------|----------|
| KF_001 | {{shot_id_1}} | {{scene_1}} | {{shot_type_1}} | {{focal_length_1}} | {{aperture_1}} | {{duration_s_1}}s |
| KF_002 | {{shot_id_2}} | {{scene_2}} | {{shot_type_2}} | {{focal_length_2}} | {{aperture_2}} | {{duration_s_2}}s |
| KF_003 | {{shot_id_3}} | {{scene_3}} | {{shot_type_3}} | {{focal_length_3}} | {{aperture_3}} | {{duration_s_3}}s |

**Animatic total runtime: {{total_runtime}} (target {{target_runtime}}).**

## PART C — Composite Workflow (zero video credits)

1. Generate anchors on neutral backgrounds → save as Soul IDs / Elements
2. Composite in Image Mode per storyboard
3. Set focal length/aperture/blocking per frame
4. Lock {{style_reference}} + {{palette}} across all frames
5. Export PNG keyframes

---

## Instantiation checklist

- [ ] Replace all {{variables}} with project values
- [ ] Generate all base elements (zero video credits)
- [ ] Composite {{keyframe_count}} keyframes
- [ ] Export PNG keyframes for free animatic
- [ ] Confirm {{keyframe_count}} keyframes map to {{shot_count}} shots