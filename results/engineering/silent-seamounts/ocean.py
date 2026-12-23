"""Several tidal frequencies and a stratification N(z) that changes with depth.

Lengths in km.  For the frequency w:  t = int_0^z c dz,  c(z) = sqrt((N^2 - w^2)/(w^2 - f^2)),  P_tt - g(t) P_t = P_rr + P_r/r - P/r^2,  g = d(ln c)/dt.
The seabed is one curve z = -d(r) for all frequencies and both circular tides s = +1, -1.  Fields are marched outward in r as in march.py."""
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline, BSpline
from scipy.special import jv, jvp, hankel1, hankel2, h1vp, h2vp
from march import cheb, clencurt


class Wave:
    def __init__(self, N, f, w, D):
        """N(z) in 1/s for z in km (z <= 0), sea floor at depth D km"""
        z = np.linspace(0, -1.25 * D, 5001); c = np.sqrt((N(z) ** 2 - w ** 2) / (w ** 2 - f ** 2)); T = cumulative_simpson(c, x=-z, initial=0)     # T = scaled depth > 0
        self.F, self.w = f / w, w; self.T = CubicSpline(-z, T); g = np.gradient(np.log(c), T, edge_order=2) * -1.; self.g = CubicSpline(T, g); self.H = float(self.T(D)); self.lc = CubicSpline(T, np.log(c))
        self.flat = {}

    def eig(self, n, nm, depth=None):
        """vertical modes over flat ground (default: the sea floor) on n+1 nodes: wavenumbers k_1..k_nm, projection matrix (mode 0 first)"""
        H = self.H if depth is None else float(self.T(depth)); key = (n, nm, round(H, 9))
        if key not in self.flat:
            q = 160; D, y = cheb(q); D = D / H; w = clencurt(q) * H; ic = np.exp(-self.lc(y * H)); K = D.T @ np.diag(w * ic) @ D; M = w * ic; V = K / np.sqrt(np.outer(M, M))
            e, U = np.linalg.eigh((V + V.T) / 2); U = U[:, :nm + 1] / np.sqrt(M)[:, None]; U *= np.sign(U[-1]); U = U / U[-1]; k = np.sqrt(np.maximum(e[:nm + 1], 0)); U[:, 0] = 1
            z = cheb(n)[1]; c = lambda v, m: np.cos(np.outer(np.arange(m + 1), np.arccos(np.clip(2 * v - 1, -1, 1))))
            toq, ton = np.linalg.solve(c(z, n), c(y, n)), np.linalg.solve(c(y, q), c(z, q))        # interpolation: marching nodes -> fine nodes and back
            nrm = (U ** 2 * M[:, None]).sum(0); self.flat[key] = k[1:], ((U * M[:, None]).T @ toq.T) / nrm[:, None], U.T @ ton, -(D @ U).T @ ton, nrm      # last three: shapes, their t-derivative, norms (dz)
        return self.flat[key][:2]

    def shapes(self, n, nm, depth=None):
        self.eig(n, nm, depth); H = self.H if depth is None else float(self.T(depth)); return self.flat[n, nm, round(H, 9)][2:]


def march(W, dep, slo, r0, r1, s, n, steps, record=None, init=None):
    """dep, slo: physical depth and slope, (2 steps + 1, batch) arrays; result P, P_r, P_t at r1"""
    D, z = cheb(n); D = D.T; T = W.T(dep); dT = W.T(dep, 1) * slo; m = dep.shape[1]; sF = np.broadcast_to(s, (m,)) * W.F; hr = (r1 - r0) / steps
    P = np.full((m, n + 1), r0); A = np.ones((m, n + 1)); B = np.zeros((m, n + 1))
    if init is not None: P, A, B = (np.array(u, float) for u in init)

    def fix(r, P, A, B, dd):
        A[:, -1] -= B[:, -1]; B[:, -1] = 0; g = A[:, 0] + B[:, 0]; A[:, 0] = (g + sF * P[:, 0] / r * dd) / (1 + dd); B[:, 0] = g - A[:, 0]

    def rhs(i, P, A, B):
        r = r0 + i * hr / 2; fix(r, P, A, B, dT[i]); d = T[i][:, None]; c = -dT[i][:, None] * z; At, Bt = -(A @ D) / d, -(B @ D) / d
        return A + c * B, Bt - W.g(d * z) * B - A / r + P / r ** 2 + c * At, At + c * Bt

    for i in range(0, 2 * steps, 2):
        if record is not None and i % record[0] == 0: record[1].append((r0 + i * hr / 2, dep[i].copy(), P.copy(), A.copy(), B.copy()))
        k1 = rhs(i, P.copy(), A.copy(), B.copy()); k2 = rhs(i + 1, *(u + hr / 2 * k for u, k in zip((P, A, B), k1))); k3 = rhs(i + 1, *(u + hr / 2 * k for u, k in zip((P, A, B), k2))); k4 = rhs(i + 2, *(u + hr * k for u, k in zip((P, A, B), k3)))
        P, A, B = (u + hr / 6 * (a + 2 * b + 2 * c + e) for u, a, b, c, e in zip((P, A, B), k1, k2, k3, k4))
    fix(r1, P, A, B, dT[-1]); return P, A, B


