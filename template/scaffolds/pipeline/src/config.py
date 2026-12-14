#==============================================================================#
#   config.py — pipeline configuration loader
#   Adapted from the "Little Boy" ideology: stills-first, low-credit.
#==============================================================================#

import yaml
from pathlib import Path

class PipelineConfig:
    def __init__(self, config_path="config/pipeline.yaml"):
        self.config_path = Path(config_path)
        self._data = {}
        self._load()

    def _load(self):
        if self.config_path.exists():
            with open(self.config_path) as f:
                self._data = yaml.safe_load(f) or {}

    def get(self, key, default=None):
        return self._data.get(key, default)

    @property
    def platform(self):
        return self.get("platform", "higgsfield")

    @property
    def mode(self):
        return self.get("mode", "image-to-video")

    @property
    def credit_gate_enabled(self):
        return self.get("credit_gate_enabled", True)

    @property
    def dry_run_default(self):
        return self.get("dry_run_default", True)