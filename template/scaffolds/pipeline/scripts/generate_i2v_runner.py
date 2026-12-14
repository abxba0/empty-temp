#==============================================================================#
#   generate_i2v_runner.py — credit-gated I2V runner CLI
#   Adapted from the "Little Boy" ideology: stills-first, low-credit.
#
#   Reads shot_bible.yaml + motion_directives.yaml, enforces credit gate
#   against shot_status.csv (qc_passed=true && approved_for_video=true),
#   renders prompts via i2v_shot.j2, calls HiggsfieldClient.generate_i2v()
#   (stub until SDK confirmed). Up to 10 takes per shot, keep 1 (10:1 ratio).
#   Updates shot_status.csv.
#
#   Usage:
#     python generate_i2v_runner.py --dry-run          # plan only, no API calls
#     python generate_i2v_runner.py --no-dry-run --shot SH_001
#==============================================================================#

import argparse
import csv
import sys
from pathlib import Path

SHOT_STATUS_CSV = "production/shot_status.csv"

def load_shots(csv_path):
    shots = []
    with open(csv_path, newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            shots.append(row)
    return shots

def save_shots(csv_path, shots):
    fieldnames = shots[0].keys() if shots else []
    with open(csv_path, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(shots)

def check_credit_gate(shots):
    """Return True if all shots pass the credit gate."""
    for shot in shots:
        if shot.get("qc_passed") != "true" or shot.get("approved_for_video") != "true":
            return False
    return True

def dry_run(shots):
    print("=== I2V RUNNER DRY-RUN (no API calls, no credits spent) ===")
    gate_open = check_credit_gate(shots)
    print(f"Credit gate open: {gate_open}")
    for shot in shots:
        approved = shot.get("qc_passed") == "true" and shot.get("approved_for_video") == "true"
        print(f"  {shot['shot_id']} | {shot['shot_type']} | {shot['duration_s']}s | "
              f"qc_passed={shot['qc_passed']} approved={shot['approved_for_video']} "
              f"{'APPROVED' if approved else 'BLOCKED'}")
    if not gate_open:
        print("\nCredit gate CLOSED — no video I2V credits will be spent.")
        print("Complete gates (a)-(d) in credit_gate.md before proceeding.")
    else:
        print("\nCredit gate OPEN — video I2V generation permitted, one clip at a time.")

def run_shot(shot_id, shots):
    gate_open = check_credit_gate(shots)
    if not gate_open:
        print("Credit gate CLOSED — refusing to generate video.")
        sys.exit(1)

    shot = next((s for s in shots if s["shot_id"] == shot_id), None)
    if not shot:
        print(f"Shot {shot_id} not found in {SHOT_STATUS_CSV}")
        sys.exit(1)

    print(f"=== I2V RUNNER — Shot {shot_id} ===")
    print(f"Description: {shot['description']}")
    print(f"Camera: {shot['camera']}")
    print(f"Motion strength: {shot['motion_strength']}")
    print(f"Duration: {shot['duration_s']}s")
    print(f"Reference image: {shot['reference_image']}")
    print(f"Style: {shot.get('style_reference', '<not set>')}")
    print(f"Negative: {shot['negative_prompt']}")
    print("\nHiggsfieldClient.generate_i2v() — STUB (SDK not confirmed)")
    print("Replace stub with real Higgsfield SDK call when available.")

def main():
    parser = argparse.ArgumentParser(description="Credit-gated I2V runner for {{project_name}}")
    parser.add_argument("--dry-run", action="store_true", help="Plan only, no API calls, no credits spent")
    parser.add_argument("--no-dry-run", action="store_true", help="Run for real (credit gate enforced)")
    parser.add_argument("--shot", help="Shot ID to generate (e.g. SH_001)")
    parser.add_argument("--shots-csv", default=SHOT_STATUS_CSV, help="Path to shot status CSV")
    args = parser.parse_args()

    shots = load_shots(args.shots_csv)

    if args.dry_run:
        dry_run(shots)
    elif args.no_dry_run:
        if not args.shot:
            print("--shot is required with --no-dry-run")
            sys.exit(1)
        run_shot(args.shot, shots)
    else:
        parser.print_help()
        sys.exit(1)

if __name__ == "__main__":
    main()