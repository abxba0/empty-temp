"""Asset registry and shot status tracker.

Assets and shots are persisted as JSONL under the data directory. The in-memory
indexes are rebuilt from disk on construction so multiple processes can share the
same registry files.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Optional

from .models import Asset, Shot, ShotStatus


class Registry:
    def __init__(self, data_dir: str | Path = "{{data_dir}}"):
        self.data_dir = Path(data_dir)
        self.registry_dir = self.data_dir / "registry"
        self.registry_dir.mkdir(parents=True, exist_ok=True)
        self.assets_file = self.registry_dir / "assets.jsonl"
        self.shots_file = self.registry_dir / "shots.jsonl"

        self._assets: dict[str, Asset] = {}
        self._shots: dict[str, Shot] = {}
        self._load()

    # ------------------------------------------------------------------ load
    def _load(self) -> None:
        for path, store, factory in (
            (self.assets_file, self._assets, Asset),
            (self.shots_file, self._shots, Shot),
        ):
            if not path.exists():
                continue
            with path.open("r", encoding="utf-8") as fh:
                for line in fh:
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        obj = factory(**json.loads(line))
                    except TypeError:
                        # Schema drift: skip malformed rows rather than crash.
                        continue
                    store[obj.id] = obj

    # ---------------------------------------------------------------- assets
    def register_asset(self, asset: Asset) -> None:
        self._assets[asset.id] = asset
        self._append(self.assets_file, asset)

    def get_asset(self, asset_id: str) -> Optional[Asset]:
        return self._assets.get(asset_id)

    def list_assets(self, kind: Optional[str] = None) -> list[Asset]:
        assets = list(self._assets.values())
        if kind is not None:
            assets = [a for a in assets if a.kind == kind]
        return assets

    # ---------------------------------------------------------------- shots
    def record_shot(self, shot: Shot) -> None:
        self._shots[shot.id] = shot
        self._append(self.shots_file, shot)

    def get_shot(self, shot_id: str) -> Optional[Shot]:
        return self._shots.get(shot_id)

    def list_shots(self, status: Optional[ShotStatus] = None) -> list[Shot]:
        shots = list(self._shots.values())
        if status is not None:
            shots = [s for s in shots if s.status == status]
        return shots

    def update_shot_status(
        self,
        shot_id: str,
        status: ShotStatus,
        job_id: Optional[str] = None,
        error: Optional[str] = None,
        output_path: Optional[str] = None,
    ) -> Optional[Shot]:
        shot = self._shots.get(shot_id)
        if shot is None:
            return None

        from dataclasses import replace

        shot = replace(
            shot,
            status=status,
            job_id=job_id if job_id is not None else shot.job_id,
            error=error if error is not None else shot.error,
            output_path=Path(output_path) if output_path is not None else shot.output_path,
        )
        self._shots[shot_id] = shot
        # Rewrite the shots file to keep status consistent on disk.
        self._rewrite(self.shots_file, list(self._shots.values()))
        return shot

    # ---------------------------------------------------------------- io
    @staticmethod
    def _append(path: Path, obj: object) -> None:
        from dataclasses import asdict

        with path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(asdict(obj), default=str) + "\n")

    @staticmethod
    def _rewrite(path: Path, objs: list[object]) -> None:
        from dataclasses import asdict

        with path.open("w", encoding="utf-8") as fh:
            for obj in objs:
                fh.write(json.dumps(asdict(obj), default=str) + "\n")
