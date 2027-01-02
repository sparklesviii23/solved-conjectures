#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
out=$(mktemp -d)
trap 'rm -rf -- "$out"' EXIT
export PYTHONDONTWRITEBYTECODE=1
python3 -IS check_direct_rays.py
python3 -IS check_six.py
python3 -IS check_volume.py
python3 -IS check_double.py
python3 -IS check_circles.py
python3 -IS check_stability.py
python3 -IS check_polar.py
python3 -IS check_heavy.py
g++ -std=c++17 -O3 -ftrapv check_angles6.cpp -o "$out/angles6"
"$out/angles6"
