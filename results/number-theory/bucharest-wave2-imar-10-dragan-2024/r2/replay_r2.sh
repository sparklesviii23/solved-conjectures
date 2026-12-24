#!/bin/sh
# Replay for IMAR-10 round 2 (run from this folder; one job at a time).
# Short part about 2 min; the exhaustive n = 9 check and the beam search are listed at the end (long).
set -e
P=python3
cc -O2 -o rprof rprof.c && cc -O2 -o rside rside.c && cc -O2 -o rside2 rside2.c && cc -O3 -o exu exu.c && cc -O3 -o ext ext.c && cc -O3 -o corner corner.c -lm
S=../search
echo "== profile phi(r) - alpha on grid families (first columns: name n alpha 2delta)"
$P -I $S/gen.py tri | ./rprof | awk '{split($3,a,"=");split($4,b,"=");s="";for(i=6;i<=NF;i++)s=s" "($i-a[2]);print $1,a[2],b[2],"|",s}' | grep -E "^trirect(4x4|5x5|6x6|4x6) "
echo "== side split (value - alpha; must be <= 1 for slice/one/kplus/two by Theorem 1, Cor. 2 and R_i)"
( (cd $S && $P -I gen.py tri && $P -I rnd.py 11 3000 && $P -I gp.py && cat G8.txt); $P -I ears.py < T4.txt ) | ./rside2 | grep -v disconn | \
 awk '{split($3,A,"=");al=A[2]; for(i=4;i<=9;i++){split($i,B,"="); v=B[2]-al; k=B[1]; if(!(k in mx)||v>mx[k]) mx[k]=v; if(v==1) eq[k]++}} END{for(k in mx) print k, "max(value-alpha)=", mx[k], " #graphs at alpha+1:", eq[k]+0}'
echo "== exhaustive n = 8"
./exu 8
echo "== corner annealing control (should print TIGHT ...)"
./corner 1 18 2 3 3 1 3000000 1 1000 | cut -c1-60
echo "== long runs (not executed here):"
echo "   ./exu 9                       # about 3 min"
echo "   ./ext 2 200 20 1 < T4.txt      # about 28 min, 210 MB"
echo "   ./corner_batch.sh             # about 13 min"
