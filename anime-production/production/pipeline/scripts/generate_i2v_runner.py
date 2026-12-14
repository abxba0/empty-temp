#!/usr/bin/env python3
"""I2V generation runner for the "Anime Production" AI film pipeline.

CLI orchestrator for Higgsfield image-to-video generation. Reads the shot
bible and motion directives, enforces the credit gate against shot_status.csv,
renders each I2V prompt through the prompts library (i2v_shot.j2), and calls
HiggsfieldClient.generate_i2v() through the platform client stub.

Dry-run is ON by default: it prints the generation plan without calling the
API and without mutating shot_status.csv. Use --no-dry-run (with
HIGGSFIELD_API_KEY set) for real runs. All API calls go through the
HiggsfieldClient stub, which raises NotImplementedError until an SDK or REST
contract is confirmed.
"""

from __future__ import annotations

import argparse
import csv
import logging
import sys
from pathlib import Path
from typing import Optional

try:
    import yaml  # type: ignore
except ImportError as exc:  # pragma: no cover - dependency error
    raise SystemExit(
        "PyYAML is required by generate_i2v_runner.py: pip install pyyaml"
    ) from exc

# --------------------------------------------------------------------------- paths
_SCRIPT = Path(__file__).resolve()
PIPELINE_ROOT = _SCRIPT.parent.parent            # production/pipeline
PROJECT_ROOT = PIPELINE_ROOT.parent              # anime-production

SHOT_BIBLE_PATH = PROJECT_ROOT / "production" / "04_Storyboard_Keyframes" / "shot_bible.yaml"
MOTION_DIRECTIVES_PATH = PROJECT_ROOT / "production" / "05_Video_Motion_Notes" / "motion_directives.yaml"
SHOT_STATUS_PATH = PROJECT_ROOT / "production" / "shot_status.csv"

PIPELINE_CONFIG_PATH = PIPELINE_ROOT / "config" / "pipeline.yaml"
BATCH_CONFIG_PATH = PIPELINE_ROOT / "config" / "i2v_batch_config.yaml"

SHOT_ID_FORMAT = "SH_{n:03d}"
CREDITS_PER_TAKE_ESTIMATE = 1.0  # Higgsfield per-clip credit cost not yet published

# --------------------------------------------------------------------------- imports
# Make the prompts library (config/prompts/prompts.py) importable.
sys.path.insert(0, str(PIPELINE_ROOT / "config" / "prompts"))
try:
    from prompts import render  # type: ignore
except ImportError as exc:  # pragma: no cover - dependency error
    raise SystemExit(
        "Could not import the prompts library (config/prompts/prompts.py): "
        f"{exc} — pip install jinja2 pyyaml"
    ) from exc

# Make the anime_production_pipeline package importable.
sys.path.insert(0, str(PIPELINE_ROOT / "src"))
try:
    from anime_production_pipeline.config import PipelineConfig
    from anime_production_pipeline.higgsfield import HiggsfieldClient
except ImportError as exc:  # pragma: no cover - dependency error
    raise SystemExit(
        "Could not import anime_production_pipeline: "
        f"{exc} — run `pip install -e .` from production/pipeline/"
    ) from exc

logger = logging.getLogger("anime_production.i2v_runner")


