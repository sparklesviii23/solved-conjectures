"""Theorem 1 and 2, direct check of the explicit metric: Einstein tensor by exact differentiation."""
import numpy as np, sys
from jets import *
from drive import Drive
rng = np.random.default_rng(1)
def run(D, N=3000):
    R0, R1, tau, out = D.R0, D.R1, D.tau, {}
    for name, lo, hi in (('cavity', 0.02*R0, R0*(1-1e-9)), ('wall', R0*(1+1e-9), R1*(1-1e-9)), ('exterior', R1*(1+1e-9), 40*R1)):
        rr = np.exp(rng.uniform(np.log(lo), np.log(hi), N)); v = rng.normal(size=(3, N)); v /= np.linalg.norm(v, axis=0)
        uu = rng.uniform(-0.25*tau, 1.25*tau, N)
        if name == 'wall': rr[:300] = lo; rr[300:600] = hi
        X = variables(np.vstack([uu, rr*v])); g, G = einstein(D.metric(X)); out[name] = (uu, rr, v, g, G/(8*np.pi), X)
    cav = np.abs(out['cavity'][4]).max()*8*np.pi*R0**2
    uu, rr, v, g, T, X = out['exterior']
    F = D.flux(Jet(uu), [Jet(v[i]) for i in range(3)]).v
    Tex = np.zeros_like(T); Tex[:, 0, 0] = F/(4*np.pi*rr**2)
    ext = np.abs(T-Tex).max()*8*np.pi*R1**2
    uu, rr, v, g, T, X = out['wall']; m = D.history(Jet(uu))[0].v
    rho, p, ok = energy_margins(g, T); base = m*3/(4*np.pi*(R1**3-R0**3))
    dec = ((rho-np.abs(p).max(1))/base).min(); sec = (np.minimum(rho+p.sum(1), (rho[:, None]+p).min(1))/base).min()
    mf = D.history(Jet(np.array([1.3*tau])))[0].v[0]/D.m0
    U = np.repeat(np.linspace(-0.25*tau, 1.25*tau, 1501), 41); q = np.tile(np.linspace(-1, 1, 41), 1501)
    th = rng.uniform(0, 2*np.pi, U.size); nn = [np.sqrt(1-q*q)*np.cos(th), np.sqrt(1-q*q)*np.sin(th), q]
    Fm = (D.flux(Jet(U), [Jet(z) for z in nn]).v/D.history(Jet(U))[0].v).min()*tau
    return cav, ext, Fm, ok.all(), dec, sec, mf
bad = 0
print("cabin radius 1 (constant), wall 1..1.5; thrust axis turns 90 degrees while the engine runs")
for x, L, tau, c, nu in ((0.6, 1, 1e4, 1/3, 0), (0.1, 1, 1e5, 1/3, 0), (0.6, 3, 3e6, 1/3, 0),
                         (0.6, 1, 1e4, 0.6, 0.02), (0.6, 1, 1e5, 0.9, 0.02), (0.6, 3, 1e6, 0.9, 0.02)):
    D = Drive(1.0, 1.5, x/2, L, tau, c, np.pi/2, nu); cav, ext, F, ok, dec, sec, mf = run(D)
    good = cav < 1e-8 and ext < 1e-8 and F > -1e-9 and ok and dec > 0 and sec > 0; bad += not good
    print(f"2m/R0={x} rapidity={L} tau={tau:.0e} focus={c:.2f}: cavity {cav:.0e}, exterior {ext:.0e}, min flux*tau/m {F:.1e}, "
          f"typeI {ok}, DEC {dec:.3f}, SEC {sec:.3f}, m_f/m_i={mf:.4f} (dipole {np.exp(-3*L):.4f}, limit {np.exp(-L):.4f}) {'PASS' if good else 'FAIL'}")
D = Drive(1.0, 1.5, 0.05, 1.0, 10.0, 1/3, np.pi/2); r = run(D)
good = (not r[3]) or r[4] < 0; bad += not good
print(f"control, burn far too fast: DEC margin {r[4]:.1f}, violated as expected {'PASS' if good else 'FAIL'}")
sys.exit(bad)
