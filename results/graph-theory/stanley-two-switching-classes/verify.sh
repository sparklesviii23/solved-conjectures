#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 --version
python3 verify.py
lean_tool=lean
if [[ -v LEAN ]]; then lean_tool="$LEAN"; fi
"$lean_tool" --version
if grep -nE '^[[:space:]]*(axiom[[:space:]]|.*\bsorry\b|.*\badmit\b)' Proof.lean; then
  printf 'Unexpected Lean proof placeholder or user axiom\n' >&2
  exit 1
fi
output=$("$lean_tool" -DwarningAsError=true Proof.lean)
printf '%s\n' "$output"
grep -qx 'true' <<<"$output"
if grep -Eq 'sorryAx|Lean.ofReduceBool' <<<"$output"; then
  printf 'Unexpected axiom in Lean audit\n' >&2
  exit 1
fi
