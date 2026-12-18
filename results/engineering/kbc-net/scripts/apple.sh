#!/bin/bash
source env.sh
for task in A D; do
 for model in Dense Pairmixer EGNN KBC-Net; do
  for seed in 0 1 2; do
   if [[ "$model" == KBC-Net && ( "$task" == A || "$seed" == 0 ) ]]; then continue; fi
   out=results/M4_${task}_${model}_$seed
   if [[ ! -s "$out.json" ]]; then
    "$PY" -u scripts/apple.py "$task" "$model" "$seed" > "$out.log" 2>&1 || echo "$out failed"
   fi
  done
 done
done
