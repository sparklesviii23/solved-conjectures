#!/bin/sh
# sequential hill-climb sweep; summary lines to hc_sweep.log, best graphs to hc_best/
mkdir -p hc_best; : > hc_sweep.log
for lm in "1 2" "2 2" "2 4" "3 3" "3 6" "4 4"; do set -- $lm; for bip in 0 1; do for seed in 1 2; do
  ./hcbow $seed $1 $2 100000 36 $bip > hc_best/l$1_m$2_b${bip}_s$seed.txt 2>/dev/null
  head -1 hc_best/l$1_m$2_b${bip}_s$seed.txt | sed "s/^/seed=$seed /" >> hc_sweep.log
done; done; done
echo done >> hc_sweep.log
