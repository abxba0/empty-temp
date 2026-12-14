# Anime Production Pipeline Tooling

Python production tooling layer for the **Anime Production** AI video production pipeline on
[Higgsfield.ai](https://higgsfield.ai) (Soul Cinema / Cinema Studio).

This is a research/documentation-first repository. The pipeline package is pure Python
tooling for shot tracking, asset registration, prompt templating, and Higgsfield
image-to-video generation orchestration. Stills-first, low-credit discipline applies.

## Install

From the `production/pipeline/` directory:

```bash
pip install -e .
```

Requires Python 3.11+. A virtual environment is recommended:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Configure

Copy `config/pipeline.yaml` values as needed and set the Higgsfield API key:

```bash
export HIGGSFIELD_API_KEY="sk-..."
```

The config loader (`anime_production_pipeline.config`) reads `config/pipeline.yaml` and
overrides `higgsfield_api_key` from the `HIGGSFIELD_API_KEY` environment variable.

## How to run

The package is a library; there is no CLI yet. Example usage:

```python
from anime_production_pipeline.config import PipelineConfig
from anime_production_pipeline.models import Shot, ShotStatus
from anime_production_pipeline.registry import Registry

cfg = PipelineConfig.load()
registry = Registry(data_dir="data")

shot = Shot(
    id="shot-001",
    scene="INT. LAB - DAY",
    description="Character steps forward, subtle camera push-in.",
    duration_s=5,
    motion_strength=0.3,
)
registry.record_shot(shot)
```

Higgsfield functions in `anime_production_pipeline.higgsfield` are stubs
(`NotImplementedError`) until an SDK or REST contract is confirmed.

## Directory structure

```
production/pipeline/
├── pyproject.toml
├── .gitignore
├── README.md
├── config/
│   └── pipeline.yaml          # Default pipeline configuration
├── src/anime_production_pipeline/
│   ├── __init__.py            # Package metadata
│   ├── config.py              # PipelineConfig (yaml + env loading)
│   ├── models.py              # Shot, Asset, StyleFrame, Character dataclasses
│   ├── registry.py            # Asset registry + shot status tracker
│   ├── prompts.py             # Jinja2 prompt template library
│   ├── higgsfield.py          # Platform client stub (auth, upload, generate_i2v, get_job, list_jobs)
│   └── editor.py              # FFmpeg/moviepy assembly stub
├── data/                      # Runtime data (gitignored exports)
├── scripts/                   # Auxiliary scripts
└── tests/                     # Tests
```

## Running the I2V generation runner

`scripts/generate_i2v_runner.py` is the CLI for Wave 4 image-to-video
generation. It reads `shot_bible.yaml` and `motion_directives.yaml`,
enforces the credit gate against `shot_status.csv` (only
`qc_passed=true` + `approved_for_video=true` shots are processed), renders
each I2V prompt via `config/prompts/i2v_shot.j2`, and calls
`HiggsfieldClient.generate_i2v()` through the client stub.

**Always dry-run first.** Dry-run is the default: it prints what would be
generated (prompt, takes, job ids, clip paths, credits) without calling the
API and without mutating `shot_status.csv`:

```bash
# From production/pipeline/
python scripts/generate_i2v_runner.py
# Single shot, still dry-run:
python scripts/generate_i2v_runner.py --shot SH_001
```

When the credit gate is open and you are ready to spend video credits, run
for real with the Higgsfield API key set:

```bash
export HIGGSFIELD_API_KEY="sk-..."
python scripts/generate_i2v_runner.py --no-dry-run
```

Real runs go through `anime_production_pipeline.higgsfield.HiggsfieldClient`,
which is a stub (`NotImplementedError`) until an SDK or REST contract is confirmed,
so no real API calls happen until that contract is verified.

Batch behavior is controlled by `config/i2v_batch_config.yaml`
(max 10 takes per shot, keep 1 — the 10:1 reject:keep expectation for hero
shots, output to `data/exports/clips/`). Each kept take updates
`shot_status.csv` (`status → video_generated`, `clip_path`,
`take_number`, `video_credits_spent`). See `i2v_job_tracker.md` for the full
one-clip-at-a-time tracking workflow.

## Higgsfield platform notes

- Platform: Higgsfield.ai (Soul Cinema / Cinema Studio) — image-to-video, character
  persistence (Soul IDs / Elements), style references, motion brush / camera controls,
  lip-sync.
- No official Python SDK confirmed at scaffolding time; `higgsfield.py` is intentionally
  a stub. Wire real REST calls once the contract is known.
- Stills-first, low-credit discipline: generate and lock stills before committing
  credits to video generation; track every job via `Registry` so nothing is duplicated.
