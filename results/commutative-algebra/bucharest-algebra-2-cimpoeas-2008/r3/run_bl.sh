#!/bin/bash
# run_bl.sh d j glg clg bm : Theorem-BL construction (c/hsbl, mode 1, a = j) piped into the independent checker
# (round-2 r2/c/check2.c, copied to c/check2 at build time). Prints the checker verdict, the generator summary,
# and wall time and peak RSS of each process (from /usr/bin/time -l).
cd "$(dirname "$0")/c"
d=$1; j=$2; glg=${3:-24}; clg=${4:-24}; bm=${5:-1}; r=$(( (j+1)*(d-1)+1 ))
SP=${TMPDIR:-/tmp}/hsbl_$$; mkdir -p $SP
/usr/bin/time -l ./hsbl $d $j $j 1 $glg 2>$SP/g.err | /usr/bin/time -l ./check2 $r $d 0 $clg $bm 2>$SP/c.err
echo "  gen: $(grep -E 'multi-parent' $SP/g.err)"
for x in g c; do echo "  $x time/RSS: $(grep ' real' $SP/$x.err | awk '{print $1" s"}'), $(grep 'maximum resident' $SP/$x.err | awk '{printf "%.0f MB", $1/1048576}')"; done
rm -rf $SP
