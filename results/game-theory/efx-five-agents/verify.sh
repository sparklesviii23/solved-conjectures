#!/usr/bin/env bash
# Quick checks by default. Pass --full for the complete valuation-cone searches.
set -euo pipefail
cd "$(dirname "$0")"
case "${1:-}" in
  ""|--full) ;;
  *) echo "Usage: $0 [--full]" >&2; exit 2 ;;
esac
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
export PYTHONDONTWRITEBYTECODE=1
python3 -IS reserve-boundary.py
python3 -IS ordinal-boundary.py
python3 -IS two-choices.py
python3 -IS check.py
python3 -IS activation.py
python3 -IS secretive.py
g++ -O3 -std=c++20 -march=native cones.cpp -o "$out/cones"
if [ "${1:-}" = --full ]; then
    python3 -IS batch.py 5 0 10 "$out/cones" > "$out/five.log"
    diff -u five.log "$out/five.log"
else
    "$out/cones" 5 0 1 1 1 7
fi
echo 'All selected checks passed.'
