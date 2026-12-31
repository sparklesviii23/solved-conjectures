#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for name in openings indexed; do
    c++ -O3 -std=c++17 "$name.cpp" -o "$tmp/$name"
done
"$tmp/openings"
python3 -I verify.py "$tmp/indexed"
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
