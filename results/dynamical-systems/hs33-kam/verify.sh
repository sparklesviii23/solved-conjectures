#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python_bin="${PYTHON:-python3}"
"$python_bin" -I -B replay.py --workers "${THREADS:-4}"
"$python_bin" -I -B verify.py jet33.json
"$python_bin" -sEB check.py jet33.json
lean --version
lean -DwarningAsError=true Proof.lean
"$python_bin" -I - <<'END'
from pathlib import Path
import hashlib
for p in sorted(Path('.').rglob('*')):
    if p.is_file() and p.name != 'verification.txt' and '__pycache__' not in p.parts:
        print(p, 'SHA256', hashlib.sha256(p.read_bytes()).hexdigest())
END
