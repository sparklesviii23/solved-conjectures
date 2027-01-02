#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
out=$(mktemp -d)
trap 'rm -rf -- "$out"' EXIT
python3 -IS check.py
python3 -IS boundary.py
python3 -IS split_check.py
python3 -IS short_check.py
python3 -IS lifts_check.py
for rank in 6 7 8 9; do
  g++ -std=c++17 -DRR="$rank" -O3 -march=native -ftrapv scalar.cpp -o "$out/check-scalar"
  "$out/check-scalar"
done
python3 -S glue_check.py
g++ -O3 -std=c++17 rank5.cpp -o "$out/check5"
"$out/check5"
g++ -O3 -std=c++17 imbalance.cpp -o "$out/checkimbalance"
"$out/checkimbalance"
echo "All computational checks passed."
