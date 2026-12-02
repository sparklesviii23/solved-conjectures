#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 --version
python3 verify.py
python3 verify_bounded_response.py
lean_tool="${LEAN:-lean}"
"$lean_tool" --version
if grep -nE '^[[:space:]]*(axiom[[:space:]]|.*\bsorry\b|.*\badmit\b)' Proof.lean; then
  printf 'Lean source contains a proof placeholder or user axiom\n' >&2
  exit 1
fi
lean_output=$("$lean_tool" -DwarningAsError=true Proof.lean)
printf '%s\n' "$lean_output"
if printf '%s\n' "$lean_output" | grep -Eq "sorryAx|Lean.ofReduceBool"; then
  printf 'Unexpected axiom in Lean audit\n' >&2
  exit 1
fi
