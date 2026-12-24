#!/bin/bash
# Replay of round 3 (ALGEBRA-2). One job at a time (each generator|checker pipe is one job).
# Peak about 2.4 GB (d=10, j=5: generator 1.0 GB + checker 1.35 GB). About 3 minutes in total.
# Writes logs/replay.log.
set -e  # exp.sh is run with its own error handling
cd "$(dirname "$0")"
cc -O2 -o c/hsbl c/hsbl.c
cc -O2 -o c/check2 ../r2/c/check2.c      # independent checker from round 2, unchanged
L=logs/replay.log; : > $L
echo "== counts of HS members (logs/counts.log) ==" >> $L
python3 -I counts.py > logs/counts.log; echo "written" >> $L
echo "== Theorem D: BL construction | check2, all (d,j) with 2j >= d-2, j <= d-3, d <= 10, r <= 64 ==" >> $L
for dj in "4 1" "5 2" "6 2" "6 3" "7 3" "7 4" "8 3" "8 4" "8 5" "9 4" "9 5" "9 6"; do set -- $dj
  echo "d=$1 j=$2:" >> $L; ./run_bl.sh $1 $2 24 26 1 >> $L 2>&1; done
echo "d=10 j=6:" >> $L; ./run_bl.sh 10 6 24 25 0 >> $L 2>&1
echo "d=10 j=4:" >> $L; ./run_bl.sh 10 4 27 27 1 >> $L 2>&1
echo "d=10 j=5:" >> $L; ./run_bl.sh 10 5 27 27 1 >> $L 2>&1
echo "== experiments (logs/exp.log) ==" >> $L
./exp.sh >> $L 2>&1
echo "VALID lines: $(grep -c '^VALID' $L)   (expected 15)" >> $L
cat $L
