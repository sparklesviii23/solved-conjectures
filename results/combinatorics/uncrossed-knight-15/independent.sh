#!/usr/bin/env bash
set -euo pipefail
out=${1:?Specify a working directory}
mkdir -p "$out"
src=$(cd "$(dirname "$0")" && pwd)
"${CXX:-c++}" -std=c++17 -O3 "$src/independent.cpp" -o "$out/independent"
"$out/independent" "$out/independent.bin"
python3 -I - "$out" <<'PY'
import hashlib
from pathlib import Path
import sys

work = Path(sys.argv[1])
records = (work / "independent.bin").read_bytes()
digest = hashlib.sha256(records).hexdigest()
if digest != "d415dab0057c3bbf386a46493005f09c9842b1aa370ea476ac6cfc9c28a59365":
    raise ValueError("Quarter catalogue digest mismatch")
print("Sorted quarter catalogue SHA256", digest)
primary = work / "eligible.bin"
if primary.is_file():
    data = primary.read_bytes()
    ordered = sorted(data[i:i+51] for i in range(0, len(data), 51))
    if b"".join(ordered) != records:
        raise ValueError("Quarter catalogues differ")
    print("Both algorithms agree on all 362267 eligible quarter records.")
PY