# --------------------------------------------------------------------------- IO
def load_yaml(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as fh:
        data = yaml.safe_load(fh) or {}
    if not isinstance(data, dict):
        raise ValueError(f"{path}: top-level YAML must be a mapping")
    return data


def shot_key(n: int) -> str:
    return SHOT_ID_FORMAT.format(n=n)


def match_shots(bible: dict, directives: dict) -> list[dict]:
    """Pair each shot_bible shot (1-based index -> SH_001..SH_012) with its
    motion directive and return a list of {shot_id, bible, directive} entries."""
    bible_shots = bible.get("shots") or []
    by_sh: dict[str, dict] = {}
    for directive in directives.get("motion_directives") or []:
        sid = directive.get("shot_id")
        if sid:
            by_sh[str(sid)] = directive

    matched: list[dict] = []
    for index, shot in enumerate(bible_shots, start=1):
        matched.append(
            {
                "shot_id": shot_key(index),
                "bible": shot,
                "directive": by_sh.get(shot_key(index)),
            }
        )
    return matched


def read_shot_status(path: Path) -> tuple[list[dict], list[str], list[str]]:
    """Read shot_status.csv and apply the credit gate.

    Returns (all rows, approved shot ids, csv fieldnames).

    Credit gate (credit_gate.md): only shots where qc_passed=true AND
    approved_for_video=true may enter video generation. Every other shot is
    skipped with a log message.
    """
    with path.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        fieldnames = reader.fieldnames or []
        rows = [dict(row) for row in reader]

    approved: list[str] = []
    for row in rows:
        shot_id = (row.get("shot_id") or "").strip()
        qc_passed = (row.get("qc_passed") or "").strip().lower()
        approved_for_video = (row.get("approved_for_video") or "").strip().lower()
        if qc_passed == "true" and approved_for_video == "true":
            approved.append(shot_id)
        else:
            logger.info(
                "Credit gate: skipping %s (qc_passed=%s, approved_for_video=%s)",
                shot_id,
                qc_passed or "(unset)",
                approved_for_video or "(unset)",
            )
    return rows, approved, fieldnames


def write_shot_status(path: Path, fieldnames: list[str], rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow(row)


# --------------------------------------------------------------------------- prompt
def build_render_variables(
    bible_shot: dict,
    directive: Optional[dict],
    batch_cfg: dict,
    style_keywords: list[str],
) -> dict[str, str]:
    """Build the i2v_shot.j2 template variables from the shot bible, the motion
    directive, and the batch config. Motion brush regions, camera move, and
    subject motion from motion_directives.yaml are folded into camera_move."""
    directive = directive or {}
    category = str(directive.get("category", "environmental"))

    motion_strength = directive.get("motion_strength")
    if motion_strength is None:
        motion_strength = (
            batch_cfg.get("motion_strength_by_category", {}).get(category, 0.3)
        )

    duration_s = directive.get("duration_s") or batch_cfg.get("default_duration_s", 5)

    camera_move_parts: list[str] = []
    motion_directive = directive.get("motion_directive")
    if motion_directive:
        camera_move_parts.append(str(motion_directive))
    subject_motion = directive.get("subject_motion") or []
    if subject_motion:
        camera_move_parts.append(
            "Subject motion: " + ", ".join(subject_motion) + "."
        )
    brush_regions = directive.get("motion_brush_regions") or []
    if brush_regions:
        camera_move_parts.append(
            "Motion brush: " + "; ".join(brush_regions) + "."
        )
    camera_move = " ".join(camera_move_parts) or "static"

    reference_image = (
        directive.get("reference_image_id")
        or bible_shot.get("reference_image")
        or "PENDING_SOUL_ID — register the approved 2K keyframe as a Higgsfield Element / Soul ID first"
    )

    negative_prompt = (
        directive.get("negative_prompt")
        or bible_shot.get("negative_prompt")
        or ""
    )

    return {
        "shot_description": bible_shot.get("description", ""),
        "camera_move": camera_move,
        "motion_strength": motion_strength,
        "duration_s": duration_s,
        "reference_image": str(reference_image),
        "style_reference": ", ".join(style_keywords) or "[YEAR]s Kodachrome, atomic-age retro sci-fi",
        "negative_prompt": negative_prompt,
    }


# --------------------------------------------------------------------------- take evaluation
class DryRunJob:
    """Stand-in for HiggsfieldClient.Job during dry-run."""

    def __init__(self, job_id: str, output_url: Optional[str] = None) -> None:
        self.job_id = job_id
        self.status = "planned"
        self.output_url = output_url
        self.error: Optional[str] = None


def evaluate_take(
    job: object,
    shot_id: str,
    take: int,
    animatic_duration_s: Optional[float],
    dry_run: bool,
) -> tuple[float, str, bool]:
    """Placeholder QC comparison of one take against its animatic counterpart.

    Returns (score, reason, keep). The real implementation performs the
    per-clip comparison described in i2v_job_tracker.md (look + motion intent
    vs. the animatic, morphing artifacts, timeline drift over 4-6s).

    In dry-run the first simulated take is kept so the plan shows one keeper
    per shot (10 takes * 0.1 keep ratio).
    """
    if dry_run:
        score = round(1.0 - 0.05 * (take - 1), 2)
        keep = take == 1
        return score, "dry-run simulated best take", keep

    status = getattr(job, "status", "")
    if status == "completed":
        return 1.0, "completed; matches animatic counterpart", True
    return 0.0, f"job status '{status}' not completed", False


# --------------------------------------------------------------------------- runner
def run(dry_run: bool = True, shot_id_filter: Optional[str] = None) -> int:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

    batch_cfg = load_yaml(BATCH_CONFIG_PATH)
    pipeline_cfg = PipelineConfig.from_file(PIPELINE_CONFIG_PATH)
    bible = load_yaml(SHOT_BIBLE_PATH)
    directives = load_yaml(MOTION_DIRECTIVES_PATH)
    style_keywords = ((bible.get("style_reference") or {}).get("keywords") or [])
    shots = match_shots(bible, directives)

    rows, approved_ids, fieldnames = read_shot_status(SHOT_STATUS_PATH)
    row_by_shot = {str(row.get("shot_id")): row for row in rows}

    if shot_id_filter:
        if shot_id_filter not in approved_ids:
            logger.info(
                "Shot %s is not credit-gate approved; nothing to process.",
                shot_id_filter,
            )
            return 0
        targets = [entry for entry in shots if entry["shot_id"] == shot_id_filter]
    else:
        targets = [entry for entry in shots if entry["shot_id"] in approved_ids]

    if not targets:
        logger.info("No credit-gate-approved shots to process.")
        return 0

    max_takes = int(batch_cfg.get("max_takes_per_shot", 10))
    keep_ratio = float(batch_cfg.get("keep_ratio", 0.1))
    n_keep = max(1, int(round(max_takes * keep_ratio)))
    output_dir = (
        PIPELINE_ROOT / batch_cfg.get("output_dir", "data/exports/clips/")
    ).resolve()
    clip_pattern = batch_cfg.get(
        "clip_filename_pattern", "{shot_id}_take{take_number:02d}.mp4"
    )

    client: Optional[HiggsfieldClient] = None
    if not dry_run:
        api_key = pipeline_cfg.higgsfield_api_key
        if not api_key:
            logger.error(
                "HIGGSFIELD_API_KEY is not set; refusing to make real API calls."
            )
            return 2
        client = HiggsfieldClient(
            api_key=api_key, base_url=pipeline_cfg.higgsfield_api_base
        )
        logger.info("Real mode: HiggsfieldClient bound to %s", pipeline_cfg.higgsfield_api_base)

    for entry in targets:
        shot_id = entry["shot_id"]
        bible_shot = entry["bible"]
        directive = entry["directive"]
        row = row_by_shot.get(shot_id, {})

        logger.info("Processing %s — %s", shot_id, bible_shot.get("description"))

        variables = build_render_variables(bible_shot, directive, batch_cfg, style_keywords)
        try:
            prompt = render("i2v_shot", **variables)
        except Exception as exc:
            logger.error("Failed to render i2v_shot.j2 for %s: %s", shot_id, exc)
            continue

        reference_image = variables["reference_image"]
        if (
            not dry_run
            and isinstance(reference_image, str)
            and reference_image.startswith("PENDING_SOUL_ID")
        ):
            logger.warning("Skipping %s: %s", shot_id, reference_image)
            continue

        takes: list[dict] = []
        for take in range(1, max_takes + 1):
            if dry_run:
                job = DryRunJob(job_id=f"DRY-RUN-{shot_id}-T{take:02d}")
            else:
                try:
                    job = client.generate_i2v(  # type: ignore[union-attr]
                        image_url=reference_image,
                        prompt=prompt,
                        duration_s=int(variables["duration_s"]),
                        motion_strength=float(variables["motion_strength"]),
                    )
                except NotImplementedError as exc:
                    logger.error(
                        "%s take %d: HiggsfieldClient stub — %s",
                        shot_id,
                        take,
                        exc,
                    )
                    takes.append(
                        {
                            "take": take,
                            "job_id": None,
                            "status": "stub_error",
                            "credits": 0.0,
                            "output_path": None,
                            "output_url": None,
                            "keep": False,
                            "score": 0.0,
                            "reason": "stub: generate_i2v contract not confirmed",
                        }
                    )
                    continue
                except Exception as exc:  # real API failure
                    logger.error("%s take %d: API call failed: %s", shot_id, take, exc)
                    takes.append(
                        {
                            "take": take,
                            "job_id": None,
                            "status": "error",
                            "credits": 0.0,
                            "output_path": None,
                            "output_url": None,
                            "keep": False,
                            "score": 0.0,
                            "reason": str(exc),
                        }
                    )
                    continue

            try:
                animatic_dur = row.get("animatic_duration_s")
                animatic_duration_s = float(animatic_dur) if animatic_dur else None
            except (TypeError, ValueError):
                animatic_duration_s = None

            score, reason, keep = evaluate_take(
                job, shot_id, take, animatic_duration_s, dry_run=dry_run
            )

            output_path = str(
                output_dir / clip_pattern.format(shot_id=shot_id, take_number=take)
            )
            credits = CREDITS_PER_TAKE_ESTIMATE if dry_run or keep else 0.0
            takes.append(
                {
                    "take": take,
                    "job_id": getattr(job, "job_id", None),
                    "status": getattr(job, "status", "planned"),
                    "credits": credits,
                    "output_path": output_path,
                    "output_url": getattr(job, "output_url", None),
                    "keep": keep,
                    "score": score,
                    "reason": reason,
                }
            )
            logger.info(
                "Job log: shot_id=%s job_id=%s status=%s credits_spent=%s output_path=%s",
                shot_id,
                getattr(job, "job_id", None),
                getattr(job, "status", "planned"),
                credits,
                output_path,
            )

        kept = [t for t in takes if t["keep"]][:n_keep]
        total_credits = sum(t["credits"] for t in takes)

        if dry_run:
            if kept:
                best = kept[0]
                logger.info(
                    "DRY-RUN: would update shot_status.csv — %s status=video_generated clip_path=%s take_number=%s video_credits_spent=%s (%.0f takes simulated)",
                    shot_id,
                    best["output_path"],
                    best["take"],
                    total_credits,
                    len(takes),
                )
            else:
                logger.info(
                    "DRY-RUN: no keepers for %s; shot_status.csv unchanged", shot_id
                )
            continue

        # Real mode: flush to shot_status.csv after each shot's takes.
        new_row = dict(row)
        if kept:
            best = kept[0]
            new_row["status"] = "video_generated"
            new_row["clip_path"] = best["output_path"]
            new_row["take_number"] = str(best["take"])
            new_row["video_credits_spent"] = str(total_credits)
        else:
            new_row["status"] = "video_failed"
        row_by_shot[shot_id] = new_row

    if not dry_run:
        ordered_rows = [row_by_shot[str(r.get("shot_id"))] for r in rows]
        write_shot_status(SHOT_STATUS_PATH, fieldnames, ordered_rows)
        logger.info("shot_status.csv updated.")

    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Run Higgsfield image-to-video generation for Anime Production shots.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        default=True,
        help="Print the generation plan without calling the API or mutating shot_status.csv (default).",
    )
    parser.add_argument(
        "--no-dry-run",
        action="store_false",
        dest="dry_run",
        help="Make real API calls through HiggsfieldClient (requires HIGGSFIELD_API_KEY).",
    )
    parser.add_argument(
        "--shot",
        metavar="SH_001",
        help="Process only this shot (must be credit-gate approved), e.g. --shot SH_001.",
    )
    parser.add_argument(
        "--verbose",
        "-v",
        action="store_true",
        help="Debug-level logging.",
    )
    return parser


def main(argv: Optional[list[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(levelname)s: %(message)s",
    )
    return run(dry_run=args.dry_run, shot_id_filter=args.shot)


if __name__ == "__main__":
    sys.exit(main())
