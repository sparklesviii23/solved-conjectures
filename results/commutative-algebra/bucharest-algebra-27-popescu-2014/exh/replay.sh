#!/bin/zsh
# Replay of every computation behind result.md (about 2 minutes, single process at a time).
set -e
cd "${0:A:h}"
PY=python3
SG=Singular
clang -O2 -o hdepth hdepth.c -lm
echo "== 1. combinatorial depth vs Singular (400 random pairs J in I, char 0 and 2)"
$PY -I validate.py 7 400 && ./hdepth eval < val_in.txt > val_hd.txt 2>/dev/null
$SG -q val.sing > val_sing.raw 2>&1
$PY -I -c "
s=[l.split()[1] for l in open('val_sing.raw') if l.startswith('D ')]
h=[l.split() for l in open('val_hd.txt')]
bad=sum(1 for k,(a,b) in enumerate(h) if a!=s[2*k] or b!=s[2*k+1])
print('cases',len(h),'mismatches',bad)"
echo "   RP^2 (char-dependent) check, expect '4 3' and '5 4':"; ./hdepth eval < rp2.txt 2>/dev/null
echo "== 2. exhaustive searches (n<=7)"; ./exhaustive.sh; tail -1 exhaustive_summary.txt
echo "== 3. base counterexample n=8 d=2 i=1"
L=$(cat cex1_line.txt)
$PY -I verify.py "$L" cex1.sing | grep -v '^[IJ] =' && $SG -q cex1.sing
$SG -q cex1_betti.sing
$SG -q cex1_sop.sing 2>&1 | grep dim_K
./hdepth eval < cex1_eval.txt 2>/dev/null | sed 's/^/   Hochster depth char0 char2: /'
$PY -I tors.py
$PY -I shell.py
echo "== 4. cone (n=9, d=3) and tensor square (n=16, d=4; hypotheses only)"
./hdepth eval < cone_eval.txt 2>/dev/null | sed 's/^/   cone Hochster depth char0 char2: /'
$PY -I prod.py prod.sing
