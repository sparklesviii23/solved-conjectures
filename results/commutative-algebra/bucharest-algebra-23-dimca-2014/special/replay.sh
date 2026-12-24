#!/bin/zsh
# Replay for ALGEBRA-23 (Dimca-Popescu Conjecture 3.14). Each step is light (seconds); run from this folder.
set -e
cd "$(dirname "$0")"
PY=(python3 -I)
SG=Singular
# 1. counterexample in P^3, exact over Q: Groebner basis, Hilbert series, singular points, local Tjurina numbers,
#    HF of S/I by evaluation at the two local Tjurina algebras
(cd cex && $SG -q verify_dp.sing 2>&1 | grep -v '^// \*\*' > verify.log && cat verify.log)
# 2. independent exact linear algebra (no Groebner bases), P^3 and P^4
(cd cex && $PY exact_rank.py 3 4 "x0**3*x2+x1**3*x3+x0**2*x1**2+x2**2*x3**2" 10 | tee exact_P3.log)
(cd cex && $PY exact_rank.py 4 4 "x0**3*x2+x1**3*x3+x0**2*x1**2+x2**2*x3**2+x4**4" 12 | tee exact_P4.log)
# 3. Thom-Sebastiani extensions to P^4, P^5 and coefficient variants (char 0)
(cd cex && $SG -q q2.sing 2>&1 | grep SD > q2.out && $PY ../check.py q2.out)
(cd cex && $SG -q q4.sing 2>&1 | grep SD > q4.out && $PY ../check.py q4.out)
# 4. classical special hypersurfaces over Q
$PY cases1.py 0 > b1_q.sing && $SG -q b1_q.sing 2>&1 | grep SD > b1_q.out && $PY check.py b1_q.out > b1_q.chk && tail -1 b1_q.chk
# 5. symmetric families (mod 32003 screening), e.g. seed 2 in P^3 and seed 14 in P^4
$PY gen_sym.py 2 1500 3 32003 > s2.sing && $SG -q s2.sing 2>&1 | grep SD > s2.out && $PY check.py s2.out > s2.chk && tail -1 s2.chk
$PY gen_sym.py 14 600 4 32003 > s14.sing && $SG -q s14.sing 2>&1 | grep SD > s14.out && $PY check.py s14.out > s14.chk && tail -1 s14.chk
