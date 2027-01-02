#!/usr/bin/env bash
# Quick checks by default. Pass --full to include the full real valuation searches.
set -eu
cd "$(dirname "$0")"
out=$(mktemp -d)
echo "Temporary outputs in $out"
export PYTHONDONTWRITEBYTECODE=1
(
 cd matroid
 python3 -IS check.py
 python3 -IS boundary.py
 python3 -IS split_check.py
 python3 -IS short_check.py
 python3 -IS lifts_check.py
 for rank in 6 7 8 9; do
   g++ -std=c++17 -DRR="$rank" -O3 -march=native -ftrapv scalar.cpp -o "$out/check-scalar"
   "$out/check-scalar"
 done
 python3 -S glue_check.py
 g++ -O3 -std=c++17 rank5.cpp -o "$out/check5"
 "$out/check5"
 g++ -O3 -std=c++17 imbalance.cpp -o "$out/checkimbalance"
 "$out/checkimbalance"
)
(
 cd wl
 g++ -O3 -std=c++17 check.cpp -o "$out/wl"
 "$out/wl" > "$out/wl.txt"
 diff -u results.txt "$out/wl.txt"
 cat "$out/wl.txt"
)
(
 cd occupancy
 python3 check.py
 python3 audit.py
 python3 interval.py
 python3 arithmetic.py
 python3 geometry_audit.py
)
(
 cd qutrit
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
 python3 -IS check_six.py
 python3 -IS check_volume.py
 python3 -IS check_double.py
 python3 -IS check_circles.py
 python3 -IS check_stability.py
 python3 -IS check_polar.py
 python3 -IS check_heavy.py
 g++ -std=c++17 -O3 -ftrapv check_angles6.cpp -o "$out/angles6"
 "$out/angles6"
)
(
 cd efx
 python3 control.py
 python3 -IS activation.py
 python3 -IS band.py
 python3 -IS private.py
 python3 -IS tickets.py
 python3 -IS general/two-growing.py
 python3 -IS general/reserve-boundary.py
 python3 -IS general/ordinal-boundary.py
 python3 -IS general/two-choices.py
 python3 -IS general/levels.py
 python3 general/check.py
 python3 -IS general/secretive.py
 python3 -IS general/replication.py
 g++ -O3 -std=c++20 -march=native general/five-residual.cpp -o "$out/five-r"
 "$out/five-r" 3
 "$out/five-r" 4
 g++ -O3 -std=c++20 frontier.cpp -o "$out/frontier"
 for n in 3 4 5; do "$out/frontier" 8843 100000 "$n"; done
 g++ -O3 -std=c++20 -march=native cones.cpp -o "$out/cones"
 if [ "${1:-}" = --full ]; then
    python3 batch.py 3 1 11 "$out/cones" > "$out/three.log"
    python3 batch.py 4 1 9 "$out/cones" > "$out/four.log"
    python3 batch.py 5 0 10 "$out/cones" > "$out/five.log"
    for f in three four five; do diff -u "$f.log" "$out/$f.log"; done
 else
    "$out/cones" 3 1 2 2 2
    "$out/cones" 4 1 2 2 2
    "$out/cones" 5 0 1 1 1 7
 fi
)
echo 'All selected checks passed.'
