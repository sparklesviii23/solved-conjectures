#!/bin/bash
# table.sh : the small SAT table of result.md (partitions written to a temp dir, not over sat/parts)
D=$(cd "$(dirname "$0")"; pwd); export OUTDIR=${TMPDIR:-/tmp}/a31t_$$; mkdir -p $OUTDIR
for a in "7 3 4" "7 3 5" "8 3 4" "8 3 5" "9 3 5" "9 3 6" "10 3 5" "10 3 6" "11 3 6" "11 3 7" "12 3 6" "12 3 7" "13 3 7" "13 3 8" "14 3 7" "14 3 8" \
         "10 4 6" "11 4 7" "12 4 7" "12 4 8" "15 4 9" "13 5 9" "14 5 9" "14 5 10" "15 6 11" "16 6 12"; do
  set -- $a; echo "$($D/run.sh $1 $2 $3 1 2>/dev/null | grep -E 'result|VALID' | tr '\n' ' ')"
done
rm -rf $OUTDIR
