# Color Grade Notes — {{project_name}}

Template for Kodachrome/Technicolor color grade documentation. Defines the RGB
curve LUT knots and film texture parameters for {{project_name}}.

Variable naming convention: {{camelCase}} or {{snake_case}}

---

## RGB Curve LUT (Kodachrome / Technicolor emulation)

| Channel | Input → Output knots |
|---------|---------------------|
| Red   | 0→8, 48→60, 128→132, 196→208, 255→252 |
| Green | 0→8, 48→56, 128→126, 196→200, 255→242 |
| Blue  | 0→18, 48→72, 128→130, 196→190, 255→230 |

---

## Film Texture

| Parameter | Value | Notes |
|-----------|-------|-------|
| Film grain | sigma≈6 | 35mm film grain |
| Gate weave | ±1.0px, ±0.35° | Slight frame weave |
| Chromatic aberration | ±1px x, ±0.6px y (red/blue) | Slight color fringing |
| Halation | around hard highlights | Kodachrome bloom |
| Vignette | slight | Corner darkening |

---

## Instantiation checklist

- [ ] Replace all {{variables}} with project values
- [ ] RGB curve LUT applied to all shots
- [ ] Film grain, gate weave, chromatic aberration applied
- [ ] Grade validated against {{style_reference}} (no palette drift)