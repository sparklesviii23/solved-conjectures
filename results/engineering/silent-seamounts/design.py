"""Newton construction of a silent flat-topped seamount at a finite radius, in the coordinates of the proof.

Unknowns: Fourier coefficients of f (delta = right inverse of f) and of a small lift of the seabed.  Conditions: vertical modes 1..nm of
the pressure and of its radial derivative vanish beyond the flank, for both circular tides s = +1 and s = -1."""
import numpy as np
from scipy.interpolate import CubicSpline
from flank import Family, S
from march import march, modes


class Mountain:
    """flat top at depth 1 out to about r = R - 1, sea floor at depth H; R = radius of the point vt = 0"""

    def __init__(self, R, H, F, nm=12, n=32, a=.5, eta=1.4, per=620):
        self.R, self.H, self.F, self.nm, self.n = R, H, F, nm, n; self.fam = Family(a, eta); self.kap = (H - 1) / 2
        self.x0 = -1.; self.x1 = self.fam.bed(-self.kap * self.fam.zeta)[0][np.searchsorted(self.fam.vt, 4.)] + .02
        self.steps = int(per * (self.x1 - self.x0)); v = self.fam.vt; self.win = S((v + 1.5) / 2) * S((2.5 - v) / 2); self.sel = (v > -3.2) & (v < 5.5)

    def curve(self, c):                           # seabed as (x, depth) with parameter vt
        fam, nm = self.fam, self.nm; k = np.arange(1, nm + 1) * np.pi; a, b, al, be = c.reshape(4, nm); v = fam.vt
        rho = -self.kap * fam.zeta
        if a.any() or b.any(): rho = rho + fam.right_inverse(lambda v: np.cos(np.outer(v, k)) @ a + np.sin(np.outer(v, k)) @ b, self.kap)
        x, d = fam.bed(rho); return x[self.sel], (d - self.win * (np.cos(np.outer(v, k)) @ al + np.sin(np.outer(v, k)) @ be))[self.sel]

    def table(self, cs, steps):
        r = np.linspace(self.x0, self.x1, 2 * steps + 1); sp = [CubicSpline(*self.curve(c)) for c in np.atleast_2d(cs)]
        d = np.stack([q(r) for q in sp], 1); g = np.stack([q(r, 1) for q in sp], 1)
        return d, g

    def residual(self, cs, n=None, steps=None, nm=None):
        steps = steps or self.steps; nm = nm or self.nm; d, g = self.table(cs, steps); m = d.shape[1]; H = self.H
        P, A, B, z = march((np.hstack([d, d]), np.hstack([g, g])), self.R + self.x0, self.R + self.x1, np.r_[np.ones(m), -np.ones(m)], self.F, n or self.n, steps)
        a, da = modes(P, A, z, nm); r = self.R + self.x1; c1 = (a[:, 0] / r + da[:, 0]) / 2; c2 = r * r * (a[:, 0] / r - da[:, 0]) / 2
        q = np.hstack([a[:, 1:], da[:, 1:] / (np.arange(1, nm + 1) * np.pi / H)]) / (c1 * H)[:, None]
        return np.hstack([q[:m], q[m:]]), c1, c2      # wave amplitude relative to (uniform tide gradient) * H

    def solve(self, c=None, it=8, tol=1e-12, verbose=True):
        N = 4 * self.nm; c = np.zeros(N) if c is None else c.copy()
        for k in range(it):
            h = 1e-6; Q = self.residual(np.vstack([c, c + h * np.eye(N)]))[0]; r0 = Q[0]; Jm = (Q[1:] - r0).T / h; x, d = self.curve(c); sl = np.gradient(d, x)
            if verbose: print('  it %d residual %.2e slope %.4f..%.3f depth %.4f..%.4f max|c| %.3f cond %.1e' % (k, abs(r0).max(), sl.min(), sl.max(), d.min(), d.max(), abs(c).max(), np.linalg.cond(Jm)), flush=True)
            if abs(r0).max() < tol or not np.isfinite(r0).all(): break
            c = c - np.linalg.solve(Jm, r0)
        return c, abs(r0).max()

    def refine(self, c, n=60, per=2100, it=4, verbose=True):
        """repeat the Newton step with the Jacobian of the coarse grid and the residual of a fine grid"""
        N = 4 * self.nm; h = 1e-6; Q = self.residual(np.vstack([c, c + h * np.eye(N)]))[0]; Ji = np.linalg.inv((Q[1:] - Q[0]).T / h); st = int(per * (self.x1 - self.x0)); c = c.copy()
        for k in range(it):
            r = self.residual(c, n=n, steps=st)[0][0]
            if verbose: print('  fine grid n=%d: residual %.2e' % (n, abs(r).max()), flush=True)
            if abs(r).max() < 1e-12: break
            c = c - Ji @ r
        return c
