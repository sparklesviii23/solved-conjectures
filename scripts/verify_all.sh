#!/usr/bin/env bash
# Replay every entry in results/. Each entry ships its own verify.sh.
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
shopt -s nullglob
scripts=("$root"/results/*/*/verify.sh)
if (( ${#scripts[@]} == 0 )); then echo "No entries found." >&2; exit 1; fi
for script in "${scripts[@]}"; do
  entry="$(basename "$(dirname "$script")")"
  echo "################ $entry"
  bash "$script"
done
echo "All ${#scripts[@]} entries replayed successfully."
