#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 -I verify.py --jobs "${JOBS:-4}" | diff -u check.txt -
cat check.txt
lean --version
lean -DwarningAsError=true Proof.lean
python3 -I - <<'END'
from pathlib import Path
import hashlib
for p in sorted(Path('.').iterdir()):
    if p.is_file() and p.name != 'verification.txt':
        print(p, 'SHA256', hashlib.sha256(p.read_bytes()).hexdigest())
END
