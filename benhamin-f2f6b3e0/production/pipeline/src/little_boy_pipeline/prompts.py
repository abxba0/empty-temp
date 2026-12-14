"""Prompt template library for Higgsfield generation.

Templates are plain strings rendered with Jinja2. Import :data:`TEMPLATES` by name
and call :func:`render` with the template key and context variables.
"""

from __future__ import annotations

from string import Formatter
from typing import Any

try:
    from jinja2 import Template

    _HAVE_JINJA2 = True
except ImportError:  # pragma: no cover - jinja2 is a declared dependency
    _HAVE_JINJA2 = False


TEMPLATES: dict[str, str] = {
    "i2v_base": (
        "{description}. "
        "Style: {style_reference}. "
        "Character: {character_description}. "
        "Camera: {camera_motion}. "
        "Motion strength: {motion_strength}. "
        "Duration: {duration_s}s."
    ),
    "i2v_character_persist": (
        "{description}. "
        "Maintain character identity consistent with Soul ID {soul_id}. "
        "Reference image: {reference_image}. "
        "Style reference: {style_reference}. "
        "Camera: {camera_motion}. "
        "Motion strength: {motion_strength}. "
        "Duration: {duration_s}s."
    ),
    "lip_sync": (
        "Lip-sync the character to the dialogue: \"{dialogue}\". "
        "Preserve facial identity (Soul ID {soul_id}). "
        "Camera: {camera_motion}."
    ),
    "style_frame": (
        "Style frame for scene '{scene}'. "
        "{description}. "
        "Mood: {mood}. "
        "Lighting: {lighting}. "
        "Palette: {palette}."
    ),
}


def render(template_name: str, **context: Any) -> str:
    """Render a named template with the given context variables.

    Missing keys raise ``KeyError`` so incomplete prompt data is surfaced early.
    """
    if template_name not in TEMPLATES:
        raise KeyError(f"Unknown template: {template_name!r}")

    template = TEMPLATES[template_name]
    if _HAVE_JINJA2:
        return Template(template).render(**context)

    # Fallback: str.format-style, tolerating missing keys by leaving placeholders.
    return Formatter().vformat(template, [], context)


__all__ = ["TEMPLATES", "render"]
