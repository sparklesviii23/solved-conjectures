#!/usr/bin/env bash
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
toolchain="leanprover/lean4:v4.34.0-rc1"
export PATH="${HOME}/.elan/bin:${PATH}"
export PYTHONDONTWRITEBYTECODE=1
scratch="$(mktemp -d "${TMPDIR:-/tmp}/rna-three-short-helices.XXXXXXXX")"
trap 'rm -rf "$scratch"' EXIT

printf '== Lean kernel (%s)\n' "$toolchain"
lean "+${toolchain}" -DwarningAsError=true "$here/Proof.lean" | tee "$scratch/lean.log"
if grep -E 'depends on axioms' "$scratch/lean.log" | grep -vE '\[(propext|Classical\.choice|Quot\.sound)(, (propext|Classical\.choice|Quot\.sound))*\]'; then
  echo 'Non-standard Lean axiom reported' >&2
  exit 1
fi

printf '== Independent exact verifier\n'
python3 -B "$here/verify.py" | tee "$scratch/verify.log"
grep -q '"uncovered": 0' "$scratch/verify.log"

printf '== Paper build and content check\n'
tectonic -X compile "$here/paper.tex" --outdir "$scratch" >/dev/null
pdftotext -layout "$scratch/paper.pdf" "$scratch/paper.txt"
grep -q 'Three Short Helices Su' "$scratch/paper.txt"
grep -q 'Theorem 1' "$scratch/paper.txt"
pdfinfo "$scratch/paper.pdf" | grep '^Pages:'

printf '== SHA256\n'
for rel in Proof.lean verify.py verify.sh paper.tex; do
  digest="$(shasum -a 256 "$here/$rel" | awk '{print $1}')"
  printf '%s SHA256 %s\n' "$rel" "$digest"
done
digest="$(shasum -a 256 "$here/replay/full_certificate.json" | awk '{print $1}')"
printf 'replay/full_certificate.json SHA256 %s\n' "$digest"
printf 'All checks for three-short-helices passed.\n'
