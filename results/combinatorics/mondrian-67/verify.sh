#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 -I verify.py counts.txt
python3 -I - "$@" <<'PY'
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
import os, subprocess, sys

if sys.argv[1:] not in ([], ['--full']):
    raise SystemExit('Usage: bash verify.sh [--full]')
with TemporaryDirectory() as work:
    solver=Path(work)/'solver'
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',
                    'search.cpp','-o',solver],check=True)
    subprocess.run([solver,'--control'],input=Path('witness.txt').read_bytes(),check=True)
    if '--full' not in sys.argv:
        rows = Path('counts.txt').read_bytes().splitlines(keepends=True)
        short = b''.join(r for r in rows if int(r.split()[0]) <= 21)
        replay = subprocess.check_output([solver,'2','21'], stderr=subprocess.DEVNULL)
        if replay != short:
            raise RuntimeError('Small-window replay mismatch')
        print('Replayed all 46 windows through 21 tiles. For all 52 windows use --full.')
    else:
        groups=[(2, 21), (22, 22), (23, 23), (24, 25), (26, 26, 1, 45),
                (26, 26, 46, 57), (26, 26, 58, 58), (26, 26, 59, 59), (26, 26, 60, 67)]
        def run(index):
            return index, subprocess.check_output([solver, *map(str, groups[index])])
        with ThreadPoolExecutor(max_workers=int(os.environ.get('JOBS', 4))) as pool:
            parts=dict(pool.map(run, [8, 3, 5, 1, 4, 6, 7, 2, 0]))
        actual=b''.join(parts[i] for i in range(len(groups)))
        if actual!=Path('counts.txt').read_bytes():
            raise RuntimeError('Replay differs from counts.txt')
        print('All per-depth counts reproduced.')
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
