"""Integrals for N=3, n=3, collinear poles z=-1,0,1 (NUMERICAL quadrature of rigorous formulas).
 I0 = int_{R^3} V phi^2,  F = int V phi  (should equal (N-2) omega_N / mu0 = 4 pi * 9)
 Upper bound (Theorem 6): mu*(B_R) <= mu0 * X_R / (X_R - m_R Y_R),
   m_R = max_{|x|=R} phi, X_R = int V phi (phi-m_R)^+, Y_R = int V (phi-m_R)^+.
 Usage: python -I integrals.py
"""
import numpy as np
from scipy import integrate
P = [-1.0, 0.0, 1.0]; mu0 = 1/9
def V(r, z):
    d2 = [r*r+(z-p)**2 for p in P]; s = 0.0
    for i in range(3):
        for j in range(i+1, 3):
            s += (P[i]-P[j])**2/(d2[i]*d2[j])
    return s
def phi(r, z):
    s = 1.0
    for p in P: s *= (r*r+(z-p)**2)**(-1/6)
    return s
def chi(s):  # smooth-ish cutoff: 1 for s<0.2, 0 for s>0.45
    if s <= 0.2: return 1.0
    if s >= 0.45: return 0.0
    t = (s-0.2)/0.25; return np.cos(0.5*np.pi*t)**2
def total(f, Rcut=np.inf):
    """2*pi * int f(rho,z) rho drho dz over half-plane (restricted to |x|<Rcut)."""
    tot = 0.0
    for p in P:  # pole pieces, s = sigma^3
        g = lambda th, sg: (lambda s: f(s*np.sin(th), p+s*np.cos(th))*chi(s)*s*np.sin(th)*s*3*sg*sg)(sg**3)
        tot += integrate.dblquad(g, 0, 0.45**(1/3), 0, np.pi, epsabs=1e-11, epsrel=1e-9)[0]
    # outer piece in polar coords about origin; r = t/(1-t) on (0,1) if Rcut infinite
    def h(th, r):
        rho, z = r*np.sin(th), r*np.cos(th)
        w = 1.0 - sum(chi(np.hypot(rho, z-p)) for p in P)
        return f(rho, z)*w*rho*r if w > 0 else 0.0
    if np.isinf(Rcut):
        hh = lambda th, t: h(th, t/(1-t))/(1-t)**2
        for a, b in [(0, 0.5), (0.5, 0.9), (0.9, 1.0)]:
            tot += integrate.dblquad(hh, a, b, 0, np.pi, epsabs=1e-12, epsrel=1e-9)[0]
    else:
        for a, b in [(0, 0.8), (0.8, 1.2), (1.2, 1.5), (1.5, Rcut)]:
            tot += integrate.dblquad(h, a, b, 0, np.pi, epsabs=1e-12, epsrel=1e-9)[0]
    return 2*np.pi*tot
if __name__ == '__main__':
    I0 = total(lambda r, z: V(r, z)*phi(r, z)**2)
    F = total(lambda r, z: V(r, z)*phi(r, z))
    print(f"int V phi^2 = {I0:.8f}")
    print(f"int V phi   = {F:.8f}   (expected 4*pi/mu0 = {4*np.pi/mu0:.8f})")
    print(f"predicted constant c = (N-2) omega_N / int V phi^2 = 4 pi / I0 = {4*np.pi/I0:.6f}")
    for R in [5, 10, 20, 40, 80]:
        th = np.linspace(0, np.pi, 20001); m = max(phi(R*np.sin(t), R*np.cos(t)) for t in th)
        X = total(lambda r, z: V(r, z)*phi(r, z)*max(phi(r, z)-m, 0.0), Rcut=R)
        Y = total(lambda r, z: V(r, z)*max(phi(r, z)-m, 0.0), Rcut=R)
        ub = mu0*X/(X-m*Y)
        print(f"R={R}: m_R={m:.6e} X={X:.6f} Y={Y:.6f}  upper bound mu*(B_R) <= {ub:.6f}  gap_ub={ub-mu0:.6e}  R*gap_ub={R*(ub-mu0):.5f}")
    # attainment check in R^3: int|grad phi|^2 should equal mu0 * int V phi^2
    def g2(r, z):
        ex = sum(r/(r*r+(z-p)**2) for p in P); ez = sum((z-p)/(r*r+(z-p)**2) for p in P)
        return phi(r, z)**2*(1/3)**2*(ex*ex+ez*ez)
    G = total(g2)
    print(f"int |grad phi|^2 = {G:.8f}  vs mu0*int V phi^2 = {mu0*I0:.8f}")
