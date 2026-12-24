"""Theorem 3 (Newtonian part): no mass distribution outside a ball gives a uniform pull above GM/(3R^2)."""
import numpy as np, sys
from scipy.optimize import linprog
bad = 0
# axisymmetric rings at (r, q): maximise the field at the centre with all l=2..Lm interior multipoles zero, total mass 1, R=1
q, _ = np.polynomial.legendre.leggauss(240); rad = np.concatenate([np.linspace(1, 1.5, 11), [2, 3, 5]])
Q, Rr = np.meshgrid(q, rad); Q = Q.ravel(); Rr = Rr.ravel()
vals = {}
for Lm in (2, 4, 8, 16, 32, 64):
    P = [np.polynomial.legendre.legval(Q, [0]*l+[1]) for l in range(Lm+1)]
    A = np.array([P[l]/Rr**(l+1) for l in range(2, Lm+1)]+[np.ones_like(Q)]); b = np.zeros(Lm); b[-1] = 1
    s = linprog(-Q/Rr**2, A_eq=A, b_eq=b, bounds=(0, None), method='highs')
    print(f"tides cancelled up to l={Lm}: best g R^2/(G M) = {-s.fun:.5f}")
    bad += -s.fun < 1/3-1e-6; vals[Lm] = -s.fun
lim = vals[64]-(vals[32]-vals[64])/((vals[16]-vals[32])/(vals[32]-vals[64])-1)       # Aitken extrapolation
bad += abs(lim-1/3) > 1e-3; print(f'extrapolated limit {lim:.5f}, theorem 0.33333')
# identity used in the proof
rng = np.random.default_rng(0); x = rng.normal(size=(1000, 3)); x /= np.linalg.norm(x, axis=1)[:, None]
y = rng.normal(size=(1000, 3)); y *= (rng.uniform(1.01, 5, 1000)/np.linalg.norm(y, axis=1))[:, None]
d = np.linalg.norm(x-y, axis=1); W = 1/d; xg = -(x*(x-y)).sum(1)/d**3
e = np.abs(W+2*xg-((y*y).sum(1)-1)/d**3).max(); bad += e > 1e-9; print('identity error', e)
G, c, g0 = 6.6743e-11, 2.99792458e8, 9.80665
for R in (3, 10, 100):
    M = 3*g0*R*R/G; print(f"1 g, cabin radius {R} m: wall mass >= {M:.3g} kg, {3*g0/(4*np.pi*G):.3g} kg per m^2 of cabin wall, rocky body of that mass has radius {(3*M/(4*np.pi*2700))**(1/3):.0f} m")
print('PASS' if not bad else 'FAIL'); sys.exit(int(bad))
