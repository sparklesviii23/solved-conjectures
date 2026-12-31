#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for name in generate check; do
    c++ -std=c++17 -O3 "$name.cpp" -o "$tmp/$name"
done
python3 -I verify.py "$tmp/generate" "$tmp/check"
gzip -dc proof.gz | "$tmp/check" 16 P --decode | tee "$tmp/replies"
cmp "$tmp/replies" replies.txt
if [[ "$*" == --rebuild ]]; then
    "$tmp/generate" 16 28 > "$tmp/raw" 2> "$tmp/search"
    cmp "$tmp/search" generation.txt
    "$tmp/check" 16 P --encode "$tmp/coded" < "$tmp/raw" > "$tmp/fresh"
    cmp "$tmp/fresh" replies.txt
    gzip -dc proof.gz | cmp - "$tmp/coded"
    echo "Regenerated stream agrees byte for byte."
fi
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
