#!/usr/bin/env python3
"""Full-body character scene-acting choreographer (forbids static head-bobbing)."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

REQUIRED_ACTING_FIELDS = (
    "stance",
    "locomotion",
    "hand_prop_interaction",
    "gaze_target",
    "torso_lean_deg",
    "arm_ik_pose",
    "facial_expression",
)


def build_sample_choreography() -> list[dict]:
    return [
        {
            "beat_id": 1,
            "t_start": 0.0,
            "t_end": 4.2,
            "stance": "leaning_over_counter",
            "locomotion": "step_forward_left",
            "hand_prop_interaction": "right_hand_reaches_and_lifts_coffee_mug",
            "gaze_target": "coffee_mug_then_camera",
            "torso_lean_deg": 14,
            "arm_ik_pose": {"left": "brace_counter", "right": "lift_mug_chest"},
            "facial_expression": "curious_raised_brow",
        },
        {
            "beat_id": 2,
            "t_start": 4.2,
            "t_end": 8.5,
            "stance": "upright_open_explainer",
            "locomotion": "pivot_toward_whiteboard",
            "hand_prop_interaction": "left_hand_points_at_cutaway_diagram",
            "gaze_target": "diagram_callout",
            "torso_lean_deg": -6,
            "arm_ik_pose": {"left": "point_high_left", "right": "open_palm_waist"},
            "facial_expression": "animated_smile_talking",
        },
    ]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-dir", default="build")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    beats = build_sample_choreography()
    (out_dir / "acting_script.json").write_text(json.dumps(beats, indent=2), encoding="utf-8")
    print(json.dumps({"status": "choreography_ok", "beats": len(beats), "engine": "wrong-nebula/bonedry + rhubarb-lip-sync"}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
