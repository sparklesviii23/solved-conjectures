# Exact-integer verification of Conjecture 3.4 for 2 <= n <= NMAX (default 2000), with the alpha of proof.md.
# Uses the reduced criterion (proof.md Lemma 2.2) and downward closure (Lemma 2.3):
#   q feasible  <=>  q <= n-1, or n <= q <= 2n-3 and D <= A - B for every odd j in [1, q-n+1].
# For each n it computes hdepth exactly (largest feasible q, located by checking feasibility of
# floor(alpha n)-2, -1, 0) and checks hdepth in {floor(alpha n)-2, floor(alpha n)-1}.
# floor(alpha n) is certified from a 60-digit enclosure of alpha.
# Replay: python3 smalln.py [NMAX]
import sys
from math import comb
from fractions import Fraction
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
# alpha enclosure (from rigorous.py; width < 1e-54):
A_LO = Fraction('1.817007037584595592822279773856016241229733425929620023')
A_HI = Fraction('1.817007037584595592822279773856016241229733425929620025')
def floor_alpha(n):
    f = (A_LO*n).__floor__()
    assert (A_HI*n).__floor__() == f, 'floor(alpha n) not certified'
    return f
def feasible(n, q):
    if q <= n-1: return True
    if q >= 2*n-2: return False
    m = q-n+1; s = 2*n-1-q
    # j = 1
    j = 1
    D = m                              # C(m,1)
    A = comb(s+n-1, n)                 # C(s+n+j-2, n-1+j)
    B = s                              # C(s+j-1, j)
    while j <= m:
        if D > A - B: return False
        # advance j -> j+2
        T = s+n+j-2; K = n-1+j
        D = D*(m-j)*(m-j-1)//((j+1)*(j+2))
        A = A*(T+1)*(T+2)//((K+1)*(K+2))
        B = B*(s+j)*(s+j+1)//((j+1)*(j+2))
        j += 2
    return True
bad = 0; out = []
for n in range(2, NMAX+1):
    fa = floor_alpha(n)
    lo = fa-2
    assert feasible(n, lo-1) or lo-1 < 0
    if not feasible(n, lo):
        bad += 1; print('FAIL: floor(alpha n)-2 infeasible at n =', n); continue
    if feasible(n, fa):
        bad += 1; print('FAIL: floor(alpha n) feasible at n =', n); continue
    h = lo+1 if feasible(n, lo+1) else lo
    out.append((n, h, fa))
    if n <= 30 or n % 250 == 0:
        print(n, 'hdepth', h, 'floor(alpha n)', fa, 'offset', h-fa, flush=True)
print('smalln: 2 <= n <= %d, failures = %d' % (NMAX, bad))
with open('smalln_hdepth.txt', 'w') as f:
    for n, h, fa in out: f.write('%d %d %d\n' % (n, h, fa))
sys.exit(1 if bad else 0)
