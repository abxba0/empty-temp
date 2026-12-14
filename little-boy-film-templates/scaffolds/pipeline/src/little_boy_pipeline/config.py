"""Pipeline configuration loading.

Reads ``config/pipeline.yaml`` and exposes a :class:`PipelineConfig` dataclass whose
fields mirror the YAML keys. :meth:`PipelineConfig.from_env` overlays the
``{{HIGGSFIELD_API_KEY_ENV}}`` environment variable on top of the file-backed config.
"""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

import yaml


@dataclass
class PipelineConfig:
    output_dir: str = "{{output_dir}}"
    temp_dir: str = "{{temp_dir}}"
    higgsfield_api_base: str = "{{higgsfield_api_base}}"
    default_duration_s: int = {{default_duration_s}}
    default_motion_strength: float = {{default_motion_strength}}
    default_fps: int = {{default_fps}}
    default_resolution: str = "{{default_resolution}}"
    higgsfield_api_key: Optional[str] = None

    @classmethod
    def from_file(cls, path: str | Path | None = None) -> "PipelineConfig":
        """Load configuration from a YAML file.

        Defaults to ``config/pipeline.yaml`` relative to the pipeline root.
        Missing or empty files fall back to the dataclass defaults.
        """
        if path is None:
            path = Path(__file__).resolve().parents[2] / "config" / "pipeline.yaml"
        path = Path(path)

        data: dict = {}
        if path.exists():
            with path.open("r", encoding="utf-8") as fh:
                loaded = yaml.safe_load(fh)
                if isinstance(loaded, dict):
                    data = loaded

        return cls(**data)

    @classmethod
    def from_env(cls) -> "PipelineConfig":
        """Load from file, then override ``higgsfield_api_key`` from env."""
        cfg = cls.from_file()
        api_key = os.getenv("{{HIGGSFIELD_API_KEY_ENV}}")
        if api_key:
            cfg.higgsfield_api_key = api_key
        return cfg

    @classmethod
    def load(cls) -> "PipelineConfig":
        """Convenience alias for :meth:`from_env`."""
        return cls.from_env()
