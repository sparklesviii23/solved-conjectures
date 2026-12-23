"""High-precision (mpmath, 40 digits) recomputation of the obstruction ell_C(Y) for stored
configurations.  Independent of heis1.py except for the formulas (closed-form Heisenberg
geodesics, first-variation integral by tanh-sinh quadrature, cokernel by SVD).
Usage: python certify_mp.py best_config_su2.json [more.json ...]"""
import json
import sys
import mpmath as mp
import sympy as sp
import perturb as P

mp.mp.dps = 40
PI2 = 2 * mp.pi


def mul(p, q):
    return [p[0] + q[0], p[1] + q[1], p[2] + q[2] + (p[0] * q[1] - p[1] * q[0]) / 2]


def mu(th):
    return (th - mp.sin(th)) / (8 * mp.sin(th / 2) ** 2)


def geod(w):
    r = mp.hypot(w[0], w[1])
    m = w[2] / r**2
    s = mp.sign(m)
    a = abs(m)
    if a == 0:
        th = mp.mpf(0)
    else:
        lo, hi = mp.mpf(0), PI2 * (1 - mp.mpf(10) ** -30)
        for _ in range(200):  # bisection: mu is increasing on (0, 2pi)
            mid = (lo + hi) / 2
            if mu(mid) < a:
                lo = mid
            else:
                hi = mid
        th = s * (lo + hi) / 2
    L = r if th == 0 else r * th / (2 * mp.sin(th / 2))
    c = th / L
    e = (w[0] + 1j * w[1]) / L if th == 0 else (w[0] + 1j * w[1]) * 1j * c / (mp.expj(th) - 1)
    return L, mp.arg(e), c


def path(p, phi, c, t):
    ct = c * t
    if c == 0:
        w = mp.expj(phi) * t
        z0 = mp.mpf(0)
    else:
        w = mp.expj(phi) * (mp.expj(ct) - 1) / (1j * c)
        z0 = (ct - mp.sin(ct)) / (2 * c**2)
    x0, y0 = mp.re(w), mp.im(w)
    return p[0] + x0, p[1] + y0, p[2] + z0 + (p[0] * y0 - p[1] * x0) / 2


def lam(xx, yy, u1, u2, c):
    return [u1 + c * yy / 2, u2 - c * xx / 2, c]


def grads(p, q):
    L, phi, c = geod(mul([-v for v in p], q))
    l0 = lam(p[0], p[1], mp.cos(phi), mp.sin(phi), c)
    lL = lam(q[0], q[1], mp.cos(phi + c * L), mp.sin(phi + c * L), c)
    return [-v for v in l0], lL


def D1(p, q, Yf):
    L, phi, c = geod(mul([-v for v in p], q))

    def f(t):
        X, Y, Z = path(p, phi, c, t)
        u1, u2 = mp.cos(phi + c * t), mp.sin(phi + c * t)
        Y1, Y2 = Yf(X, Y, Z)
        V = [u1 * Y1[i] + u2 * Y2[i] for i in range(3)]
        lv = lam(X, Y, u1, u2, c)
        return sum(lv[i] * V[i] for i in range(3))
    return -mp.quad(f, [0, L / 2, L])


def ell(C, Yf):
    k = len(C)
    prs = [(i, j) for i in range(k) for j in range(i + 1, k)]
    J = mp.zeros(len(prs), 3 * (k - 1))
    for r, (i, j) in enumerate(prs):
        gi, gj = grads(C[i], C[j])
        for a in range(3):
            if i > 0:
                J[r, 3 * (i - 1) + a] = gi[a]
            J[r, 3 * (j - 1) + a] = gj[a]
    U, S, V = mp.svd_r(J)
    n = [U[r, len(prs) - 1] for r in range(len(prs))]
    d1 = [D1(C[i], C[j], Yf) for i, j in prs]
    num = sum(n[r] * d1[r] for r in range(len(prs)))
    return num / (2 * sum(abs(v) for v in n)), S[len(prs) - 2], S[len(prs) - 1]


def yfun(Y):
    f = sp.lambdify(P.VARS, [list(Y[0]), list(Y[1])], "mpmath")
    return lambda X, Yc, Z: f(X, Yc, Z)


PERTS = {"su2": P.su2_pert(), "a": P.gamma2_pert(1, 0, 0), "b": P.gamma2_pert(0, 1, 0), "c": P.gamma2_pert(0, 0, 1)}

if __name__ == "__main__":
    for fn in sys.argv[1:]:
        data = json.load(open(fn))
        confs = data if isinstance(data, list) else [data]
        for idx, d in enumerate(confs[:3]):
            C = [[mp.mpf(repr(v)) for v in pt] for pt in d["config"]]
            for name in ("su2", "a", "b", "c"):
                v, s14, s15 = ell(C, yfun(PERTS[name]))
                print(f"{fn}[{idx}] {name:>3}: ell = {mp.nstr(v, 20)}   sigma14 = {mp.nstr(s14, 6)}  sigma15 = {mp.nstr(s15, 3)}", flush=True)
