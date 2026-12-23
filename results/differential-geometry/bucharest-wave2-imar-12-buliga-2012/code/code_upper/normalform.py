"""Truncated 3D contact normal form (BBL 1802.10155 Thm 3 / Lemma 5, beta=0, gamma=gamma2 quadratic):
   X1 = d_x - (y/2)(1 + g2(x,y)) d_z ,  X2 = d_y + (x/2)(1 + g2(x,y)) d_z ,  g2 = a x^2 + 2 b x y + c y^2.
Rescaled frame is exactly X^eps = Xhat + eps^2 * (-(y/2) g2 d_z, (x/2) g2 d_z) (g2 has weight 2).
kappa = 2(a+c), chi = 2 sqrt(b^2 + (c-a)^2).
Distances by PMP shooting (normal geodesics; contact => no strict abnormals).
"""
import numpy as np
from scipy.integrate import solve_ivp
from srdist import heis_dist, heis_mul, heis_inv, heis_geod_params


class NormalForm:
    def __init__(self, a, b, c, eps):
        self.a, self.b, self.c, self.eps = a, b, c, eps

    def g(self, x, y):
        e2 = self.eps**2
        return e2 * (self.a * x * x + 2 * self.b * x * y + self.c * y * y)

    def frame(self, q):
        x, y, z = q
        G = 1 + self.g(x, y)
        return np.array([1.0, 0.0, -0.5 * y * G]), np.array([0.0, 1.0, 0.5 * x * G])

    def rhs(self, t, s):
        x, y, z, px, py, pz = s
        e2 = self.eps**2
        a, b, c = self.a, self.b, self.c
        G = 1 + e2 * (a * x * x + 2 * b * x * y + c * y * y)
        Gx = e2 * (2 * a * x + 2 * b * y)
        Gy = e2 * (2 * b * x + 2 * c * y)
        h1 = px - 0.5 * y * G * pz
        h2 = py + 0.5 * x * G * pz
        # H = (h1^2+h2^2)/2 ; qdot = h1 X1 + h2 X2 ; pdot = -dH/dq
        dh1dx = -0.5 * y * Gx * pz
        dh1dy = -0.5 * (G + y * Gy) * pz
        dh2dx = 0.5 * (G + x * Gx) * pz
        dh2dy = 0.5 * x * Gy * pz
        xd = h1
        yd = h2
        zd = -0.5 * y * G * h1 + 0.5 * x * G * h2
        pxd = -(h1 * dh1dx + h2 * dh2dx)
        pyd = -(h1 * dh1dy + h2 * dh2dy)
        return [xd, yd, zd, pxd, pyd, 0.0]

    def endpoint(self, p, phi, pz, T):
        x, y, z = p
        G = 1 + self.g(x, y)
        # choose px,py so that h1=cos phi, h2=sin phi at p (unit speed)
        px = np.cos(phi) + 0.5 * y * G * pz
        py = np.sin(phi) - 0.5 * x * G * pz
        sol = solve_ivp(self.rhs, [0, T], [x, y, z, px, py, pz], method='DOP853', rtol=1e-12, atol=1e-13)
        return sol.y[:3, -1]

    def dist(self, p, q, guess_sign=None):
        p = np.asarray(p, float)
        q = np.asarray(q, float)
        ph, c, L = heis_geod_params(heis_mul(heis_inv(p), q))
        best = None
        # pz = +c/L reproduces the Heisenberg geodesic with turning angle c (checked at eps=0)
        for dc in (0.0, -0.3, 0.3):
            v = np.array([ph, (c + dc) / L if L > 0 else 0.0, L])
            sol = self._newton(v, p, q)
            if sol is not None and (best is None or sol[2] < best[2]):
                best = sol
        return None if best is None else best[2]

    def _newton(self, v, p, q, tol=1e-11, maxit=40):
        # residual in Heisenberg-adapted coords: dhat-scaled vector p^{-1}... use plain coords, weight z
        def F(v):
            e = self.endpoint(p, v[0], v[1], v[2])
            return np.array([e[0] - q[0], e[1] - q[1], (e[2] - q[2])])
        for it in range(maxit):
            f = F(v)
            if np.max(np.abs(f)) < tol:
                return v if v[2] > 0 else None
            J = np.zeros((3, 3))
            for k in range(3):
                h = 1e-6 * max(1.0, abs(v[k]))
                dv = np.zeros(3)
                dv[k] = h
                J[:, k] = (F(v + dv) - F(v - dv)) / (2 * h)
            try:
                step = np.linalg.solve(J, -f)
            except np.linalg.LinAlgError:
                return None
            lam = 1.0
            nf = np.max(np.abs(f))
            while lam > 1e-4:
                vn = v + lam * step
                if vn[2] > 0 and np.max(np.abs(F(vn))) < nf:
                    break
                lam /= 2
            v = v + lam * step
            if abs(v[1]) * v[2] > 2 * np.pi + 1.0 or v[2] > 5:
                return None
        return None


if __name__ == '__main__':
    import sys
    rng = np.random.default_rng(7)
    # sanity at eps=0: matches Heisenberg closed form
    N0 = NormalForm(1, 0, -1, 0.0)
    for _ in range(3):
        p = rng.uniform(-0.5, 0.5, 3) * [1, 1, 0.1]
        q = rng.uniform(-0.5, 0.5, 3) * [1, 1, 0.1]
        print("eps=0 check:", N0.dist(p, q), heis_dist(p, q))
