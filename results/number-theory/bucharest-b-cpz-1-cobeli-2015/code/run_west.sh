#!/bin/sh
# Conjecture 2 (square-free western edge) up to row K=262144: p-part for every prime p with p^2<=K
# (primes 53..509; p<=47 are in logs/full). Uses 2 cores.
cd "$(dirname "$0")"
K=262144
python -c "
ps=[p for p in range(53,510) if all(p%q for q in range(2,int(p**.5)+1))]
print('\n'.join(map(str,ps)))" | xargs -P 2 -n 1 sh -c './zscan full $0 '"$K"' 2 0 | grep -E "WEST|SUMMARY|MULTI|ZERO" > logs/west/p$0.txt'
