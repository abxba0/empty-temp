#==============================================================================#
#   assemble_edit.py — editing assembly CLI
#   Adapted from the "Little Boy" ideology: stills-first, low-credit.
#
#   Assembles SH_001→SH_NN with 0.5s cross-dissolves, applies Kodachrome/
#   Technicolor color grade, film grain, gate weave, chromatic aberration.
#   Inserts title card and countdown graphics. Layers sound per sound cue
#   sheet. Outputs final_master.mp4.
#
#   Usage:
#     python assemble_edit.py --dry-run    # plan only, no FFmpeg calls
#     python assemble_edit.py --execute    # real assembly
#==============================================================================#

import argparse
import csv
import sys
from pathlib import Path

def load_shots(csv_path):
    shots = []
    with open(csv_path, newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            shots.append(row)
    return shots

def dry_run(shots):
    print("=== ASSEMBLY DRY-RUN (no FFmpeg calls) ===")
    for shot in shots:
        print(f"  {shot['shot_id']} | {shot['shot_type']} | {shot['duration_s']}s | status={shot['status']} | clip_path={shot['clip_path'] or '<none>'}")
    print(f"\nTotal shots: {len(shots)}")
    print("Cross-dissolves: 0.5s between takes")
    print("Color grade: Kodachrome/Technicolor LUT + film grain + gate weave + chromatic aberration")
    print("Output: data/exports/final_master.mp4")

def execute(shots):
    print("=== ASSEMBLY EXECUTE ===")
    # TODO: implement FFmpeg assembly
    # - assemble SH_001→SH_NN with 0.5s cross-dissolves
    # - apply Kodachrome/Technicolor color grade (RGB curve LUT)
    # - apply film grain (sigma≈6), gate weave (±1.0px, ±0.35°), chromatic aberration (±1px x, ±0.6px y red/blue)
    # - insert title card + countdown graphics
    # - layer sound per sound cue sheet
    # - output data/exports/final_master.mp4
    print("FFmpeg assembly not yet implemented (stub).")
    print("Edit edit_workflow.md for the manual assembly steps.")

def main():
    parser = argparse.ArgumentParser(description="Editing assembly CLI for {{project_name}}")
    parser.add_argument("--dry-run", action="store_true", help="Plan only, no FFmpeg calls")
    parser.add_argument("--execute", action="store_true", help="Run assembly for real")
    parser.add_argument("--shots-csv", default="production/shot_status.csv", help="Path to shot status CSV")
    args = parser.parse_args()

    shots = load_shots(args.shots_csv)

    if args.dry_run:
        dry_run(shots)
    elif args.execute:
        execute(shots)
    else:
        parser.print_help()
        sys.exit(1)

if __name__ == "__main__":
    main()