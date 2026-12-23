"""Sub-Riemannian distances: Heisenberg (closed form) and left-invariant contact structures on
SO(3)~SU(2) (kappa>0) and SL(2,R) (kappa<0), isotropic metric, via geodesic shooting.

Lie algebra basis e1,e2,e3 with [e1,e2]=e3, [e2,e3]=s*e1, [e3,e1]=s*e2,
s=+1: so(3)=su(2); s=-1: sl(2,R).  Distribution span(e1,e2), e1,e2 orthonormal.
Normal extremal controls (both groups and Heisenberg): u(t)=(cos(phi+w t), sin(phi+w t)).
Endpoint in closed form: gamma(t) = exp(t(u0 + s w e3)) exp(-t s w e3)   [checked against ODE in test].
Rescaled exponential coordinates: xi=(x,y,z) <-> exp(eps x e1 + eps y e2 + eps^2 z e3).
"""
import numpy as np
from scipy.linalg import expm, logm
from scipy.optimize import brentq

# ---------------- Heisenberg -----------------


def heis_mul(p, q):
    return np.array([p[0] + q[0], p[1] + q[1], p[2] + q[2] + 0.5 * (p[0] * q[1] - p[1] * q[0])])


def heis_inv(p):
    return -np.asarray(p, float)


def _g(c):
    # z/r^2 as function of total turning angle c in (-2pi,2pi): (c - sin c)/(8 sin^2(c/2))
    if abs(c) < 1e-6:
        return c / 12.0
    return (c - np.sin(c)) / (8 * np.sin(c / 2) ** 2)


def heis_geod_params(q):
    """minimising geodesic params (phi, c, L) from 0 to q; u(s)=(cos(phi+c s/L), sin(...)), s in [0,L]"""
    x, y, z = q
    r = np.hypot(x, y)
    if r < 1e-14:
        L = np.sqrt(4 * np.pi * abs(z))
        return 0.0, 2 * np.pi * np.sign(z), L
    t = z / r**2
    if t == 0:
        c = 0.0
    else:
        hi = 2 * np.pi - 1e-15
        f = lambda c: _g(c) - abs(t)
        # g monotone on (0,2pi), g->inf at 2pi
        cc = brentq(f, 0.0, hi, xtol=1e-15, rtol=1e-15, maxiter=500) if f(hi) > 0 else hi
        c = np.sign(t) * cc
    L = r if c == 0 else r * (c / 2) / np.sin(c / 2)
    # direction: chord direction = initial angle phi + c/2
    phi = np.arctan2(y, x) - c / 2
    return phi, c, L


def heis_dist0(q):
    x, y, z = q
    r = np.hypot(x, y)
    if r < 1e-300:
        return np.sqrt(4 * np.pi * abs(z))
    return heis_geod_params(q)[2]


def heis_dist(p, q):
    return heis_dist0(heis_mul(heis_inv(p), q))


def heis_endpoint(phi, c, L):
    """closed form endpoint of Heisenberg geodesic"""
    if abs(c) < 1e-12:
        return np.array([L * np.cos(phi), L * np.sin(phi), 0.0])
    w = c / L
    x = (np.sin(phi + c) - np.sin(phi)) / w
    y = (np.cos(phi) - np.cos(phi + c)) / w
    z = (c - np.sin(c)) / (2 * w**2)
    return np.array([x, y, z])

# ---------------- SO(3) / SL(2) -----------------


def basis(s):
    if s == 1:
        e1 = np.array([[0, 0, 0], [0, 0, -1], [0, 1, 0]], float)
        e2 = np.array([[0, 0, 1], [0, 0, 0], [-1, 0, 0]], float)
        e3 = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 0]], float)
    else:
        # sl(2,R): e1 = diag(1,-1)/2, e2 = [[0,1],[1,0]]/2, e3 = [[0,1],[-1,0]]/2 ... fix signs below
        e1 = np.array([[1, 0], [0, -1]], float) / 2
        e2 = np.array([[0, 1], [1, 0]], float) / 2
        e3 = np.array([[0, 1], [-1, 0]], float) / 2
        # [e1,e2] = e1e2-e2e1 = [[0,1],[-1,0]]/2 = e3 ; [e2,e3] = ? ; [e3,e1] = ?
    return e1, e2, e3


