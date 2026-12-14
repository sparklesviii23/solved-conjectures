#!/bin/sh
set -eu
. ./env.sh
D=../qutrit-conditional-harmonics
for f in "$@"; do
 v=$(echo "$f" | sed -E 's/^h([0-9]+).*/.\1/')
 python "$D/pack.py" "$f.npz" "$f-raw.gz" 4 0 "$v" .4 12 10 6 281474976710656 >"$f-pack.log"
 python3 -IS "$D/export.py" "$f-raw.gz" "$f.gz" >>"$f-pack.log"
 if python3 -IS ../qutrit-residual-compression/replay.py "$f.gz" "$v" >"$f-exact.log" 2>&1; then
  echo "accepted $f"
 else
  echo "rejected $f"
 fi
done
