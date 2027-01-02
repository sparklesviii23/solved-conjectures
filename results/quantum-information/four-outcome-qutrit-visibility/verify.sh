#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
out=$(mktemp -d)
trap 'rm -rf -- "$out"' EXIT
export PYTHONDONTWRITEBYTECODE=1
python3 -IS check_family.py
python3 -IS check_cyclic.py
python3 -IS check_planar.py
python3 -IS check_curvature.py
python3 -IS check_flag.py
python3 -IS check_rays.py
python3 -IS check_lift.py
g++ -std=c++17 -O3 angular_geometry.cpp -o "$out/geom"
"$out/geom"
g++ -std=c++17 -O3 angular_cells.cpp -lgmpxx -lgmp -o "$out/angles"
"$out/angles"
python3 -IS check_direct_rays.py
