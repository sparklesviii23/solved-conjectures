#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 -I optimal.py | tee "$work/inclusion.txt"
python3 -I independent.py | tee "$work/subtraction.txt"
python3 -I verify.py "$work/inclusion.txt" "$work/subtraction.txt"
lean --version
lean -DwarningAsError=true Proof.lean
python3 -I - <<'PY'
from pathlib import Path
import hashlib
for p in sorted(Path('.').iterdir()):
    if not p.is_file() or p.name == 'verification.txt':
        continue
    print(p, 'SHA256', hashlib.sha256(p.read_bytes()).hexdigest())
PY
