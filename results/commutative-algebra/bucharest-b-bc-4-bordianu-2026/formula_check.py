# Exact check (n <= NMAX, default 40) that the 3-term formula equals the definition (1.1)
# with alpha_j(S/I_{n,n}) = C(N,j) - alpha_j(I_{n,n}), alpha_j(I) from Lemma 2.2, N = 2n-1,
# for ALL 0 <= k <= q <= N; and that the reduced criterion (odd j only) gives the same hdepth as (1.2).
# Replay: python3 formula_check.py [NMAX]
import sys
from math import comb
def C(a, b): return comb(a, b) if 0 <= b <= a else 0
def G(a, b):
    # generalized binomial a(a-1)...(a-b+1)/b!, any integer a, b >= 0 (as in Lemma 2.3)
    if b < 0: return 0
    if a >= 0: return C(a, b)
    return (-1)**b * comb(b - a - 1, b)
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 40
bad = 0
HD = []
for n in range(2, NMAX + 1):
    N = 2*n - 1
    alphaI = [0 if j <= n-1 else C(n, j-n+1) for j in range(N+1)]
    alphaSI = [C(N, j) - alphaI[j] for j in range(N+1)]
    hd_def = -1; hd_red = -1
    for q in range(N+1):
        okq = True
        for k in range(q+1):
            beta = sum((-1)**(k-i) * C(q-i, k-i) * alphaSI[i] for i in range(k+1))
            s = N - q
            A = G(s+k-1, k)
            if k <= n-2:
                f = A
            else:
                j = k - n + 1
                f = A - G(s+k-n, j) + (-1)**j * G(q-n+1, j)
            if f != beta:
                bad += 1; print('MISMATCH', n, q, k, beta, f)
            if beta < 0: okq = False
        if okq: hd_def = q
        # reduced criterion: q <= n-1 feasible; n <= q <= 2n-3: all odd j<=q-n+1 with D <= A-B; q>=2n-2 infeasible
        if q <= n-1: red = True
        elif q >= 2*n-2: red = False
        else:
            s = N - q
            red = all(C(q-n+1, j) <= C(s+n+j-2, n-1+j) - C(s+j-1, j) for j in range(1, q-n+2, 2))
        if red != okq: bad += 1; print('CRITERION MISMATCH', n, q)
        if red: hd_red = q
    # downward closure of the feasible set (monotonicity)
    feas = []
    for q in range(N+1):
        s = N - q
        if q <= n-1: feas.append(True)
        elif q >= 2*n-2: feas.append(False)
        else: feas.append(all(C(q-n+1, j) <= C(s+n+j-2, n-1+j) - C(s+j-1, j) for j in range(1, q-n+2, 2)))
    if feas != [q <= hd_def for q in range(N+1)]: bad += 1; print('NOT DOWNWARD CLOSED', n)
    HD.append((n, hd_def))
    print(n, 'hdepth', hd_def, flush=True) if n <= 12 or n % 10 == 0 else None
open('formula_hdepth.txt', 'w').write(''.join('%d %d\n' % p for p in HD))
print('formula_check: n <= %d, mismatches = %d' % (NMAX, bad))
sys.exit(1 if bad else 0)
