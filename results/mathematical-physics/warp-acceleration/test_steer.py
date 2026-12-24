"""Theorem 4: the passenger steers in real time. Two flights with the same commands up to u0 and different
commands afterwards agree exactly outside the light cone of the passenger at u0; the cone is {u = u0}."""
import numpy as np, sys
from jets import *
from drive import Drive, STEP, ufun
class Commanded(Drive):
    """Dipole exhaust. commands = list of (start, length, rapidity, thrust direction)."""
    def __init__(s, R0, R1, m0, commands):
        super().__init__(R0, R1, m0, 1.0, 1.0); s.cmd = commands
    def history(s, u):
        z = 0*u; l0 = z; l1 = z; l2 = z; a = [z, z, z]; d = [z, z, z]
        for t0, T, L, e in s.cmd:
            S = [ufun(u, STEP, t0, t0+T, k) for k in range(3)]; l0 = l0+L*S[0]; l1 = l1+L*S[1]; l2 = l2+L*S[2]
            on = ((u.v >= t0) & (u.v <= t0+T)).astype(float)
            a = [a[i]+Jet(on*e[i]) for i in range(3)]
        m = s.m0*exp(-3*l0); return m, -3*m*l1, 3*l1, 3*l2, a, d
rng = np.random.default_rng(3); T = 2e4; u0 = 1.5*T; ex = np.array([1., 0, 0]); ez = np.array([0, 0, 1.]); eo = np.array([0.6, -0.8, 0])
A = Commanded(1, 1.5, 0.3, [(0, T, 0.4, ez)])
B = Commanded(1, 1.5, 0.3, [(0, T, 0.4, ez), (u0, T, 0.3, ex)])
C = Commanded(1, 1.5, 0.3, [(0, T, 0.4, ez), (u0, T, 0.5, eo)])
N = 6000; bad = 0
r = np.exp(rng.uniform(np.log(0.05), np.log(50), N)); v = rng.normal(size=(3, N)); v /= np.linalg.norm(v, axis=0)
def G(D, u):
    X = variables(np.vstack([u, r*v])); return einstein(D.metric(X))
for name, lo, hi in (('before the decision reaches the point (u<u0)', -0.2*T, u0), ('after (u>u0)', u0+0.1*T, u0+0.9*T)):
    u = rng.uniform(lo, hi, N); out = [G(D, u) for D in (A, B, C)]
    d = max(np.abs(out[0][0]-o[0]).max() for o in out[1:]); same = lo < 0
    good = (d == 0) if same else (d > 1e-7); bad += not good
    print(f"{name}: largest metric difference between flights {d:.2e} {'PASS' if good else 'FAIL'}")
    for D, (g, E), nm in zip((A, B, C), out, 'ABC'):
        gi = np.linalg.inv(g); null = np.abs(gi[:, 0, 0]).max(); w = (r > 1) & (r < 1.5)
        rho, p, ok = energy_margins(g[w], E[w]/(8*np.pi)); m = D.history(Jet(u[w]))[0].v; base = m*3/(4*np.pi*(1.5**3-1))
        dec = ((rho-np.abs(p).max(1))/base).min(); good = null < 1e-10 and ok.all() and dec > 0; bad += not good
        print(f"   flight {nm}: light cones u=const null to {null:.0e}, wall DEC margin {dec:.3f} {'PASS' if good else 'FAIL'}")
print('PASS' if not bad else 'FAIL'); sys.exit(int(bad))
