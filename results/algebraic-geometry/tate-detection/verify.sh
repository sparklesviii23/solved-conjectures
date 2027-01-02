#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
here=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
unset PYTHONOPTIMIZE
python3 verify.py
python3 planes.py > "$tmp/planes.log"
python3 check_uniform.py > "$tmp/uniform.log"
sh check.sh > "$tmp/check.log"
(cd "${MATHLIB_PROJECT:-$here}" && lake env lean -DwarningAsError=true "$here/Proof.lean") > "$tmp/combined.log"
for log in planes uniform check; do
  diff -u "$log.log" "$tmp/$log.log"
  cat "$log.log"
done
diff -u check.log "$tmp/combined.log"
test "$(grep -c 'depends on axioms' check.log)" -eq 19
if grep -q sorryAx check.log; then exit 1; fi
echo 'Combined and separate Lean reports match.'
python3 - <<'PY'
import hashlib
from pathlib import Path
for f in sorted(Path('.').iterdir()):
    if f.suffix in {'.lean', '.py', '.sh', '.zip', '.tex', '.pdf', '.toml'} or f.name == 'lean-toolchain':
        print(f.name, "SHA256", hashlib.sha256(f.read_bytes()).hexdigest())
PY
