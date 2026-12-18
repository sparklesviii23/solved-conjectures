#!/bin/bash
source env.sh
for model in Dense Pairmixer EGNN KBC-Net; do
 for n in 256 512 1024 2048 4096 8192 16384 32768; do
  out=results/scaleM4_${model}_$n
  "$PY" scripts/apple_scale.py "$model" "$n" > "$out.log" 2>&1 || echo "$out $?"
 done
done
for seed in 1 2; do
 "$PY" scripts/apple.py A GMT-v1 "$seed" > "results/M4_A_GMT-v1_$seed.log" 2>&1 || echo "GMT $seed $?"
done