def check_brackets(s):
    e1, e2, e3 = basis(s)
    br = lambda a, b: a @ b - b @ a
    return (np.allclose(br(e1, e2), e3), np.allclose(br(e2, e3), s * e1), np.allclose(br(e3, e1), s * e2))


class LieSR:
    def __init__(self, s):
        self.s = s
        self.e = basis(s)
        assert all(check_brackets(s)), check_brackets(s)
        E = np.array([m.ravel() for m in self.e]).T
        self.Epinv = np.linalg.pinv(E)

    def alg(self, v):
        return v[0] * self.e[0] + v[1] * self.e[1] + v[2] * self.e[2]

    def coords(self, X):
        return self.Epinv @ X.ravel()

    def point(self, xi, eps):
        return expm(self.alg([eps * xi[0], eps * xi[1], eps**2 * xi[2]]))

    def log_rescaled(self, g, eps):
        v = np.real(self.coords(logm(g)))
        return np.array([v[0] / eps, v[1] / eps, v[2] / eps**2])

    def endpoint(self, phi, c, ell, eps):
        """geodesic of rescaled length ell (true length eps*ell), turning angle c"""
        L = eps * ell
        w = c / L
        A = self.alg([np.cos(phi), np.sin(phi), self.s * w])
        return expm(L * A) @ expm(-L * self.s * w * self.e[2])

    def dist_rescaled(self, p, q, eps, extra_guesses=True):
        """d(exp p, exp q)/eps for rescaled exp-coordinates p,q"""
        g = np.linalg.solve(self.point(p, eps), self.point(q, eps))
        target = self.log_rescaled(g, eps)
        guesses = [heis_geod_params(target)]
        if extra_guesses:
            ph, c, L = guesses[0]
            for dc in (-0.3, 0.3):
                guesses.append((ph, c + dc, L))
        best = None
        for (ph, c, ell) in guesses:
            sol = self._newton(np.array([ph, c, ell]), target, eps)
            if sol is not None and (best is None or sol[2] < best[2]):
                best = sol
        if best is None:  # fallback: grid of turning angles / directions
            ph0, c0, L0 = guesses[0]
            for c in np.linspace(-6.2, 6.2, 25):
                for dph in np.linspace(0, 2 * np.pi, 8, endpoint=False):
                    sol = self._newton(np.array([ph0 + dph, c, L0]), target, eps)
                    if sol is not None and (best is None or sol[2] < best[2]):
                        best = sol
        if best is None:
            return float('nan'), None
        return best[2], best

    def _newton(self, v, target, eps, tol=1e-13, maxit=60):
        def F(v):
            ph, c, ell = v
            if abs(c) < 1e-9:
                c = 1e-9
            return self.log_rescaled(self.endpoint(ph, c, ell, eps), eps) - target
        for it in range(maxit):
            f = F(v)
            if np.max(np.abs(f)) < tol:
                if abs(v[1]) <= 2 * np.pi + 0.5 and v[2] > 0:
                    return v
                return None
            J = np.zeros((3, 3))
            for k in range(3):
                h = 1e-7 * max(1.0, abs(v[k]))
                dv = np.zeros(3)
                dv[k] = h
                J[:, k] = (F(v + dv) - F(v - dv)) / (2 * h)
            try:
                step = np.linalg.solve(J, -f)
            except np.linalg.LinAlgError:
                return None
            lam = 1.0
            while lam > 1e-4:
                vn = v + lam * step
                if vn[2] > 0 and np.max(np.abs(F(vn))) < np.max(np.abs(f)):
                    break
                lam /= 2
            v = v + lam * step
        return None
