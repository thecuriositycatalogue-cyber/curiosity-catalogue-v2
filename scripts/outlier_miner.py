#!/usr/bin/env python3
"""Pre-script outlier topic filter & packaging-first (3 titles + 3 thumbnails) selector."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-dir", default="build")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    packaging = {
        "mode": "packaging_first",
        "candidate_titles": [
            "Why Your Morning Shower Silently Rewires Your Brain",
            "What Actually Happens in the First 90 Seconds After Waking Up",
            "The Hidden Physics Inside Everyday Kitchen Appliances",
        ],
        "selected_title": "What Actually Happens in the First 90 Seconds After Waking Up",
        "thumbnail_concepts": 3,
        "hook_payoff_rule": "First 30s must directly deliver the selected thumbnail promise.",
    }
    (out_dir / "packaging_plan.json").write_text(json.dumps(packaging, indent=2), encoding="utf-8")
    print(json.dumps({"status": "packaging_ok", "selected_title": packaging["selected_title"]}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
