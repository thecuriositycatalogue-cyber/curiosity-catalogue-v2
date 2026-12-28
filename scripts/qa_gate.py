#!/usr/bin/env python3
"""Automated QC gate including Anti-Head-Bob full-body pose-variance validation."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def check_full_body_acting(beats: list[dict]) -> tuple[bool, str]:
    if len(beats) < 2:
        return False, "Need at least 2 beats to verify full-body pose transitions."
    for prev, curr in zip(beats, beats[1:]):
        torso_changed = prev.get("torso_lean_deg") != curr.get("torso_lean_deg")
        arm_changed = prev.get("arm_ik_pose") != curr.get("arm_ik_pose")
        prop_changed = prev.get("hand_prop_interaction") != curr.get("hand_prop_interaction")
        if not (torso_changed or arm_changed or prop_changed):
            return False, f"Static head-bob detected between beats {prev.get('beat_id')} and {curr.get('beat_id')}."
    return True, "Full-body pose variance verified across all consecutive beats."


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--build-dir", default="build")
    args = parser.parse_args()

    build_dir = Path(args.build_dir)
    acting_path = build_dir / "acting_script.json"
    if not acting_path.exists():
        print(json.dumps({"passed": False, "error": "acting_script.json missing"}))
        return 1

    beats = json.loads(acting_path.read_text(encoding="utf-8"))
    acting_ok, acting_msg = check_full_body_acting(beats)
    result = {
        "passed": acting_ok and (build_dir / "tts_plan.json").exists() and (build_dir / "packaging_plan.json").exists(),
        "anti_head_bob_check": {"passed": acting_ok, "detail": acting_msg},
    }
    print(json.dumps(result, indent=2))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
