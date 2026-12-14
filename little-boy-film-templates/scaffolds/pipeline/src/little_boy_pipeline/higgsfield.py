"""Higgsfield.ai platform client (stub).

No official Python SDK confirmed at scaffolding time. Every method here is a
placeholder that raises ``NotImplementedError`` until a REST contract or SDK is
integrated. Do not call these in production runs without a real backend.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass
class Job:
    job_id: str
    status: str  # queued | running | completed | failed
    output_url: Optional[str] = None
    error: Optional[str] = None


class HiggsfieldClient:
    """Minimal client skeleton for {{platform}} image-to-video generation."""

    def __init__(self, api_key: str, base_url: str = "{{higgsfield_api_base}}"):
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")

    def auth(self) -> bool:
        """Verify API credentials. Stub: always raises."""
        raise NotImplementedError("Stub: {{platform}} auth contract not confirmed")

    def upload(self, file_path: str) -> str:
        """Upload an asset and return a public URL. Stub: always raises."""
        raise NotImplementedError("Stub: {{platform}} upload contract not confirmed")

    def generate_i2v(
        self,
        image_url: str,
        prompt: str,
        duration_s: int = {{default_duration_s}},
        motion_strength: float = {{default_motion_strength}},
        fps: int = {{default_fps}},
        resolution: str = "{{default_resolution}}",
        character_soul_id: Optional[str] = None,
        style_reference_url: Optional[str] = None,
    ) -> Job:
        """Start an image-to-video job. Stub: always raises."""
        raise NotImplementedError("Stub: {{platform}} generate_i2v contract not confirmed")

    def get_job(self, job_id: str) -> Job:
        """Poll a single job's status. Stub: always raises."""
        raise NotImplementedError("Stub: {{platform}} get_job contract not confirmed")

    def list_jobs(self, limit: int = 50) -> list[Job]:
        """List recent jobs. Stub: always raises."""
        raise NotImplementedError("Stub: {{platform}} list_jobs contract not confirmed")
