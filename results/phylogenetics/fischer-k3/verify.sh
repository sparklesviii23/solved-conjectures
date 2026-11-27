#!/usr/bin/env bash
# Replay every check for this entry: Lean modules, axiom reports, and exact certificates.
# Usage: bash verify.sh            (from anywhere)
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
toolchain="${LEAN_TOOLCHAIN:-leanprover/lean4:v4.34.0-rc1}"
export PATH="$HOME/.elan/bin:$PATH"
scratch="$(mktemp -d "${TMPDIR:-/tmp}/fischer-k3.XXXXXXXX")"
trap 'rm -rf "$scratch"' EXIT

echo "== Gate 1: Lean kernel ($toolchain, warnings as errors)"
for module in Cumulative Scoring Profiles Quartet; do
  echo "-- lean/$module.lean"
  lean "+$toolchain" -DwarningAsError=true "$here/lean/$module.lean"
done

echo "== Gate 2: exact certificates"
unzip -q "$here/replay/fischer-parsimony-replay.zip" -d "$scratch"
cd "$scratch/phylogenetics/fischer-parsimony"
echo "-- coverage of all reference shapes, n = 12..21"
python3 -B research/verify_k3_coverage.py
echo "-- integer inequalities for n >= 22"
python3 -B frontier/check_counting.py
echo "-- pruning audit against unpruned loops (n = 8, 9, 10)"
python3 -B research/audit_pruning.py 2>/dev/null

echo "All checks for fischer-k3 passed."
