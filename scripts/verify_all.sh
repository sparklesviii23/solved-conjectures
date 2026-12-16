#!/usr/bin/env bash
# Replay discovered shell wrappers, not the full evidence ledger.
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
echo "All ${#scripts[@]} discovered wrappers replayed successfully."
