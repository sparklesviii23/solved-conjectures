"""Rayleigh friction r_u = r_b = eps*w in the equations, Theorem 6 of PROOF-GENERAL.md: python check_friction.py CASE  (seabed table CASE, h = 1, constant N)
Even Legendre polynomials in depth and cubic splines in r (a third, separately written solver).  Exact conditions on both sides: modes outside decay or radiate."""
import sys, numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import splu
from scipy.interpolate import BSpline, CubicSpline
from scipy.special import jv, jvp, hankel1, h1vp
case = int(sys.argv[1]); R, H, F = ((5, 3, .5), (2, 1.6, .5), (5, 1.6, .9), (40, 1.6, .5), (1.2, 3, .5))[case]; N2 = (1e-3 / 1.40519e-4) ** 2; nel, nm = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (200, 26)
t = np.loadtxt('seabed_%d.csv' % case, delimiter=',', skiprows=1); r0, r1 = t[0, 0], t[-1, 0]; beds = {'silent': CubicSpline(t[:, 0], t[:, 1]), 'plain': CubicSpline(t[:, 0], t[:, 3])}
kn = np.r_[[r0] * 3, np.linspace(r0, r1, nel + 1), [r1] * 3]; nb = nel + 3; gx, gw = np.polynomial.legendre.leggauss(6); e = np.linspace(r0, r1, nel + 1); r = (e[:-1, None] + (gx + 1) / 2 * np.diff(e)[:, None]).ravel(); w = (gw / 2 * np.diff(e)[:, None]).ravel()
B0 = BSpline.design_matrix(r, kn, 3).tocsr(); dB = sp.csr_matrix(BSpline(kn, np.eye(nb), 3)(r, 1))
y, wy = np.polynomial.legendre.leggauss(3 * nm); y = (y + 1) / 2; wy = wy / 2; n = np.arange(nm); leg = [np.polynomial.legendre.Legendre.basis(2 * j) for j in n]; C = np.array([p(y) for p in leg]); dC = np.array([p.deriv()(y) for p in leg]); I = lambda a, b, g=1.: (a * wy * g) @ b.T
nr = np.r_[1, np.full(nm - 1, .5)]; PI = I(np.cos(np.pi * np.outer(n, y)), C) / nr[:, None]          # projection of the polynomials on the vertical modes
cc, dd, ycd, yydd = I(C, C), I(dC, dC), I(C, dC, y), I(dC, dC, y * y)


def solve(bed, s, eps, F=F):
    wu = 1 + 1j * eps; f = F; A = wu / (N2 - wu * wu) * (N2 - 1) / (1 - f * f) * (1 - f * f); B = wu / (wu * wu - f * f) * (1 - f * f); Cc = s * f / (wu * wu - f * f) * (1 - f * f)
    d, dp = bed(r), bed(r, 1); g = dp / d; D = lambda v: sp.diags(w * r * d * v); K = lambda L, v, Q, M: sp.kron(L.T @ D(v) @ Q, M)       # test functions on the left
    # P_r = a' c - y g a c_y,  P_t = -a c_y/d ; form  A P_t Q_t - B (P_r Q_r + P Q/r^2) + C (P Q_r + P_r Q)/r
    M = K(B0, A / d ** 2, B0, dd) - B * (K(dB, 1 + 0 * r, dB, cc) - K(dB, g, B0, ycd) - K(B0, g, dB, ycd.T) + K(B0, g * g, B0, yydd) + K(B0, 1 / r ** 2, B0, cc)) + Cc * (K(dB, 1 / r, B0, cc) + K(B0, 1 / r, dB, cc) - K(B0, g / r, B0, ycd + ycd.T))
    kap = np.sqrt(A / B + 0j); rhs = np.zeros(nb * nm, complex)
    ko, ki = np.pi * n[1:] / H * kap, np.pi * n[1:] / float(bed(r0)) * kap
    end = H * r1 * nr * np.r_[B * -1 / r1 - Cc / r1, B * ko * h1vp(1, ko * r1) / hankel1(1, ko * r1) - Cc / r1]; top = -float(bed(r0)) * r0 * nr * np.r_[B / r0 - Cc / r0, B * ki * jvp(1, ki * r0) / jv(1, ki * r0) - Cc / r0]
    rhs[-nm:] = -H * r1 * B * 2 * PI[0]; e0 = lambda k: sp.csr_matrix(([1.], ([k], [k])), (nb, nb)); M = M + sp.kron(e0(nb - 1), PI.T @ (end[:, None] * PI)) + sp.kron(e0(0), PI.T @ (top[:, None] * PI))
    a = splu(M.tocsc()).solve(rhs).reshape(nb, nm); return (PI @ a[-1])[1:nm - 4]          # wave amplitudes at the foot, unit tide


EPS = (0, 1e-4, 1e-3, 1e-2); T = {}
for name, bed in beds.items():
    for s in (1, -1): T[name, s] = [solve(bed, s, x)[:10] for x in EPS]
for s in (1, -1):         # modes 1-10; the change caused by friction is measured against the frictionless solution on the same grid
    a, b = T['silent', s], T['plain', s]; nb0 = np.linalg.norm(b[0]); inc = [np.linalg.norm(x - a[0]) / nb0 / y for x, y in zip(a[1:], EPS[1:])]; ok = np.linalg.norm(a[0]) < 2e-3 * nb0 and abs(inc[0] / inc[1] - 1) < .15
    print('%s s=%+d: wave amplitude silent/plain without friction %.1e (grid error); extra amplitude divided by r/w for r/w = 1e-4, 1e-3, 1e-2: %.3f %.3f %.3f; so r/w = 1e-3 gives %.1e of the plain amplitude' % ('PASS' if ok else 'FAIL', s, np.linalg.norm(a[0]) / nb0, *inc, inc[1] * 1e-3), flush=True)
