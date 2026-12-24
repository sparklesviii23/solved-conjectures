#!/bin/sh
# Replay for IMAR-10 (about 15 min in total; one job at a time). Run from this folder.
set -e
P=python3
cd search
cc -O2 -o ad ad.c && cc -O2 -o hc hc.c -lm && cc -O2 -o hc2 hc2.c && cc -O2 -o lam lam.c
echo "== sharp family and lattice families (alpha, 2delta exact)"
$P -I gen.py tri | ./ad | grep -E "^trirect(3x3|4x4|5x5|6x6|7x7|8x8) "
$P -I gen.py tri | ./ad | awk '$6!~/excess=-/ && $6!="excess=0"' | head
$P -I fam3.py | ./ad | awk '{print $1,$4,$5,$6}' | grep -v -e "excess=-" -e disconnected || true
echo "== slice-projection quantities on 3000 random graphs (L17-(alpha+1) must be <= 0)"
$P -I rnd.py 1 3000 | ./lam | grep -v disconn | awk 'BEGIN{m=-99}{split($3,a,"=");split($5,c,"="); if(c[2]-a[2]-1>m) m=c[2]-a[2]-1} END{print "max L17-(alpha+1) =", m}'
echo "== constrained search, short version (prints CE_ lines only if a counterexample is found)"
for I in 2 3; do ./hc2 1 $I 100000 30 $((I+2)) 2>&1 | grep -E "done|CE_"; done
echo "== exhaustive n = 8 (about 11 s) and n = 9 (about 40 s)"
cc -O3 -o ex9 ex9.c && ./ex9 8 && ./ex9 9
echo "== source's G_p family"
$P -I gp.py | ./ad | awk '{print $1,$4,$5}' | sort -u -k2 | head -3
