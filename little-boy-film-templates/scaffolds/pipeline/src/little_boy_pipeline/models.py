"""Core data models for the {{project_title}} pipeline.

Dataclasses: ``Shot``, ``Asset``, ``StyleFrame``, ``Character``.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from pathlib import Path
from typing import Optional


class ShotStatus(str, Enum):
    PENDING = "pending"
    QUEUED = "queued"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    REJECTED = "rejected"


@dataclass
class Asset:
    """A registered production asset (image, video, audio, style reference)."""

    id: str
    kind: str  # image | video | audio | style_reference
    path: Path
    url: Optional[str] = None
    metadata: dict = field(default_factory=dict)
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass
class Character:
    """A persistent character, keyed by Higgsfield Soul/Element ID when available."""

    id: str
    name: str
    soul_id: Optional[str] = None  # Higgsfield Soul / Element ID
    reference_image: Optional[Path] = None
    description: str = ""
    metadata: dict = field(default_factory=dict)


@dataclass
class StyleFrame:
    """A still style reference frame used to guide generation."""

    id: str
    path: Path
    description: str = ""
    url: Optional[str] = None
    metadata: dict = field(default_factory=dict)


@dataclass
class Shot:
    """A single shot in the production, with generation status tracking."""

    id: str
    scene: str
    description: str
    character_ids: list[str] = field(default_factory=list)
    style_frame_id: Optional[str] = None
    duration_s: int = {{default_duration_s}}
    motion_strength: float = {{default_motion_strength}}
    fps: int = {{default_fps}}
    resolution: str = "{{default_resolution}}"
    status: ShotStatus = ShotStatus.PENDING
    job_id: Optional[str] = None  # Higgsfield job ID
    asset_id: Optional[str] = None
    output_path: Optional[Path] = None
    error: Optional[str] = None
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
