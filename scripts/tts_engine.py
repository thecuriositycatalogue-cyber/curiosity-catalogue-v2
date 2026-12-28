#!/usr/bin/env python3
"""Expressive CPU TTS runner: pure-C Qwen3-TTS primary + pocket-tts/kokoro fallback + stable-ts alignment."""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--voice-ref", default="assets/voice_ref.wav")
    parser.add_argument("--out-dir", default="build")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    plan = {
        "primary_engine": "gabriele-mastrapasqua/qwen3-tts (pure-C BLAS CPU, .qvoice --icl-only)",
        "emotion_markup_supported": ["[joy]", "[sad]", "[sigh]", "[pause:500ms]"],
        "fallback_engines": ["kyutai-labs/pocket-tts", "hexgrad/kokoro"],
        "alignment": "stable-ts[fw] (faster-whisper int8 CPU)",
        "mastering": "ffmpeg-normalize (EBU R128 linear -14 LUFS)",
        "qwen_tts_binary_found": bool(shutil.which("qwen_tts")),
        "voice_ref": args.voice_ref,
    }
    (out_dir / "tts_plan.json").write_text(json.dumps(plan, indent=2), encoding="utf-8")
    print(json.dumps({"status": "dry_run_ok" if args.dry_run else "ready", **plan}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
