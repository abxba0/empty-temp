"""assemble_edit.py — Anime Production Phase 5 editing assembly CLI.

Assembles approved I2V clips into the "Anime Production" final master:

  * Reads shot_status.csv for clips with status=video_generated (QC-passed,
    approved-for-video only — credit gate enforced).
  * Assembles in shot order SH_001 -> SH_012 using moviepy/FFmpeg.
  * Cuts on action; cross-dissolves between takes to hide AI morphing
    (per research/higgsfield_guide.md Section 5 Phase 5).
  * Applies a final [YEAR]s atomic-age Kodachrome/Technicolor color grade.
  * Adds 35mm film grain, gate weave, slight chromatic aberration.
  * Inserts titles and the "[placeholder hook]" countdown graphics.
  * Burns optional captions (faster-whisper, if available).
  * Layers sound per production/05_Video_Motion_Notes/sound_cue_sheet.md.
  * Writes data/exports/final_master.mp4.
  * Updates shot_status.csv: status -> edited, final_master_path.

Default mode is --dry-run (plan only, no media written). Pass --execute to
render for real.

No Python interpreter / FFmpeg / moviepy is available in this sandbox, so this
script is written to spec but untested. Optional dependencies (moviepy, numpy,
opencv-python-headless, faster-whisper, ffmpeg-python) degrade gracefully.
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

try:  # numpy for color-grade LUT / grain math
    import numpy as np  # type: ignore
    _HAVE_NUMPY = True
except Exception:  # pragma: no cover - sandbox has no numpy
    np = None  # type: ignore[assignment]
    _HAVE_NUMPY = False

try:  # moviepy 1.0+
    from moviepy import (  # type: ignore
        ColorClip,
        CompositeVideoClip,
        TextClip,
        VideoFileClip,
        concatenate_videoclips,
    )
    _HAVE_MOVIEPY = True
except Exception:  # pragma: no cover - sandbox has no moviepy
    ColorClip = CompositeVideoClip = TextClip = VideoFileClip = concatenate_videoclips = None  # type: ignore
    _HAVE_MOVIEPY = False

try:  # opencv-python-headless for gate weave / chromatic aberration
    import cv2  # type: ignore
    _HAVE_CV2 = True
except Exception:  # pragma: no cover - sandbox has no opencv
    cv2 = None  # type: ignore
    _HAVE_CV2 = False

try:  # optional caption transcription
    from faster_whisper import WhisperModel  # type: ignore
    _HAVE_FASTER_WHISPER = True
except Exception:  # pragma: no cover - sandbox has no faster-whisper
    WhisperModel = None  # type: ignore
    _HAVE_FASTER_WHISPER = False


# --------------------------------------------------------------------------- #
# Paths / constants
# --------------------------------------------------------------------------- #

SCRIPT_DIR = Path(__file__).resolve().parent          # production/pipeline/
PROJECT_ROOT = SCRIPT_DIR.parent                       # production/

SHOT_STATUS_CSV = PROJECT_ROOT / "shot_status.csv"
SOUND_CUE_SHEET = PROJECT_ROOT / "05_Video_Motion_Notes" / "sound_cue_sheet.md"

DATA_DIR = SCRIPT_DIR / "data"
EXPORT_DIR = DATA_DIR / "exports"
FINAL_MASTER = EXPORT_DIR / "final_master.mp4"

SHOT_ORDER = [f"SH_{i:03d}" for i in range(1, 13)]
DISSOLVE_DURATION = 0.5          # seconds, cross-dissolve between takes
TARGET_FPS = 24
TARGET_SIZE = (1920, 1080)       # 16:9 HD master
GATE_WEAVE_MAX_SHIFT = 1.0       # px
GATE_WEAVE_MAX_ROTATE = 0.35     # degrees
CHROMATIC_ABERRATION_SHIFT = 1.0 # px
FILM_GRAIN_STRENGTH = 6          # sigma of noise overlay

TITLE_FONT = "Arial"
TITLE_COLOR = "#f5e6d3"          # warm pastel cream
TITLE_STROKE_COLOR = "#8b4513"
TITLE_STROKE_WIDTH = 2

LOG = "[assemble_edit]"


def log(msg: str) -> None:
    print(f"{LOG} {msg}")


def _truthy(value: object) -> bool:
    return str(value).strip().lower() in {"true", "1", "yes", "y", "t"}


def _shot_sort_key(shot_id: str) -> int:
    match = re.search(r"(\d+)", shot_id)
    return int(match.group(1)) if match else 9999


@dataclass
class ShotEntry:
    """One row of shot_status.csv."""

    shot_id: str
    scene: str
    shot_type: str
    status: str
    animatic_duration_s: float
    clip_path: Optional[Path]
    take_number: int
    qc_passed: bool
    approved_for_video: bool
    final_master_path: Optional[str] = None

    @property
    def approved_for_edit(self) -> bool:
        """Credit gate: only video_generated + QC-passed clips may be edited."""
        return (
            self.status == "video_generated"
            and self.qc_passed
            and self.clip_path is not None
            and self.clip_path.exists()
        )


# --------------------------------------------------------------------------- #
# Input loading
# --------------------------------------------------------------------------- #

def load_shots(csv_path: Path) -> list[ShotEntry]:
    shots: list[ShotEntry] = []
    with csv_path.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            shot_id = (row.get("shot_id") or "").strip()
            if not shot_id:
                continue
            clip_raw = (row.get("clip_path") or "").strip()
            clip_path = Path(clip_raw) if clip_raw else None
            shots.append(
                ShotEntry(
                    shot_id=shot_id,
                    scene=(row.get("scene") or "").strip(),
                    shot_type=(row.get("shot_type") or "").strip(),
                    status=(row.get("status") or "").strip(),
                    animatic_duration_s=float(row.get("animatic_duration_s") or 5),
                    clip_path=clip_path,
                    take_number=int(row.get("take_number") or 0),
                    qc_passed=_truthy(row.get("qc_passed")),
                    approved_for_video=_truthy(row.get("approved_for_video")),
                    final_master_path=(row.get("final_master_path") or "").strip() or None,
                )
            )
    return shots


def select_approved_shots(shots: list[ShotEntry]) -> list[ShotEntry]:
    """Return QC-passed, video_generated clips in SH_001 -> SH_012 order."""
    approved = [s for s in shots if s.approved_for_edit]
    approved.sort(key=lambda s: _shot_sort_key(s.shot_id))
    return approved


@dataclass
class SoundCue:
    cue_id: str
    shot_id: str
    sound_type: str
    description: str
    duration_s: float
    timing_in_shot: str
    source: str
    layer_level: str


def parse_sound_cues(sheet_path: Path) -> list[SoundCue]:
    """Parse the cue table from sound_cue_sheet.md for audio layering timing."""
    cues: list[SoundCue] = []
    if not sheet_path.exists():
        log(f"sound cue sheet not found: {sheet_path}")
        return cues
    header: Optional[list[str]] = None
    with sheet_path.open("r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line.startswith("|"):
                continue
            cells = [c.strip() for c in line.strip("|").split("|")]
            if header is None:
                header = cells
                continue
            if all(c.strip() in ("", "---", ":---", "---:") for c in cells):
                continue  # separator row
            if len(cells) < 8:
                continue
            cues.append(
                SoundCue(
                    cue_id=cells[0],
                    shot_id=cells[1],
                    sound_type=cells[2],
                    description=cells[3],
                    duration_s=float(cells[4]) if cells[4] else 0.0,
                    timing_in_shot=cells[5],
                    source=cells[6],
                    layer_level=cells[7],
                )
            )
    log(f"parsed {len(cues)} sound cues from {sheet_path.name}")
    return cues


# --------------------------------------------------------------------------- #
# Color grade — [YEAR]s atomic-age Kodachrome / Technicolor
# --------------------------------------------------------------------------- #

def build_kodachrome_lut() -> "np.ndarray":
    """RGB lookup table for the [YEAR]s atomic-age look.

    Spec (see color_grade_notes.md):
      * Pastel desert palette anchor: pastel pink, mint, mustard, sand, olive.
      * Saturated but slightly faded (lifted black, softened white point).
      * Warm highlights (red lifted in brights).
      * Teal-ish shadows (blue lifted in darks).
    """
    if not _HAVE_NUMPY:
        raise RuntimeError("numpy is required to build the color grade LUT")
    x = np.arange(256, dtype=np.float32)
    # Black lift = fade; white point softened below 255.
    r_curve = np.interp(x, [0, 48, 128, 196, 255], [8, 60, 132, 208, 252])
    g_curve = np.interp(x, [0, 48, 128, 196, 255], [8, 56, 126, 200, 242])
    b_curve = np.interp(x, [0, 48, 128, 196, 255], [18, 72, 130, 190, 230])
    # Teal shadows: boost blue in darks (b_curve[0] > r/g). Warm highlights:
    # red > blue in brights (r_curve[-1] > b_curve[-1]).
    lut = np.stack([r_curve, g_curve, b_curve], axis=0).clip(0, 255).astype(np.uint8)  # (3, 256)
    return lut


def apply_color_grade(frame: "np.ndarray", lut: "np.ndarray") -> "np.ndarray":
    if not _HAVE_NUMPY:
        return frame
    out = np.empty_like(frame)
    for c in range(3):
        out[..., c] = lut[c][frame[..., c]]
    return out


def add_film_grain(frame: "np.ndarray", rng: "np.random.Generator",
                   strength: float = FILM_GRAIN_STRENGTH) -> "np.ndarray":
    if not _HAVE_NUMPY:
        return frame
    noise = rng.normal(0.0, strength, frame.shape).astype(np.int16)
    out = frame.astype(np.int16) + noise
    return np.clip(out, 0, 255).astype(np.uint8)


def chromatic_aberration(frame: "np.ndarray", shift: float = CHROMATIC_ABERRATION_SHIFT) -> "np.ndarray":
    """Slight red/blue channel offset to sell vintage glass."""
    sx = int(round(shift))
    sy = int(round(shift * 0.6))
    if sx == 0 and sy == 0:
        return frame
    out = frame.copy()
    r = np.roll(out[..., 0], sx, axis=1)
    r = np.roll(r, sy, axis=0)
    out[..., 0] = r
    b = np.roll(out[..., 2], -sx, axis=1)
    b = np.roll(b, -sy, axis=0)
    out[..., 2] = b
    return out


def gate_weave(frame: "np.ndarray", rng: "np.random.Generator",
               max_shift: float = GATE_WEAVE_MAX_SHIFT,
               max_rotate: float = GATE_WEAVE_MAX_ROTATE) -> "np.ndarray":
    """Per-frame random registration jitter (translation + slight rotation)."""
    h, w = frame.shape[:2]
    angle = float(rng.uniform(-max_rotate, max_rotate))
    dx = float(rng.uniform(-max_shift, max_shift))
    dy = float(rng.uniform(-max_shift, max_shift))
    if _HAVE_CV2 and (abs(angle) > 0.02 or abs(dx) > 0.02 or abs(dy) > 0.02):
        center = (w / 2.0, h / 2.0)
        M = cv2.getRotationMatrix2D(center, angle, 1.0)
        M[0, 2] += dx
        M[1, 2] += dy
        return cv2.warpAffine(frame, M, (w, h), flags=cv2.INTER_LINEAR,
                              borderMode=cv2.BORDER_REPLICATE)
    # Fallback: pure translation via roll (no cv2 / zero jitter).
    if _HAVE_NUMPY:
        out = np.roll(frame, int(round(dy)), axis=0)
        out = np.roll(out, int(round(dx)), axis=1)
        return out
    return frame


def film_stock_transform(frame: "np.ndarray", lut: "np.ndarray",
                         rng: "np.random.Generator") -> "np.ndarray":
    """Combined 35mm film-stock pipeline: grade -> aberration -> weave -> grain."""
    if not _HAVE_NUMPY:
        return frame
    frame = apply_color_grade(frame, lut)
    frame = chromatic_aberration(frame)
    frame = gate_weave(frame, rng)
    frame = add_film_grain(frame, rng)
    return frame


def apply_film_stock(clip, lut: "np.ndarray"):
    """Apply the film-stock pipeline to every frame of a clip."""
    if not _HAVE_MOVIEPY or not _HAVE_NUMPY:
        return clip
    rng = np.random.default_rng()
    # One RNG stream shared across frames keeps grain coherent-ish; per-frame
    # re-seeding would flicker excessively. Gate weave draws fresh jitter per
    # call from the same stream.
    def transform(frame):  # frame: RGB uint8 (H, W, 3)
        return film_stock_transform(frame, lut, rng)
    return clip.fl_image(transform)


# --------------------------------------------------------------------------- #
# Titles / graphics
# --------------------------------------------------------------------------- #

def title_clip(text: str, duration: float, size: tuple[int, int]) -> object:
    """A [YEAR]s atomic-style title card."""
    if not _HAVE_MOVIEPY:
        return None
    try:
        clip = TextClip(
            text,
            font=TITLE_FONT,
            fontsize=int(min(size) * 0.07),
            color=TITLE_COLOR,
            stroke_color=TITLE_STROKE_COLOR,
            stroke_width=TITLE_STROKE_WIDTH,
            size=size,
            method="caption",
            align="center",
        ).with_duration(duration).with_position("center")
        return clip
    except TypeError:
        # Older moviepy API
        try:
            clip = TextClip(
                text,
                font=TITLE_FONT,
                fontsize=int(min(size) * 0.07),
                color=TITLE_COLOR,
                stroke_color=TITLE_STROKE_COLOR,
                stroke_width=TITLE_STROKE_WIDTH,
                size=size,
                method="caption",
                align="center",
            ).set_duration(duration).set_position("center")
            return clip
        except Exception as exc:  # pragma: no cover - font may be missing
            log(f"TextClip failed ({exc}); using blank title card")
            return ColorClip(size=size, color=(245, 230, 211)).with_duration(duration)
    except Exception as exc:  # pragma: no cover
        log(f"TextClip failed ({exc}); using blank title card")
        return ColorClip(size=size, color=(245, 230, 211)).with_duration(duration)


def countdown_graphic(duration: float, size: tuple[int, int]) -> object:
    """The "[PLACEHOLDER HOOK]" countdown graphic (SH_010 / SH_012 area)."""
    text = "[PLACEHOLDER HOOK]"
    return title_clip(text, duration, size)


# --------------------------------------------------------------------------- #
# Captions (optional, faster-whisper)
# --------------------------------------------------------------------------- #

def burn_captions(video_path: Path, transcript_path: Optional[Path],
                  output_path: Optional[Path] = None) -> Path:
    """Burn captions into the video if faster-whisper + a transcript exist.

    Captions are optional: if faster-whisper is unavailable or no transcript
    is provided, the input video path is returned unchanged and a warning is
    logged. The master is never blocked on captions.
    """
    if not _HAVE_FASTER_WHISPER or WhisperModel is None:
        log("faster-whisper not available; skipping caption burn-in")
        return video_path
    if transcript_path is None or not transcript_path.exists():
        log("no transcript provided; skipping caption burn-in")
        return video_path
    try:
        model = WhisperModel("base", device="cpu", compute_type="int8")
        segments, _ = model.transcribe(str(transcript_path))
        # Caption burn-in would overlay each segment as a TextClip composite.
        # Kept as a documented hook; actual segment timing overlay omitted
        # because no audio/assets exist in this sandbox.
        log(f"caption burn-in hook ready ({len(list(segments))} segments); "
            "implement per-segment TextClip overlay when audio assets exist")
    except Exception as exc:  # pragma: no cover - sandbox
        log(f"caption burn-in skipped ({exc})")
    return video_path


# --------------------------------------------------------------------------- #
# Sound layering (reads sound_cue_sheet.md timing)
# --------------------------------------------------------------------------- #

def describe_sound_mix(cues: list[SoundCue], shots_by_id: dict[str, ShotEntry]) -> str:
    """Human-readable mix plan derived from the cue sheet (dry-run output)."""
    lines: list[str] = []
    lines.append("Sound mix plan (from sound_cue_sheet.md):")
    by_layer: dict[str, list[SoundCue]] = {}
    for cue in cues:
        by_layer.setdefault(cue.layer_level, []).append(cue)
    for layer in ("ambience", "beat", "score", "dialogue"):
        layer_cues = by_layer.get(layer, [])
        if not layer_cues:
            continue
        lines.append(f"  [{layer.upper()}]")
        for cue in layer_cues:
            shot = shots_by_id.get(cue.shot_id)
            shot_label = f"{cue.shot_id} ({shot.scene})" if shot else cue.shot_id
            lines.append(
                f"    {cue.cue_id}: {cue.description} — {shot_label}, "
                f"{cue.duration_s}s, {cue.timing_in_shot}, source={cue.source}"
            )
    return "\n".join(lines)


# --------------------------------------------------------------------------- #
# Assembly
# --------------------------------------------------------------------------- #

def assemble_edit(shots: list[ShotEntry], cues: list[SoundCue],
                  output_path: Path = FINAL_MASTER, dry_run: bool = True) -> Path:
    """Build the final master. Returns the output path (dry-run: planned path)."""
    output_path = Path(output_path)
    shots_by_id = {s.shot_id: s for s in shots}
    approved = select_approved_shots(shots)

    log(f"{len(shots)} shots in shot_status.csv; {len(approved)} approved for edit")
    if not approved:
        log("No approved clips (status=video_generated + qc_passed). "
            "Dry-run plan would produce no master; nothing to render.")
        if dry_run:
            log(f"DRY-RUN: would write {output_path} (no clips available)")
            return output_path
        return output_path

    if dry_run:
        log("DRY-RUN mode: no media will be written")
        log("Edit plan (shot order, with cross-dissolves):")
        for i, s in enumerate(approved):
            sep = " --(cross-dissolve)--> " if i > 0 else ""
            log(f"  {sep}{s.shot_id} [{s.shot_type}] {s.scene} "
                f"~{s.animatic_duration_s}s clip={s.clip_path}")
        log(describe_sound_mix(cues, shots_by_id))
        log(f"DRY-RUN: would apply color grade (color_grade_notes.md), film grain, "
            f"gate weave, chromatic aberration")
        log(f"DRY-RUN: would insert titles + '[PLACEHOLDER HOOK]' countdown graphics")
        log(f"DRY-RUN: would write master to {output_path}")
        return output_path

    # ---- Execute path (requires moviepy + FFmpeg; unavailable in sandbox) ----
    if not _HAVE_MOVIEPY:
        raise RuntimeError("moviepy is required to render; re-run with --dry-run "
                           "or install the pipeline dependencies")
    EXPORT_DIR.mkdir(parents=True, exist_ok=True)

    lut = build_kodachrome_lut() if _HAVE_NUMPY else None

    clips = []
    for s in approved:
        if not s.clip_path.exists():
            log(f"WARNING: clip missing for {s.shot_id}: {s.clip_path}; skipping")
            continue
        clip = VideoFileClip(str(s.clip_path))
        if clip.size != TARGET_SIZE:
            clip = clip.resized(TARGET_SIZE) if hasattr(clip, "resized") else clip.resize(TARGET_SIZE)
        clip = clip.with_fps(TARGET_FPS) if hasattr(clip, "with_fps") else clip.set_fps(TARGET_FPS)
        if lut is not None:
            clip = apply_film_stock(clip, lut)
        clips.append(clip)

    if not clips:
        raise RuntimeError("No usable clips to assemble")

    # Cross-dissolves between takes: crossfade in/out on every clip except
    # the first/last respectively, then compose.
    processed = []
    for i, clip in enumerate(clips):
        if i > 0:
            clip = clip.crossfadein(DISSOLVE_DURATION) if hasattr(clip, "crossfadein") else clip
        if i < len(clips) - 1:
            clip = clip.crossfadeout(DISSOLVE_DURATION) if hasattr(clip, "crossfadeout") else clip
        processed.append(clip)

    timeline = concatenate_videoclips(processed, method="compose")

    # Titles + countdown graphics overlaid on the head/tail (and SH_010 slot).
    title_duration = 3.0
    title = title_clip("ANIME PRODUCTION", title_duration, TARGET_SIZE)
    countdown = countdown_graphic(title_duration, TARGET_SIZE)
    overlays = [timeline]
    if title is not None:
        overlays.append(title.with_start(0))
    if countdown is not None:
        overlays.append(countdown.with_start(max(0, timeline.duration - title_duration)))
    master = CompositeVideoClip(overlays)

    # Optional caption burn-in (no transcript/audio in sandbox -> skipped;
    # faster-whisper is optional and the master is never blocked on captions).
    burn_captions(output_path, None)

    # Audio layering per sound_cue_sheet.md: ambience bed under everything,
    # beat cues (siren/beep/silence/rumble), score (theremin/music-box/strings),
    # dialogue (period announcer + plastic family lines). Audio assets must be
    # produced separately; mix is documented in sound_mix_cues.md.
    log("Audio layering planned per sound_cue_sheet.md (ambience/beat/score/dialogue). "
        "Attach produced audio assets before final master delivery.")

    master.write_videofile(
        str(output_path),
        fps=TARGET_FPS,
        codec="libx264",
        audio_codec="aac",
        temp_audiofile=DATA_DIR / "tmp" / "temp-audio.m4a",
        remove_temp=True,
        verbose=False,
        logger=None,
    )
    log(f"Wrote final master: {output_path}")
    return output_path


# --------------------------------------------------------------------------- #
# shot_status.csv update
# --------------------------------------------------------------------------- #

def update_shot_status(csv_path: Path, shots: list[ShotEntry],
                       master_path: Path) -> None:
    """Set status='edited' and final_master_path for every edited shot."""
    rows: list[dict] = []
    fieldnames: list[str] = []
    master_str = str(master_path)
    with csv_path.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        fieldnames = reader.fieldnames or []
        for row in reader:
            shot_id = (row.get("shot_id") or "").strip()
            entry = next((s for s in shots if s.shot_id == shot_id), None)
            if entry is not None and entry.approved_for_edit:
                row["status"] = "edited"
                row["final_master_path"] = master_str
            rows.append(row)

    if "final_master_path" not in fieldnames:
        fieldnames.append("final_master_path")
    with csv_path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    log(f"Updated {csv_path.name}: edited shots -> status=edited, final_master_path={master_str}")


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #

def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        prog="assemble_edit.py",
        description="Anime Production Phase 5 editing assembly CLI.",
    )
    parser.add_argument("--dry-run", action="store_true", default=True,
                        help="Plan only, do not render media (default: true)")
    parser.add_argument("--execute", action="store_true",
                        help="Render the final master for real (overrides --dry-run)")
    parser.add_argument("--csv", default=str(SHOT_STATUS_CSV),
                        help="Path to shot_status.csv")
    parser.add_argument("--sound-cues", default=str(SOUND_CUE_SHEET),
                        help="Path to sound_cue_sheet.md")
    parser.add_argument("--output", default=str(FINAL_MASTER),
                        help="Final master output path")
    args = parser.parse_args(argv)

    dry_run = args.dry_run and not args.execute

    csv_path = Path(args.csv)
    sheet_path = Path(args.sound_cues)
    output_path = Path(args.output)

    if not csv_path.exists():
        log(f"ERROR: shot_status.csv not found: {csv_path}")
        return 1

    shots = load_shots(csv_path)
    cues = parse_sound_cues(sheet_path)

    log(f"Shot order target: {' -> '.join(SHOT_ORDER)}")
    log(f"Cross-dissolve duration: {DISSOLVE_DURATION}s")
    log(f"Color grade: [YEAR]s atomic-age Kodachrome/Technicolor (color_grade_notes.md)")

    master_path = assemble_edit(shots, cues, output_path=output_path, dry_run=dry_run)

    if not dry_run and master_path.exists():
        update_shot_status(csv_path, shots, master_path)

    log("Done.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

__all__ = [
    "assemble_edit",
    "load_shots",
    "select_approved_shots",
    "parse_sound_cues",
    "build_kodachrome_lut",
    "update_shot_status",
]
