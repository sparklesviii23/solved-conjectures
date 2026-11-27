#!/usr/bin/env bash
# Replay every check for this entry. Usage: bash verify.sh   (from anywhere)
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
toolchain="${LEAN_TOOLCHAIN:-leanprover/lean4:v4.34.0-rc1}"
export PATH="$HOME/.elan/bin:$PATH" PYTHONDONTWRITEBYTECODE=1
scratch="$(mktemp -d "${TMPDIR:-/tmp}/fischer-k3.XXXXXXXX")"
trap 'rm -rf "$scratch"' EXIT

echo "== Gate 1: Lean kernel ($toolchain, warnings as errors)"
lean "+$toolchain" -DwarningAsError=true "$here/Proof.lean" | tee "$scratch/lean.log"
if grep -E "depends on axioms" "$scratch/lean.log" | grep -vE "\[(propext|Classical\.choice|Quot\.sound)(, (propext|Classical\.choice|Quot\.sound))*\]"; then
  echo "Non-standard axiom reported" >&2; exit 1
fi

echo "== Gate 2: independent exact checks (verify.py)"
python3 -B "$here/verify.py"

echo "== Gate 3: proof certificates (replay archive)"
unzip -q "$here/replay/fischer-parsimony-replay.zip" -d "$scratch"
cd "$scratch/phylogenetics/fischer-parsimony"
echo "-- coverage of all reference shapes, n = 12..21"
python3 -B research/verify_k3_coverage.py
echo "-- integer inequalities for n >= 22"
python3 -B frontier/check_counting.py
echo "-- pruning audit against unpruned loops (n = 8, 9, 10)"
python3 -B research/audit_pruning.py 2>/dev/null

echo "All checks for fischer-k3 passed."
