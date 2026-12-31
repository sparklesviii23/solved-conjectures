#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d "${TMPDIR:-/tmp}/maze12.XXXXXXXX")
trap 'rm -rf "$work"' EXIT
for source in layer maze; do
    "${CXX:-c++}" -std=c++17 -O3 "$source.cpp" -o "$work/$source"
    echo "$source.cpp"
    "$work/$source" "$work/$source.txt" | tee "$work/$source.log"
done
cmp patterns.txt "$work/layer.txt"
python3 -I verify.py "$work/maze.txt"
python3 -I - "$work" <<'PY'
import re
import sys
from pathlib import Path

folder = Path(sys.argv[1])
expected = [0, 2, 1, 5, 7, 18, 40, 197, 669, 2938, 10520, 40747]
for path, field in [('layer.log', 'strict'), ('maze.log', 'orbits')]:
    pairs = re.findall(r'n=(\d+) .*?'+field+r'=(\d+)', (folder/path).read_text())
    if [(int(n), int(x)) for n, x in pairs] != list(enumerate(expected, 1)):
        raise ValueError('inconsistent counts in ' + path)
print('A175002 populations 1 through 12 agree in both runs')
PY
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
