# The Curiosity Catalogue v2

100% automated, $0-cost, 100% CPU YouTube long-form (8–12+ min daily) + 3x daily Shorts funnel pipeline for **The Curiosity Catalogue** (`@TheCuriosityCatalogue`).

## Key Upgrades in v2
- **Expressive CPU TTS:** Pure-C `gabriele-mastrapasqua/qwen3-tts` (`QwenLM/Qwen3-TTS` 0.6B/1.7B) with `.qvoice` Chris voice cloning (`--icl-only`), `--instruct`/`--emotion` controls, and inline `[joy]`, `[sad]`, `[sigh]`, `[pause:500ms]` cues + emergency fallback (`pocket-tts` / `kokoro`).
- **Word-Level Sync & Mastering:** `jianfch/stable-ts` (`stable-ts[fw]` + 8-bit CPU `faster-whisper`) for exact 3–5s beat pacing and phrase-matched auto-chapters + `slhck/ffmpeg-normalize` EBU R128 mastering.
- **Full-Body Character Scene Acting (Zero Static Head-Bobbing):** `scripts/action_director.py` choreographs full-body 2D skeletal IK (`wrong-nebula/bonedry`), vector sets (`wrong-nebula/clipen`), and mouth visemes (`DanielSWolf/rhubarb-lip-sync`). `scripts/qa_gate.py` enforces an **anti-head-bob pose-variance check** that fails any scene where only the head moves.
- **Closed-Loop Growth Engine:** Daily YouTube Data API v3 outlier topic miner (`scripts/outlier_miner.py`), packaging-first 3-title/3-thumbnail selection before scripting, and weekly YouTube Analytics feedback (`scripts/analytics_sync.py` -> `data/performance_memory.json`).

## Required GitHub Actions Secrets
- `GEMINI_API_KEY` — AI Director & Script/Packaging generation
- `YOUTUBE_CLIENT_SECRET_JSON` / `YOUTUBE_REFRESH_TOKEN` — YouTube Data API v3 & Analytics API
- `APPRISE_URLS` — Unified alert targets (e.g. `ntfy://<topic> tgram://<bot_token>/<chat_id>`)
