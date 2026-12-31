#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
"${CXX:-c++}" -std=c++17 -O3 search.cpp -o "$work/search"
"$work/search" "$work/terminal.txt" "$work/eligible.bin"
cmp "$work/terminal.txt" terminal.txt
python3 -I verify.py
bash independent.sh "$work"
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
