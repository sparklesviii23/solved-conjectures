# Replay: python3 -I ot_check.py
# OT manifolds of every type (s,t): the volume form Omega = |dw_1..dw_s dz_1..dz_t|^2 * prod y_i^{-1}
# (y_i = Im w_i) is invariant under u: (w,z) -> (sigma_i(u) w_i, sigma_{s+j}(u) z_j) when
# N(u) = prod sigma_i(u) * prod |sigma_{s+j}(u)|^2 = 1, and under translations. Its Ricci form
# rho = -sqrt(-1) d dbar log(prod y_i^{-1}) is <= 0 and nonzero. (Lemma N then gives a > 0.)
import sympy as sp
ok = True
for (s, t) in [(1, 1), (2, 1), (3, 1), (2, 2), (3, 2), (4, 3)]:
    sig = sp.symbols('s1:%d' % (s+1), positive=True)          # real embeddings, totally positive unit
    tau = sp.symbols('t1:%d' % (t+1), positive=True)          # |sigma_{s+j}(u)|
    # factor picked up by |sigma|^2 prod y^-1 under u:
    factor = sp.prod([x**2 for x in sig]) * sp.prod([x**2 for x in tau]) * sp.prod([1/x for x in sig])
    N = sp.prod(sig) * sp.prod([x**2 for x in tau])
    inv = sp.simplify(factor - N) == 0                       # factor = N(u) = 1
    # Ricci form coefficient in each w_i-direction: -d_w d_wbar log(y^-1) with y = (w - wbar)/(2i)
    w, wb = sp.symbols('w wb')
    y = (w - wb)/(2*sp.I)
    coeff = sp.simplify(-sp.diff(sp.log(1/y), w, wb))          # rho = sqrt(-1) * coeff dw ^ dwbar
    neg = sp.simplify(coeff * y**2) == sp.Rational(-1, 4)      # coeff = -1/(4 y^2) < 0
    ok &= inv and neg
    print('(s,t)=(%d,%d): invariance factor = N(u): %s ; rho_ww = %s (negative): %s' % (s, t, inv, coeff, neg))
print('OT all types:', 'PASS' if ok else 'FAIL')
