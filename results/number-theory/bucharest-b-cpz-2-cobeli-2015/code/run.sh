#!/bin/sh
# Replay: sh run.sh  (N=2^19+1; all primes p with p^2<=N; two parallel workers)
cd "$(dirname "$0")"
clang -O3 -march=native -o edge edge.c
N=524289
PR=$(python3 -I -c "
N=$N
ps=[p for p in range(2,800) if all(p%q for q in range(2,int(p**.5)+1)) and p*p<=N]
print(' '.join(map(str,ps)))")
i=0; : > list0; : > list1
for p in $PR; do echo $p >> list$((i%2)); i=$((i+1)); done
(for p in $(cat list0); do ./edge $p $N; done > out0.log) &
(for p in $(cat list1); do ./edge $p $N; done > out1.log) &
wait
cat out0.log out1.log | sort -t= -k2 -n > edge_N524289.log
grep -c "maxedge=1 count>=2: 0" edge_N524289.log; grep -v "maxedge=1 count>=2: 0" edge_N524289.log || echo "no prime with an edge exponent >= 2"
