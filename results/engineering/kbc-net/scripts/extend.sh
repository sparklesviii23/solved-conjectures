#!/bin/bash
source env.sh
for pair in "Pairmixer 512" "KBC-Net 1024" "EGNN 8192"; do
 set -- $pair
 "$PY" scripts/apple_scale.py "$1" "$2" extend > results/scaleM4_$1_$2.log 2>&1 || echo "$pair $?"
done
for name in Dense Pairmixer EGNN; do
 for n in 256 512 1024 2048 4096 8192 16384 32768; do
  "$PY" scripts/apple_scale.py "$name" "$n" half > "results/half_${name}_$n.log" 2>&1 || echo "$name $n $?"
 done
done
