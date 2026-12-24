#!/bin/bash
# Replay of round 2 (ALGEBRA-2). One job at a time; peak memory about 2.3 GB (d=10, j=4 pipe).
# Writes logs/replay.log. Takes about 3 minutes.
set -e
cd "$(dirname "$0")/c"
for f in greedy0 greedy_s check2 twolevel claimA; do cc -O2 -o $f $f.c; done
L=../logs/replay.log; : > $L
echo "== round-1 certificates, re-checked with check2 ==" >> $L
C=../../cyc/cert
for f in hs_r7_d4 hs_r9_d5 hs_r11_d6 hs_r13_d5 hs_r13_d7 hs_r15_d8 hs_r16_d6 hs_r19_d7 hs_r21_d6 hs_r25_d7 hs_r31_d7; do
  r=$(echo $f | sed 's/hs_r\([0-9]*\)_d.*/\1/'); d=$(echo $f | sed 's/.*_d\([0-9]*\).*/\1/'); ./check2 $r $d 0 26 1 < $C/$f.txt 2>/dev/null >> $L; done
for f in hs_r17_d9_s1 hs_r22_d8_s11 hs_r29_d8_s1 hs_r36_d8_s9 hs_r43_d8_s1; do
  r=$(echo $f | sed 's/hs_r\([0-9]*\)_d.*/\1/'); d=$(echo $f | sed 's/.*_d\([0-9]*\)_s.*/\1/'); s=$(echo $f | sed 's/.*_s//'); ./check2 $r $d $s 26 1 < $C/$f.txt 2>/dev/null >> $L; done
echo "== HS(9,1), bracket-restricted rotation-symmetric certificate ==" >> $L
./check2 17 9 1 22 1 < ../cert/hs_r17_d9_s1_bracket.txt 2>/dev/null >> $L
echo "== Theorem 3 (two-level case j=d-4): explicit construction, d=6..10 ==" >> $L
for w in 5 6 7 8 9; do r=$(( (w-2)*w+1 )); ./twolevel $w 25 | ./check2 $r $((w+1)) 0 25 0 >> $L; done
echo "== Lemma 5 (Claim A) exhaustive check, d=6..11 ==" >> $L
for w in 5 6 7 8 9 10; do ./claimA $w >> $L; done
echo "== greedy construction piped into check2: d=9 j=2..5, d=10 j=2..6 ==" >> $L
for j in 2 3 4 5; do r=$(( (j+1)*8+1 )); ./greedy_s 8 $j 2>/dev/null | ./check2 $r 9 0 26 1 2>/dev/null >> $L; done
for j in 2 3; do r=$(( (j+1)*9+1 )); ./greedy_s 9 $j 27 2>/dev/null | ./check2 $r 10 0 27 1 2>/dev/null >> $L; done
./greedy_s 9 4 27 2>/dev/null | ./check2 46 10 0 28 1 2>/dev/null >> $L
./greedy_s 9 5 27 2>/dev/null | ./check2 55 10 0 27 1 2>/dev/null >> $L
./greedy0 9 6 0 /dev/stdout 2>/dev/null | grep -v '^DONE' | ./check2 64 10 0 25 0 >> $L
cat $L
