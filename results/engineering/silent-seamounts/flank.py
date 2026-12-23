"""The family of flanks from the proof (sections 4 and 5 of PROOF.md), and the seabed they give.

vt = label along a chain of characteristics, h = depth of the flat top (h = 1 in the programs), kap = (H/h - 1)/2.
zeta(vt): 0 for vt <= 0, vt - 4h + e for vt >= 4h, with W[zeta] = const.  rho = -kap*zeta + delta.
"""
import numpy as np
from scipy.interpolate import CubicSpline

E0 = 2 / (np.e - 1)                               # e_0/h


def S(u):                                         # smooth step, 0 for u<=0, 1 for u>=1
    u = np.clip(np.asarray(u, float), 0, 1); g = lambda v: np.where(v > 0, np.exp(-1 / np.maximum(v, 1e-300)), 0.)
    return g(u) / (g(u) + g(1 - u))


def Z(t):                                         # explicit profile, starts at 0, slope 1 after 2h
    u = np.clip(t, 0, 2); return np.where(t < 2, (u + E0) * np.log1p(u / E0) - u, t - 2 + E0)


def cumint(y, dx):                                # cumulative integral on a uniform grid, spline accuracy
    x = np.arange(len(y)) * dx; return CubicSpline(x, y).antiderivative()(x)


class Family:
    """zeta on a grid with M points per cell 2h (h = 1), kink of the explicit profile smoothed over [a, a+eta]"""

    def __init__(self, a=.5, eta=1.4, M=2000):
        th = np.linspace(0, 2, M + 1); dx = 2 / M; e = 2 - a + E0; L = th + e - E0; self.M, self.dx, self.a = M, dx, a
        z = Z(th - a) * S((th - a) / eta); b = S((th - a) / (eta / 2)) * S((a + eta - th) / (eta / 2)); y0 = float(Z(2 - a)); u2 = 2 + e - y0
        u = lambda t: th + e - z - t * b; f = lambda t: y0 / e + cumint(L / u(t) ** 2, dx)[-1] - e / u2
        t0, t1 = 0., .05; f0, f1 = f(t0), f(t1)
        for _ in range(30):
            if abs(f1) < 1e-15 or f1 == f0: break
            t0, t1, f0 = t1, t1 - f1 * (t1 - t0) / (f1 - f0), f1; f1 = f(t1)
        self.t = t1; U = u(t1); R = U * (y0 / e + cumint(L / U ** 2, dx)); z0 = th + e - U
        k = np.arange(-4 * M, 8 * M + 1); self.vt = k * dx; v = self.vt; self.e = e       # grid from -8h to 16h
        self.zeta = np.where(v <= 0, 0., v - 4 + e); c = (v >= 0) & (v <= 2); self.zeta[c] = z0; c = (v >= 2) & (v <= 4); self.zeta[c] = R
        self.dz = CubicSpline(v, self.zeta).derivative()(v)

    def shift(self, y, j, left=0.):               # y(vt + 2h j), linear continuation at the ends
        n = j * self.M; out = np.empty_like(y); N = len(y)
        if n == 0: return y.copy()
        if n > 0: out[:N - n] = y[n:]; out[N - n:] = y[-1] + (y[-1] - y[-2]) * np.arange(1, n + 1)
        else: out[-n:] = y[:n]; out[:-n] = y[0] + (y[0] - y[1]) * np.arange(-n, 0, -1)
        return out

    def W(self, rho):                             # sum over the chain of (rho_j + rho_{j+1}) (rho_{j+1} - rho_j)'
        d = CubicSpline(self.vt, rho).derivative()(self.vt); g = (rho + self.shift(rho, 1)) * (self.shift(d, 1) - d); M = self.M
        i0 = 2 * M; return sum(g[i0 + j * M:i0 + (j + 1) * M + 1] for j in range(0, 5))      # vt from -4h to 6h

    def right_inverse(self, f, kap):              # delta with (derivative of W at -kap*zeta) delta = f - const, f a function of vt with period 2h
        v = self.vt; mu = kap * (self.shift(self.zeta, 1) - self.shift(self.zeta, -1)); mt = S(v / 2) * S((4 - v) / 2); c = (v >= 0) & (v <= 4)
        m = np.where(c & (mt > 0), mt / np.where(c, mu, 1.) ** 2, 0.); f = f(v); fm = cumint(f * m, self.dx); mm = cumint(m, self.dx); y = fm - fm[-1] / mm[-1] * mm
        return np.where(c, mu * y, 0.)

    def bed(self, rho):                           # straight-ridge seabed of rho: x(vt), depth(vt)
        s = self.vt - 2 * rho; s1 = self.shift(s, 1); return (s + s1) / 2, (s1 - s) / 2
