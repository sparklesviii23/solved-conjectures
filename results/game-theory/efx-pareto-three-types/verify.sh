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
python3 -IS control.py
python3 -IS band.py
python3 -IS private.py
python3 -IS tickets.py
python3 -IS two-growing.py
python3 -IS replication.py
g++ -O3 -std=c++20 -march=native five-residual.cpp -o "$out/five-r"
"$out/five-r" 3
"$out/five-r" 4
g++ -O3 -std=c++20 frontier.cpp -o "$out/frontier"
for n in 3 4 5; do "$out/frontier" 8843 100000 "$n"; done
g++ -O3 -std=c++20 -march=native cones.cpp -o "$out/cones"
if [ "${1:-}" = --full ]; then
    python3 -IS batch.py 3 1 11 "$out/cones" > "$out/three.log"
    python3 -IS batch.py 4 1 9 "$out/cones" > "$out/four.log"
    for f in three four; do diff -u "$f.log" "$out/$f.log"; done
else
    "$out/cones" 3 1 2 2 2
    "$out/cones" 4 1 2 2 2
fi
echo 'All selected checks passed.'
