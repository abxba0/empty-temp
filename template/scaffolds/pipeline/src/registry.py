#==============================================================================#
#   registry.py — asset/shot registry for the pipeline
#   Adapted from the "Little Boy" ideology: stills-first, low-credit.
#==============================================================================#

import json
from pathlib import Path
from typing import Optional

class Registry:
    def __init__(self, registry_path="production/asset_registry.json"):
        self.registry_path = Path(registry_path)
        self._data = {}
        self._load()

    def _load(self):
        if self.registry_path.exists():
            with open(self.registry_path) as f:
                self._data = json.load(f)

    def get_asset(self, asset_id: str) -> Optional[dict]:
        return self._data.get("assets", {}).get(asset_id)

    def set_soul_id(self, asset_id: str, soul_id: str):
        if "assets" in self._data and asset_id in self._data["assets"]:
            self._data["assets"][asset_id]["soul_id"] = soul_id
            self._save()

    def _save(self):
        with open(self.registry_path, 'w') as f:
            json.dump(self._data, f, indent=2)

    @property
    def credit_gate(self) -> dict:
        return self._data.get("credit_gate", {})

    def set_gate_open(self, open: bool):
        self._data.setdefault("credit_gate", {})["gate_open"] = open
        self._save()