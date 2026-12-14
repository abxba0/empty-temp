"""Prompt template renderer for the "Anime Production" AI film pipeline.

Loads Jinja2 templates from the ``prompts/`` directory and default variable
values from ``prompts.yaml``. Provides a single entry point::

    from prompts import render

    prompt = render("character_portrait", **{"CHAR_001": {...}})  # or per-asset
    prompt = render("i2v_shot", shot_id="SHOT_001")              # uses defaults

Render returns a ready-to-use prompt string for Higgsfield / Midjourney / Flux.
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any, Dict

try:
    import yaml  # type: ignore
except ImportError:  # pragma: no cover - PyYAML optional at import time
    yaml = None

try:
    from jinja2 import Template, Environment, FileSystemLoader, StrictUndefined  # type: ignore
except ImportError:  # pragma: no cover - Jinja2 optional at import time
    Template = None  # type: ignore[assignment]


TEMPLATE_DIR = Path(__file__).resolve().parent
DEFAULTS_FILE = TEMPLATE_DIR / "prompts.yaml"

# ---------------------------------------------------------------------------
# Template -> defaults section mapping in prompts.yaml
# ---------------------------------------------------------------------------
TEMPLATE_SECTIONS: Dict[str, str] = {
    "character_portrait": "character_portrait",
    "environment_establishing": "environment_establishing",
    "prop_closeup": "prop_closeup",
    "style_frame": "style_frame",
    "i2v_shot": "i2v_shot",
}


def _load_defaults() -> Dict[str, Any]:
    """Load the prompts.yaml registry (returns {} if PyYAML is missing)."""
    if yaml is None or not DEFAULTS_FILE.exists():
        return {}
    with DEFAULTS_FILE.open("r", encoding="utf-8") as fh:
        return yaml.safe_load(fh) or {}


def _resolve_constants(value: Any, constants: Dict[str, str]) -> Any:
    """Recursively replace {{ constants.KEY }} references with their values."""
    if isinstance(value, str):
        pattern = re.compile(r"{{\s*constants\.([A-Za-z0-9_]+)\s*}}")
        return pattern.sub(lambda m: constants.get(m.group(1), m.group(0)), value)
    if isinstance(value, dict):
        return {k: _resolve_constants(v, constants) for k, v in value.items()}
    if isinstance(value, list):
        return [_resolve_constants(v, constants) for v in value]
    return value


def _get_env() -> Environment:
    """Build a Jinja2 environment loading templates from this package dir."""
    if Template is None:  # pragma: no cover
        raise RuntimeError("Jinja2 is not installed. `pip install jinja2`.")
    return Environment(
        loader=FileSystemLoader(str(TEMPLATE_DIR)),
        undefined=StrictUndefined,
        keep_trailing_newline=True,
    )


def render(template_name: str, **variables: Any) -> str:
    """Render a prompt template to a string.

    Parameters
    ----------
    template_name:
        One of: character_portrait, environment_establishing, prop_closeup,
        style_frame, i2v_shot. The corresponding ``.j2`` file is loaded from
        this directory.
    **variables:
        Template variables. Any variable not supplied is filled from the
        ``defaults`` section of ``prompts.yaml`` keyed by asset ID. For the
        ``i2v_shot`` template you may pass ``shot_id`` (e.g. ``"SHOT_001"``)
        to pull that shot's default variable set.

    Returns
    -------
    str
        The rendered prompt.
    """
    defaults = _load_defaults()
    constants = defaults.get("constants", {}) or {}
    template_defaults = (
        defaults.get("defaults", {}).get(TEMPLATE_SECTIONS[template_name], {})
        if template_name in TEMPLATE_SECTIONS
        else {}
    )
    template_defaults = _resolve_constants(template_defaults, constants)

    # Resolve per-asset defaults when an asset id / shot id is given.
    asset_id = variables.pop("asset_id", None) or variables.pop("shot_id", None)
    if asset_id and asset_id in template_defaults:
        merged: Dict[str, Any] = dict(template_defaults[asset_id])
        merged.update(variables)
        variables = merged
    else:
        merged = dict(template_defaults)
        merged.update(variables)

    env = _get_env()
    template = env.get_template(f"{template_name}.j2")
    return template.render(**merged)


def render_asset(template_name: str, asset_id: str, **overrides: Any) -> str:
    """Convenience: render ``template_name`` for a given asset ID.

    Pulls that asset's default variable values from ``prompts.yaml`` and
    applies any keyword overrides.
    """
    return render(template_name, asset_id=asset_id, **overrides)


def render_shot(shot_id: str, **overrides: Any) -> str:
    """Convenience: render an I2V shot by shot ID (e.g. ``"SHOT_001"``)."""
    return render("i2v_shot", shot_id=shot_id, **overrides)


__all__ = ["render", "render_asset", "render_shot", "TEMPLATE_DIR", "DEFAULTS_FILE"]
