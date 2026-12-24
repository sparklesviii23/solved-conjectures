#!/bin/sh
# census200.sh -- census of 4-generated semigroups with 131 <= n4 <= 200, in chunks (one job at a time).
# NG lines go to $TMPDIR/alg44/eR_lo_hi.log (deleted by the caller after the family check).
cd "$(dirname "$0")"; cc -O2 -o enum4r enum4r.c
O=${TMPDIR:-/tmp}/alg44; mkdir -p $O
for r in "131 150" "151 165" "166 178" "179 189" "190 200"; do
  set -- $r
  s=$(date +%s); ./enum4r $1 $2 1 > $O/eR_$1_$2.log; e=$(date +%s)
  echo "chunk $1-$2: $((e-s)) s"; grep -v '^NG' $O/eR_$1_$2.log
done