class Flank:
    """one seabed for several waves: depth = plain(r) + sum c_j B_j(r)"""
    def __init__(self, waves, r0, r1, top, floor, nb, nm, n, cfl=.55):
        self.waves, self.r0, self.r1, self.top, self.floor, self.nb, self.nm, self.n = waves, r0, r1, top, floor, nb, nm, n
        kn = np.linspace(r0, r1, nb + 6); self.B = [BSpline.basis_element(kn[j:j + 7], extrapolate=False) for j in range(nb)]; self.cfl = cfl
        self.S = lambda u: u ** 4 * (35 - 84 * u + 70 * u ** 2 - 20 * u ** 3); self.dS = lambda u: 140 * u ** 3 * (1 - u) ** 3

    def table(self, cs, steps):
        r = np.linspace(self.r0, self.r1, 2 * steps + 1); u = (r - self.r0) / (self.r1 - self.r0); base = self.top + (self.floor - self.top) * self.S(u); M = np.nan_to_num(np.stack([b(r) for b in self.B], 1)); d = base[:, None] + M @ np.atleast_2d(cs).T
        dM = np.nan_to_num(np.stack([b.derivative()(r) if hasattr(b, 'derivative') else 0 * r for b in self.B], 1)); g = ((self.floor - self.top) / (self.r1 - self.r0) * self.dS(u))[:, None] + dM @ np.atleast_2d(cs).T; return d, g

    def residual(self, cs, n=None, nm=None, pick=None):
        n = n or self.n; nm = nm or self.nm; cs = np.atleast_2d(cs); out = []; m = len(cs)
        for W in self.waves:
            st = int(self.cfl * n * n * (self.r1 - self.r0) / float(W.T(self.top))); d, g = self.table(cs, st); P, A, B = march(W, np.hstack([d, d]), np.hstack([g, g]), self.r0, self.r1, np.r_[np.ones(m), -np.ones(m)], n, st)
            k, Q = W.eig(n, nm); a, da = P @ Q.T, A @ Q.T; c1 = (a[:, 0] / self.r1 + da[:, 0]) / 2; q = np.hstack([a[:, 1:], da[:, 1:] / k]) / (c1 * W.H)[:, None]; out += [q[:m], q[m:]]
        return np.hstack(out)

    def solve(self, c=None, it=12, tol=1e-9, smooth=3, verbose=True, lam=0.):
        nb = self.nb; c = np.zeros(nb) if c is None else c.copy(); L = np.eye(nb)
        for _ in range(smooth): L = np.diff(np.vstack([0 * L[:1], L, 0 * L[:1]]), axis=0)
        G = np.linalg.cholesky(np.linalg.inv(L.T @ L + 1e-6 * np.eye(nb)))          # c = G y: small |y| means smooth c
        for i in range(it):
            h = 1e-5; Q = self.residual(np.vstack([c, c + h * np.eye(nb)])); J = (Q[1:] - Q[0]).T / h @ G; r0 = Q[0]; y = np.linalg.solve(G, c)
            U, sv, Vt = np.linalg.svd(J, full_matrices=False); keep = sv > 1e-7 * sv[0]; t = J @ y if i < 3 else 0; yn = Vt.T[:, keep] @ ((U.T[keep] @ (t - r0)) / sv[keep]); step = G @ yn - (c if i < 3 else 0)      # first smooth c, later smallest change
            d, g = self.table(c, 2000); sl = max(float((abs(W.T(d, 1) * g)).max()) for W in self.waves)
            if verbose: print('  it %d residual %.2e steepness %.2f depth %.3f..%.3f rank %d/%d' % (i, abs(r0).max(), sl, d.min(), d.max(), keep.sum(), len(sv)), flush=True)
            if abs(r0).max() < tol or not np.isfinite(r0).all(): break
            c = c + min(1, .5 / abs(step).max()) * step
        return c, abs(r0).max()


def outgoing(W, dep, slo, r0, r1, top, n, nin=8, nm=20):
    """True radiating solution: uniform tide at infinity, regular field over the flat top, outgoing waves only outside.
    Returns for s = +1, -1: outgoing amplitudes, power per mode (unit tide gradient), largest amplitude of the inner standing waves."""
    st = (len(dep) - 1) // 2; ki = W.eig(n, nin, top)[0]; U, dU, _ = W.shapes(n, nin, top); sc = 1 / np.maximum(np.abs(jv(1, ki * r0)), .1); m = nin + 1
    P0 = np.vstack([np.full((1, n + 1), r0), (sc * jv(1, ki * r0))[:, None] * U[1:]]); A0 = np.vstack([np.ones((1, n + 1)), (sc * ki * jvp(1, ki * r0))[:, None] * U[1:]]); B0 = np.vstack([np.zeros((1, n + 1)), (sc * jv(1, ki * r0))[:, None] * dU[1:]]); two = lambda u: np.vstack([u, u])
    P, A, B = march(W, np.repeat(dep[:, None], 2 * m, 1), np.repeat(slo[:, None], 2 * m, 1), r0, r1, np.r_[np.ones(m), -np.ones(m)], n, st, init=(two(P0), two(A0), two(B0)))
    K, Q = W.eig(n, nm); a, da = P @ Q.T, A @ Q.T; res = []; det = hankel1(1, K * r1) * K * h2vp(1, K * r1) - hankel2(1, K * r1) * K * h1vp(1, K * r1); nrm = W.shapes(n, nm)[2][1:]
    for i in (0, m):
        aa, dd = a[i:i + m], da[i:i + m]; out = (aa[:, 1:] * K * h2vp(1, K * r1) - dd[:, 1:] * hankel2(1, K * r1)) / det; inc = (dd[:, 1:] * hankel1(1, K * r1) - aa[:, 1:] * K * h1vp(1, K * r1)) / det
        q = np.linalg.solve(inc[1:, :nin].T, -inc[0, :nin]); c = np.r_[1, q]; c1 = ((aa[:, 0] / r1 + dd[:, 0]) / 2) @ c; amp = (c @ out) / c1; res.append((amp, np.abs(amp) ** 2 * nrm, np.abs(q / c1).max()))
    return res
