#!/usr/bin/env bash
set -euo pipefail
src="$(cd "${1:?Usage: bash verify-autoprize.sh PROBLEM_DIRECTORY}" && pwd)"
lean --version | grep -F 'version 4.36.0'
d="$(mktemp -d)"
trap 'rm -rf "$d"' EXIT
slug="$(python3 - "$src/source.json" <<'PY'
import json, re, sys
slug = json.load(open(sys.argv[1]))['slug']
assert re.fullmatch(r'[a-z0-9-]+', slug)
print(slug)
PY
)"
curl -fsS --max-time 30 "https://autoprize.org/api/impossible/problem?slug=$slug" -o "$d/problem.json"
python3 - "$src" "$d" <<'PY'
import hashlib, json, pathlib, sys
src, tmp = map(pathlib.Path, sys.argv[1:])
meta = json.loads((src/'source.json').read_text())
live = json.loads((tmp/'problem.json').read_text())
assert live['slug'] == meta['slug']
for path, data, key in [
    ('Spec.lean', live['spec'].encode('utf-8'), 'spec_sha256'),
    ('Solution.lean', (src/'Solution.lean').read_bytes(), 'solution_sha256'),
]:
    if hashlib.sha256(data).hexdigest() != meta[key]:
        raise SystemExit(f'{path}: SHA-256 mismatch')
    (tmp/path).write_bytes(data)
PY
cd "$d"
# Some unchanged upstream specs name unused binders. Keep all other
# spec warnings and every solution warning fatal.
lean -Dlinter.unusedVariables=false -DwarningAsError=true -o Spec.olean Spec.lean
LEAN_PATH=. lean -DwarningAsError=true Solution.lean
