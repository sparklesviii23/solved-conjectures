#!/bin/sh
# Full exact scans of the p-tomography triangle T(K) of T_{N*}, K rows, all primes p<=47.
cd "$(dirname "$0")"
K=${K:-262144}
for p in 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47; do for thr in 2 3; do for adj in 0 1; do echo "$p $thr $adj"; done; done; done | \
 xargs -P 4 -n 3 sh -c './zscan full $0 '"$K"' $1 $2 > logs/full/p$0_K'"$K"'_thr$1_adj$2.txt'
