import sys, sympy as sp
sys.path.insert(0, '.')
from hilb_a2 import *

# 1. tangent sanity
bad = [(lam, chi) for n in range(6) for lam in partitions(n) for mu, chi in addable(lam) if not check_tangent(lam, chi)]
print("tangent check failures:", bad)
for n in range(6):
    assert all(sum(Tan(l).values()) == 2 * n and all(v > 0 for v in Tan(l).values()) for l in partitions(n))
print("T_lam ok")

t1, t2 = sp.Rational(2, 7), sp.Rational(5, 3)
q = t1 * t2
# 2. e-f relation candidates, n -> n
def ef_test(d, dp, n):
    E = e_matrix(d, n, t1, t2); F = f_matrix(dp, n, t1, t2)
    E2 = e_matrix(d, n - 1, t1, t2) if n > 0 else {}
    F2 = f_matrix(dp, n - 1, t1, t2) if n > 0 else {}
    # e_d f_d' : n -> n-1 -> n  ; f_d' e_d : n -> n+1 -> n
    C = lin((1, compose(E2, F2)), (-1, compose(F, E)))
    return C
for n in range(3):
    for d, dp in [(0, 0), (1, 0), (0, 1), (1, -1), (2, 0), (-1, 0)]:
        C = ef_test(d, dp, n)
        offdiag = {k: v for k, v in C.items() if k[0] != k[1] and v != 0}
        diag = {k[0]: sp.nsimplify(v) for k, v in C.items() if k[0] == k[1]}
        # candidate RHS
        out = {}
        for lam in partitions(n):
            c = cmul(U(lam), cadd({(-1, -1): 1}, cscale(ONE, -1)))
            K = abs(d + dp)
            hp = series_coeffs(c, t1, t2, K, True)
            hm = series_coeffs(c, t1, t2, K, False)
            k = d + dp
            val = (hp[k] if k >= 0 else 0) - (hm[-k] if k <= 0 else 0)
            out[lam] = (1 - t1) * (1 - t2) * val / (1 - 1 / q)
        ratio = {lam: (diag.get(lam, 0) / out[lam] if out[lam] != 0 else (diag.get(lam, 0), 'rhs0')) for lam in out}
        print(n, d, dp, "offdiag", len(offdiag), "ratio LHS/RHS", ratio)
