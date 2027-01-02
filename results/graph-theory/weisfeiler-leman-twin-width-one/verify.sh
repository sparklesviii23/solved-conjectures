#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
out=$(mktemp -d)
trap 'rm -rf -- "$out"' EXIT
g++ -O3 -std=c++17 check.cpp -o "$out/wl"
"$out/wl" > "$out/wl.txt"
diff -u results.txt "$out/wl.txt"
cat "$out/wl.txt"
echo "All computational checks passed."
