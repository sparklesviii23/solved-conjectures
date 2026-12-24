"""Theorem 2: the mass left approaches exp(-rapidity) as the exhaust is focused and the burn is slow."""
import numpy as np, sys
from jets import Jet
from drive import Drive
bad = 0; L = 1.0; m0 = 0.3; best = []
q, w = np.polynomial.legendre.leggauss(400)
for c, tau in ((1/3, 1e4), (0.6, 1e4), (0.8, 1e5), (0.9, 1e6), (0.95, 1e7)):
    nu = 0.0 if c < 0.34 else 200/tau
    D = Drive(1, 1.5, m0, L, tau, c, 0.0, nu); lo = np.inf; rec = 0
    for u in np.linspace(-0.25, 1.25, 301)*tau:
        U = Jet(np.full(q.size, u)); n = [Jet(np.sqrt(1-q*q)), Jet(0*q), Jet(q)]
        F = D.flux(U, n).v; m, m1, lam, *_ = [x.v[0] if isinstance(x, Jet) else x for x in D.history(U)]
        lo = min(lo, F.min()*tau/m); a = c*lam
        if a*tau > 1e-3: rec = max(rec, abs((w*F*q).sum()/2+m*a)/(m*a))      # recoil: mean(F n) = -m a
    mf = D.history(Jet(np.array([1.3*tau])))[0].v[0]/m0
    good = lo > -1e-9 and mf < np.exp(-L) and rec < 0.02; bad += not good; best.append(mf)
    print(f"focus {c:.2f}: mass left {mf:.4f}  (rule exp(-L/c) = {np.exp(-L/c):.4f}, ceiling exp(-L) = {np.exp(-L):.4f})  min flux*tau/m = {lo:.1e}  momentum balance error {rec:.1e} {'PASS' if good else 'FAIL'}")
bad += not all(np.diff(best) > 0)
print("mass left for start - cruise - stop:")
for v in (0.01, 0.1, 0.5):
    X = np.arctanh(v); print(f"  {v}c: ceiling {np.exp(-2*X):.3f}, plain dipole exhaust {np.exp(-6*X):.3f}")
print('PASS' if not bad else 'FAIL'); sys.exit(int(bad))
