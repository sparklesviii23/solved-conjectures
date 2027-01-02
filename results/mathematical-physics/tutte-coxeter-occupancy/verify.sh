#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
python3 check.py
python3 audit.py
python3 interval.py
python3 arithmetic.py
python3 geometry_audit.py
echo "All computational checks passed."
