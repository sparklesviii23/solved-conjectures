#!/bin/sh
# replay_r2.sh -- evidence for answer_r2.md (about 10 minutes, one job at a time).
# Large intermediate census files go to $TMPDIR/alg44 and are deleted at the end.
set -e
cd "$(dirname "$0")"
P=python3
O=${TMPDIR:-/tmp}/alg44; mkdir -p $O
echo "== symbolic resolutions (F2, T, U): d^2 = 0, homogeneity, last shifts = PF + sum(n)"
for s in f2check tcheck ucheck; do echo "-- $s"; $P -I $s.py | grep -v 'shifts of'; done > resolutions.log
cat resolutions.log
echo "== Buchsbaum-Eisenbud minors"
{ echo "-- F2"; $P -I be.py f2check.py 4 2 g1,g2,g3,g4; echo "-- T"; $P -I be.py tcheck.py 5 3 g1,g2,g4,g6; echo "-- U"; $P -I be.py ucheck.py 5 3 g1,g2,g3,g4,g6; } > be.log
cat be.log
echo "== Theorem V1 check: one-point extensions of 3-generated symmetric semigroups, F <= 400"
(cd .. && cc -O2 -o check4 check4.c)
$P -I vbetti.py 400 | ../check4 | awk -F'|' '{split($2,w," "); k=w[1]" "w[2]" "w[3]" "w[4]; c[k]++} END{for(k in c) print c[k], k}' > vbetti400.log
cat vbetti400.log
echo "== census 131 <= n4 <= 200 and family comparison"
sh ../census200.sh > census200.log; grep -v BETTI census200.log | grep -v '^SY\|^AS\|^notNG' ; grep 'BETTI NG' census200.log
$P -I fam2r.py 131 200 $O/eR_*.log > fam2_131_200.log; cat fam2_131_200.log
$P -I fam3r.py 131 200 $O/eR_*.log > fam3_131_200.log; cat fam3_131_200.log
echo "== Lemma G and type-2 structure on the census n4 <= 80, and random 5-, 6-generated samples"
(cd .. && cc -O2 -o enum4 enum4.c && ./enum4 80 1 > $O/e80.log)
{ $P -I lemmaG.py $O/e80.log; $P -I lemmaG.py rand 5 300 60 1; $P -I lemmaG.py rand 6 200 70 2; } > lemmaG.log; cat lemmaG.log
$P -I t2struct.py $O/e80.log > t2struct.log; cat t2struct.log
rm -rf $O
