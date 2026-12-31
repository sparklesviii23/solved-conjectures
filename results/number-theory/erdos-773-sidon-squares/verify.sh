#!/usr/bin/env bash
# The export targets follow Tyler Holland's Erdos773 verification procedure.
set -euo pipefail
cd "$(dirname "$0")"
python3 -I verify.py
bash finite/verify.sh
mkdir -p .lake/build/lib/lean
tmp=$(mktemp -d .lake/replay.XXXXXXXX)
trap 'rm -rf "$tmp"' EXIT
if [[ ! -f .lake/packages/mathlib/.lake/build/lib/lean/Mathlib/NumberTheory/LSeries/WeakPNT.olean ]]; then
  modules=$(awk '/^public import Mathlib\./ {print $3}' Proof.lean)
  lake exe cache get $modules
fi
lake env lean --version
lake env lean -j4 -DwarningAsError=true -o .lake/build/lib/lean/Proof.olean Proof.lean | tee "$tmp/proof.txt"
for t in IndependentPowerAudit.four_distinct_roots Erdos773.same_maximum Erdos773.fixed_saving Erdos773.erdos_773_negative; do
  grep -Fxq "'$t' depends on axioms: [propext, Classical.choice, Quot.sound]" "$tmp/proof.txt"
done
lake env lean -DwarningAsError=true Checks.lean
targets=(
  Quot Quot.mk Quot.lift Quot.ind
  Erdos773.fixed_saving Erdos773.erdos_773_negative
  IndependentPowerAudit.unconditional IndependentPowerAudit.explicit_bound
  IndependentPowerAudit.no_almost_full IndependentPowerAudit.four_distinct_roots
  propext Quot.sound Classical.choice
  Nat.add Nat.sub Nat.mul Nat.pow Nat.gcd Nat.div Nat.mod Nat.beq Nat.ble
  Nat.land Nat.lor Nat.xor Nat.shiftLeft Nat.shiftRight String.ofList
  Char.ofNat List eagerReduce Nat String String.mk Char optParam autoParam
  semiOutParam outParam
)
lake env leanexport Proof -- "${targets[@]}" > "$tmp/proof.ndjson"
lake env con-ron --verified --jobs=4 "$tmp/proof.ndjson" 2>&1 | tee "$tmp/result.txt"
grep -Eq '^con-ron: accepted [0-9]+ declarations \(--verified\)' "$tmp/result.txt"
python3 -I - <<'PY'
import hashlib
from pathlib import Path
for p in sorted([*Path('.').glob('*'), *Path('finite').glob('*')]):
    if p.is_file() and (p.suffix in {'.lean', '.py', '.sh', '.cpp', '.tex', '.pdf', '.patch', '.toml', '.json', '.zip'} or p.name == 'lean-toolchain'):
        print(p, 'SHA256', hashlib.sha256(p.read_bytes()).hexdigest())
PY
