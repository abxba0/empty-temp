#==============================================================================#
#   models.py — data models for the pipeline
#   Adapted from the "Little Boy" ideology: stills-first, low-credit.
#==============================================================================#

from dataclasses import dataclass, field
from typing import Optional, List

@dataclass
class Shot:
    shot_id: str
    scene: int
    shot_type: str
    description: str
    camera: str
    focal_length: Optional[str]
    aperture: Optional[str]
    lighting: str
    characters: List[str] = field(default_factory=list)
    environment: Optional[str] = None
    props: List[str] = field(default_factory=list)
    motion_strength: float = 0.4
    duration_s: int = 5
    style_frame_ref: str = ""
    reference_image: Optional[str] = None
    prompt: str = ""
    negative_prompt: str = ""
    seed: Optional[int] = None
    status: str = "storyboarded"
    qc_passed: bool = False
    approved_for_video: bool = False
    clip_path: Optional[str] = None
    take_number: int = 0
    video_credits_spent: float = 0.0

@dataclass
class Asset:
    asset_id: str
    template: str
    credit_tier: str
    status: str
    soul_id: Optional[str] = None

@dataclass
class ProjectConfig:
    project_name: str
    setting: str
    era: str
    aesthetic: str
    palette: List[str]
    lighting: str
    style_reference: str
    target_runtime_s: int
    clip_duration_s: int