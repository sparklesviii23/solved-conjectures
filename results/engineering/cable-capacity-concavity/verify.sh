#!/usr/bin/env bash
# Replays every check. Exits nonzero on any failure. Set PYTHON to select an interpreter.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
PYTHON="${PYTHON:-python3}"
"$PYTHON" verify.py --numeric
"$PYTHON" verify_peaks.py --all
"$PYTHON" link_table.py
"$PYTHON" sample_curvature.py
