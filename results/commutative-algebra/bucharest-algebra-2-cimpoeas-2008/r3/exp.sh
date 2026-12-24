#!/bin/bash
# exp.sh: (1) mode 0 (literal BL definition of bottoms) and mode 1 (descent search) give identical outputs;
# (2) outside the BL range (levels j+2..d need more than j levels) the same rule gives overlaps.
cd "$(dirname "$0")/c"; SP=${TMPDIR:-/tmp}/hsexp_$$; mkdir -p $SP
echo "== corrupted input: (8,3) output with line 1000 deleted (checker must reject) =="
./hsbl 8 3 3 1 2>/dev/null | sed 1000d | ./check2 29 8 0 24 1 2>/dev/null || true
echo "== mode 0 vs mode 1 (identical interval lists) =="
for dj in "4 1" "5 2" "6 2" "6 3" "7 3" "7 4" "8 3" "8 4" "8 5" "9 4"; do set -- $dj
  ./hsbl $1 $2 $2 0 2>/dev/null > $SP/m0; ./hsbl $1 $2 $2 1 2>/dev/null > $SP/m1
  if cmp -s $SP/m0 $SP/m1; then echo "d=$1 j=$2: identical, $(wc -l < $SP/m0) intervals"; else echo "d=$1 j=$2: DIFFER"; fi; done
echo "== BL rule with more levels than a (expected to fail) =="
for dja in "5 1 1" "6 1 1" "7 1 1" "8 1 1" "7 2 2" "7 2 1" "8 2 2" "9 2 2" "9 3 3" "9 3 2" "6 2 1" "8 3 2"; do set -- $dja
  r=$(( ($2+1)*($1-1)+1 )); echo "d=$1 j=$2 a=$3 (levels needed $(( $1-$2-2 ))): $(./hsbl $1 $2 $3 0 2>/dev/null | ./check2 $r $1 0 24 1 2>/dev/null | head -1)"; done
rm -rf $SP
