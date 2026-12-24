#!/bin/bash
# Repeats all checks (about one minute).  Needs python3 with numpy and scipy (PY=...); certify.py needs only python3.
# certify_shape.cpp needs a C++17 compiler (CXX=..., default clang++).  "bash verify.sh wide" proves the full density interval of Theorem 4 (some minutes).
# "bash verify.sh search" repeats the two-dimensional search as well (about 1.5 minutes more).
cd "$(dirname "$0")"; PY=${PY:-python3}; export OMP_NUM_THREADS=1; T=$(mktemp -d)
$PY certify.py > $T/1 2>&1 &
i=2; for w in mult dens blind half robust; do $PY test_bodies.py $w > $T/$i 2>&1 & i=$((i+1)); done
$PY test_shape.py shape_ice.json .10537 .10427 .10647 > $T/7 2>&1 &
$PY test_shape.py shape_020.json > $T/8 2>&1 &
$PY test_shape.py shape_030.json > $T/9 2>&1 &
wait
$PY test_logs.py > $T/a 2>&1 &
$PY test_logs2.py > $T/a2 2>&1 &
wait
${CXX:-clang++} -O2 -std=c++17 -ffp-contract=off -frounding-math -pthread -w certify_shape.cpp -o $T/cs || echo "FAIL compile"
for b in ice 020 030; do $PY mesh.py body_$b.json $T/mesh_$b; done
(echo "Theorem 4, ice"; $T/cs $T/mesh_ice 0.10532 0.10541 15 8; echo "Theorem 4, 0.2"; $T/cs $T/mesh_020 0.2 0.2 1 8; echo "Theorem 4, 0.3"; $T/cs $T/mesh_030 0.3 0.3 1 8) > $T/b 2>&1
if $T/cs $T/mesh_ice 0.1037 0.1037 1 8 > /dev/null; then echo "FAIL control"; else echo "PASS control: body_ice.json is not accepted at the density 0.1037"; fi > $T/c
if $T/cs control_star.txt 0.1054 0.1054 1 8 > $T/star; then echo "FAIL control"; elif grep -q "^FAIL every triangle" $T/star; then echo "PASS control: a star polyhedron (great icosahedron) is not accepted as a convex body"; else echo "FAIL control"; fi > $T/d; rm $T/star
${CXX:-clang++} -O3 -std=c++17 -pthread -w search/gap.cpp -o $T/gp && ($T/gp 10 8 4 1 0.15 > $T/gp1 & $T/gp 10 8 4 1 0.3 > $T/gp2 & wait; for i in 1 2; do $PY search/gap_check.py < $T/gp$i; done > $T/e); rm -f $T/gp $T/gp1 $T/gp2
if [ "$1" = wide ]; then
  for r in "0.1043 0.1050" "0.1050 0.1057" "0.1057 0.1064"; do $T/cs $T/mesh_ice $r 40 4 > "$T/w${r%% *}" 2>&1 & done; wait
fi
rm -f $T/cs $T/mesh_*
if [ "$1" = search ]; then
  for r in .05 .1 .15 .2 .25; do $PY search2d.py $r 40 > $T/s$r 2>&1 & done; wait
  for r in .3 .35 .4 .45; do $PY search2d.py $r 40 > $T/s$r 2>&1 & done; wait
fi
cat $T/*; p=$(cat $T/* | grep -c '^PASS'); e=$(cat $T/* | grep -v '^PASS' | grep -v '^     ' | grep -v '^  n=' | grep -v '^Theorem 4' | grep -v '^reach' | grep -vc 'ALL PASS'); rm -r "$T"
echo "verify: $p PASS, $e other lines"; [ $e -eq 0 ]
