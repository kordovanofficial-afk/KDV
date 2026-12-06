#!/usr/bin/env bash
# One-time (per fresh container) setup for the reel pipeline. Free tools only.
# Creates tools/reel/.venv with CPU torch + chatterbox-tts (narration). Needs ffmpeg + node playwright (preinstalled).
set -e
cd "$(dirname "$0")"
[ -x .venv/bin/python ] || python3 -m venv .venv
.venv/bin/pip install -q torch torchaudio --index-url https://download.pytorch.org/whl/cpu
.venv/bin/pip install -q chatterbox-tts pillow
echo "setup ok"
