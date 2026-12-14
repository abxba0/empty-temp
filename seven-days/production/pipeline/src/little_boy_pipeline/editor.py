"""Video assembly stub (FFmpeg / moviepy).

Placeholder functions for assembling shots into a sequence. No editing logic is
implemented yet. Wire real FFmpeg/moviepy calls here once the cut list and export
settings are defined.
"""

from __future__ import annotations

from pathlib import Path
from typing import Sequence


def assemble(
    shots: Sequence[str | Path],
    output_path: str | Path,
) -> Path:
    """Concatenate shot videos into one sequence. Stub: always raises."""
    raise NotImplementedError("Stub: FFmpeg/moviepy assembly not implemented")


def add_audio(
    video_path: str | Path,
    audio_path: str | Path,
    output_path: str | Path,
) -> Path:
    """Mix an audio track into a video. Stub: always raises."""
    raise NotImplementedError("Stub: audio mix not implemented")


def burn_caption(
    video_path: str | Path,
    text: str,
    output_path: str | Path,
) -> Path:
    """Burn a caption/title into a video. Stub: always raises."""
    raise NotImplementedError("Stub: caption burn-in not implemented")


__all__ = ["assemble", "add_audio", "burn_caption"]
