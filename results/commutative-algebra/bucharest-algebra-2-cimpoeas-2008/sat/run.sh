#!/bin/bash
# run.sh n k d mode [cyc] : generate, solve, extract partition (rotations expanded), check, delete CNF
D=$(cd "$(dirname "$0")" && pwd)
PY=python3
CAD=cadical
T=$TMPDIR
tag="n$1k$2d$3$4${5}"
$PY -I $D/gen.py $1 $2 $3 $4 ${5:-x} $T/$tag.map > $T/$tag.cnf
$CAD -q $T/$tag.cnf > $T/$tag.out; rc=$?
rm -f $T/$tag.cnf
echo "rc=$rc $(head -1 $T/$tag.out)"
if [ $rc = 10 ]; then
  $PY -I $D/extract.py $T/$tag.map $T/$tag.out $1 ${5:-x} > $D/part_$tag.txt
  $PY -I $D/check.py $1 $2 $3 $D/part_$tag.txt
fi
rm -f $T/$tag.out
