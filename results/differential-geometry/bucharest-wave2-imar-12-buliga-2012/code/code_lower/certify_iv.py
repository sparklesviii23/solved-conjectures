"""Interval-arithmetic certificate that the obstruction ell_C(Y) is nonzero.

Every quantity is enclosed with mpmath.iv (outward-rounded interval arithmetic):

  * configuration: the decimal doubles of best_config_*.json, read as exact binary numbers;
  * w = p^{-1} q, r^2 = x^2 + y^2, m = z / r^2: exact up to interval rounding;
  * theta = c L: the unique root in (-2pi, 2pi) of mu(theta) = m, mu(t) = (t - sin t)/(8 sin^2(t/2)).
    mu is strictly increasing on (-2pi, 2pi) (analytic proof in certificate.md), so a bracket
    [a, b] with mu(a) < m < mu(b), both inequalities checked in interval arithmetic, encloses it;
  * L = r theta / (2 sin(theta/2)),  c = 2 sin(theta/2) / r,  e^{i phi} = (x + i y)/r * e^{-i theta/2};
  * gradients of d at both ends: closed form (covector at the endpoints);
  * D1(p,q) = - int_0^L lambda(t)(u1 Y1 + u2 Y2)(gamma(t)) dt: the integrand is expanded EXACTLY as a
    finite sum  sum_{k,j} a_{kj} t^k e^{i j c t}  (interval complex coefficients) and each term is
    integrated in closed form -- no quadrature, so no quadrature error;
  * cokernel n of the 15x14 matrix J_S (J with one column k, v_k != 0, removed; v = rotation generator):
    normalised n_{r0} = 1, the remaining 14 components solve A n' = -b (A = J_S minus row r0) and are
    enclosed by the Krawczyk/Rump test ||I - R A||_inf < 1 (which also proves A nonsingular, hence
    rank J = 14 and n spans coker J);
  * ell_C(Y) = n . D1(C) / (2 |n|_1).

Usage: python certify_iv.py [best_config_su2.json best_config_chiamp.json]  (writes certificate_iv.json)
"""
import json
import sys
import time

import numpy as np
import sympy as sp
from mpmath import iv, mp

import perturb as P

DPS = 60
iv.dps = DPS
mp.dps = DPS
PI = iv.pi
IVT = type(iv.mpf(1))
TWO = iv.mpf(2)
HALF = iv.mpf(1) / 2


def I(v):
    """exact interval from a python float / int / string / sympy Rational"""
    if isinstance(v, sp.Rational):
        return iv.mpf(int(v.p)) / int(v.q)
    return iv.mpf(v)


def lo(a):
    """exact lower endpoint as an mpf"""
    return mp.make_mpf(a._mpi_[0])


def hi(a):
    """exact upper endpoint as an mpf"""
    return mp.make_mpf(a._mpi_[1])


def mid(a):
    return (lo(a) + hi(a)) / 2


def width(a):
    return hi(a) - lo(a)


def contains0(a):
    return lo(a) <= 0 <= hi(a)


def iabs(a):
    """rigorous |a| for an interval a"""
    if lo(a) >= 0:
        return a
    if hi(a) <= 0:
        return -a
    m = max(-lo(a), hi(a))
    return iv.mpf([0, m])


# ---------------------------------------------------------------- complex intervals
class Cx:
    __slots__ = ("re", "im")

    def __init__(self, re, im=None):
        self.re = re if isinstance(re, IVT) else I(re)
        self.im = I(0) if im is None else (im if isinstance(im, IVT) else I(im))

    def __add__(s, o):
        o = o if isinstance(o, Cx) else Cx(o)
        return Cx(s.re + o.re, s.im + o.im)

    __radd__ = __add__

    def __neg__(s):
        return Cx(-s.re, -s.im)

    def __sub__(s, o):
        return s + (-(o if isinstance(o, Cx) else Cx(o)))

    def __mul__(s, o):
        if not isinstance(o, Cx):
            o = Cx(o)
        return Cx(s.re * o.re - s.im * o.im, s.re * o.im + s.im * o.re)

    __rmul__ = __mul__

    def conj(s):
        return Cx(s.re, -s.im)


def cexpi(th):
    return Cx(iv.cos(th), iv.sin(th))


# ---------------------------------------------------------------- trig polynomials  sum a_{kj} t^k e^{i j c t}
class TP:
    __slots__ = ("d",)

    def __init__(self, d=None):
        self.d = d or {}

    @staticmethod
    def const(v):
        return TP({(0, 0): v if isinstance(v, Cx) else Cx(v)})

    def __add__(s, o):
        if not isinstance(o, TP):
            o = TP.const(o)
        d = dict(s.d)
        for key, v in o.d.items():
            d[key] = d[key] + v if key in d else v
        return TP(d)

    __radd__ = __add__

    def __neg__(s):
        return TP({k: -v for k, v in s.d.items()})

    def __sub__(s, o):
        return s + (-(o if isinstance(o, TP) else TP.const(o)))

    def __rsub__(s, o):
        return (-s) + o

    def __mul__(s, o):
        if not isinstance(o, TP):
            v = o if isinstance(o, Cx) else Cx(o)
            return TP({k: c * v for k, c in s.d.items()})
        d = {}
        for (k1, j1), a in s.d.items():
            for (k2, j2), b in o.d.items():
                key = (k1 + k2, j1 + j2)
                p = a * b
                d[key] = d[key] + p if key in d else p
        return TP(d)

    __rmul__ = __mul__

    def integrate(s, L, c, theta):
        """int_0^L sum a_{kj} t^k e^{ijct} dt, exact closed form (theta = c L)."""
        kmax = max(k for k, _ in s.d) if s.d else 0
        cache = {}
        for j in {jj for _, jj in s.d}:
            vals = []
            if j == 0:
                for k in range(kmax + 1):
                    vals.append(Cx(L ** (k + 1) / (k + 1)))
            else:
                om = j * c
                E = cexpi(j * theta)
                f = Cx(I(0), -1 / om)  # 1/(i omega)
                Jk = (E - 1) * f
                vals.append(Jk)
                for k in range(1, kmax + 1):
                    Jk = (E * (L ** k)) * f - (Jk * f) * k
                    vals.append(Jk)
            cache[j] = vals
        tot = Cx(0)
        for (k, j), a in s.d.items():
            tot = tot + a * cache[j][k]
        return tot


def poly_eval(expr, X, Y, Z):
    """evaluate a sympy polynomial with rational coefficients on TP arguments, exactly."""
    expr = sp.expand(expr)
    if expr == 0:
        return TP()
    pl = sp.Poly(expr, P.x, P.y, P.z)
    out = TP()
    pw = {}

    def power(base, name, e):
        key = (name, e)
        if key not in pw:
            r = TP.const(1)
            for _ in range(e):
                r = r * base
            pw[key] = r
        return pw[key]
    for (a, b, cz), coef in pl.terms():
        term = power(X, "x", a) * power(Y, "y", b) * power(Z, "z", cz)
        out = out + term * I(sp.Rational(coef))
    return out


# ---------------------------------------------------------------- Heisenberg geodesics
def mul(p, q):
    return [p[0] + q[0], p[1] + q[1], p[2] + q[2] + (p[0] * q[1] - p[1] * q[0]) / 2]


def mu_iv(t):
    return (t - iv.sin(t)) / (8 * iv.sin(t / 2) ** 2)


def mu_mp(t):
    return (t - mp.sin(t)) / (8 * mp.sin(t / 2) ** 2)


def theta_root(m):
    """enclosure of the root theta of mu(theta) = m (m an interval with 0 not in it)."""
    s = 1 if lo(m) > 0 else -1
    am = m if s > 0 else -m
    target = mid(am)
    a, b = mp.mpf(0), 2 * mp.pi * (1 - mp.mpf(10) ** -40)
    for _ in range(int(3.4 * DPS) + 30):
        md = (a + b) / 2
        if mu_mp(md) < target:
            a = md
        else:
            b = md
    t0 = (a + b) / 2
    eps = mp.mpf(10) ** (-(DPS - 12))
    ta, tb = t0 - eps, t0 + eps
    ok = hi(mu_iv(iv.mpf(ta))) < lo(am) and lo(mu_iv(iv.mpf(tb))) > hi(am) and tb < 2 * mp.pi
    if not ok:
        raise RuntimeError("theta bracket failed")
    th = iv.mpf([ta, tb])
    return th if s > 0 else -th


def geod(w):
    x, y, z = w
    r2 = x * x + y * y
    if lo(r2) <= 0:
        raise RuntimeError("pair not certified off the vertical axis")
    r = iv.sqrt(r2)
    m = z / r2
    if contains0(m):
        raise RuntimeError("m contains 0; straight-line case not implemented")
    th = theta_root(m)
    s2 = iv.sin(th / 2)
    L = r * th / (2 * s2)
    c = 2 * s2 / r
    ch, sh = iv.cos(th / 2), iv.sin(th / 2)
    e0 = Cx((x * ch + y * sh) / r, (y * ch - x * sh) / r)       # e^{i phi}
    eL = Cx((x * ch - y * sh) / r, (y * ch + x * sh) / r)       # e^{i (phi + theta)}
    return dict(r=r, m=m, th=th, L=L, c=c, e0=e0, eL=eL)


def covector(xx, yy, u1, u2, c):
    return [u1 + c * yy / 2, u2 - c * xx / 2, c]


def grads(p, q, G):
    l0 = covector(p[0], p[1], G["e0"].re, G["e0"].im, G["c"])
    lL = covector(q[0], q[1], G["eL"].re, G["eL"].im, G["c"])
    return [-v for v in l0], lL


def path_tp(p, G):
    """X(t), Y(t), Z(t), u1(t), u2(t) as trig polynomials"""
    c, e0 = G["c"], G["e0"]
    e0b = e0.conj()
    E1 = TP({(0, 1): Cx(1)})
    Em1 = TP({(0, -1): Cx(1)})
    T = TP({(1, 0): Cx(1)})
    invic = Cx(I(0), -1 / c)          # 1/(i c)
    w = (E1 - 1) * (e0 * invic)       # e^{i phi}(e^{ict}-1)/(ic)
    wb = (Em1 - 1) * (e0b * invic.conj())
    x0 = (w + wb) * HALF
    y0 = (w - wb) * Cx(I(0), -HALF)   # (w - wb)/(2i)
    sinct = (E1 - Em1) * Cx(I(0), -HALF)
    z0 = T * (1 / (2 * c)) - sinct * (1 / (2 * c * c))
    X = x0 + p[0]
    Y = y0 + p[1]
    Z = z0 + p[2] + (y0 * p[0] - x0 * p[1]) * HALF
    u1 = (E1 * e0 + Em1 * e0b) * HALF
    u2 = (E1 * e0 - Em1 * e0b) * Cx(I(0), -HALF)
    return X, Y, Z, u1, u2


def D1(p, q, Yv, G):
    X, Y, Z, u1, u2 = path_tp(p, G)
    c = G["c"]
    lam = [u1 + Y * (c / 2), u2 - X * (c / 2), TP.const(c)]
    Y1 = [poly_eval(e, X, Y, Z) for e in Yv[0]]
    Y2 = [poly_eval(e, X, Y, Z) for e in Yv[1]]
    integrand = TP()
    for i in range(3):
        if Y1[i].d or Y2[i].d:
            integrand = integrand + lam[i] * (u1 * Y1[i] + u2 * Y2[i])
    val = integrand.integrate(G["L"], c, G["th"])
    if not contains0(val.im):
        raise RuntimeError("imaginary part of D1 not enclosing 0")
    return -val.re


def endpoint_check(p, q, G):
    """the geodesic from p with parameters G must end at q"""
    X, Y, Z, _, _ = path_tp(p, G)
    out = []
    for tp, target in ((X, q[0]), (Y, q[1]), (Z, q[2])):
        # evaluate the trig polynomial at t = L
        val = Cx(0)
        for (k, j), a in tp.d.items():
            val = val + a * cexpi(j * G["th"]) * (G["L"] ** k)
        diff = val.re - target
        out.append(contains0(diff))
    return all(out)


# ---------------------------------------------------------------- verified linear solve
def verified_solve(A, b):
    """A: list of lists of intervals (n x n), b: list of intervals.
    Returns (x enclosure, ||I - R A||_inf upper bound). Raises if not certified."""
    n = len(A)
    Am = mp.matrix([[mid(A[i][j]) for j in range(n)] for i in range(n)])
    bm = mp.matrix([mid(b[i]) for i in range(n)])
    R = mp.inverse(Am)
    xt = R * bm
    Ri = [[iv.mpf(R[i, j]) for j in range(n)] for i in range(n)]
    xti = [iv.mpf(xt[i]) for i in range(n)]
    res = [b[i] - sum((A[i][j] * xti[j] for j in range(n)), I(0)) for i in range(n)]
    z = [sum((Ri[i][k] * res[k] for k in range(n)), I(0)) for i in range(n)]
    RA = [[sum((Ri[i][k] * A[k][j] for k in range(n)), I(0)) for j in range(n)] for i in range(n)]
    Cm = [[(I(1) if i == j else I(0)) - RA[i][j] for j in range(n)] for i in range(n)]
    beta = max(hi(sum((iabs(Cm[i][j]) for j in range(n)), I(0))) for i in range(n))
    if not beta < 1:
        raise RuntimeError("Krawczyk test failed: ||I-RA|| >= 1")
    zn = max(hi(iabs(zi)) for zi in z)
    delta = zn / (1 - beta) * (1 + mp.mpf(10) ** -30)
    box = iv.mpf([-delta, delta])
    e = [z[i] + sum((Cm[i][j] * box for j in range(n)), I(0)) for i in range(n)]
    # e must lie in box (Krawczyk inclusion), then x = xt + e
    for ei in e:
        if not (lo(ei) >= -delta and hi(ei) <= delta):
            raise RuntimeError("Krawczyk inclusion failed")
    return [xti[i] + e[i] for i in range(n)], beta


# ---------------------------------------------------------------- main certificate
PERTS = {"su2": P.su2_pert(), "a": P.gamma2_pert(1, 0, 0), "b": P.gamma2_pert(0, 1, 0),
         "c": P.gamma2_pert(0, 0, 1)}


def s(a, n=12):
    return f"[{mp.nstr(lo(a), n)}, {mp.nstr(hi(a), n)}]"


def certify(fn, do_gauge=True):
    t0 = time.time()
    data = json.load(open(fn))
    Cfl = data["config"]
    C = [[I(v) for v in pt] for pt in Cfl]
    k = len(C)
    prs = [(i, j) for i in range(k) for j in range(i + 1, k)]
    geo = {}
    report = {"file": fn, "pairs": []}
    for (i, j) in prs:
        w = mul([-v for v in C[i]], C[j])
        G = geod(w)
        assert endpoint_check(C[i], C[j], G), (i, j)
        geo[(i, j)] = G
        report["pairs"].append({"pair": [i, j], "r": s(G["r"]), "L": s(G["L"]), "theta": s(G["th"]),
                                "r_over_L": s(G["r"] / G["L"]),
                                "theta_over_2pi": s(iabs(G["th"]) / (2 * PI))})
    rL = min(lo(G["r"] / G["L"]) for G in geo.values())
    thmax = max(hi(iabs(G["th"])) for G in geo.values())
    thmin = min(lo(iabs(G["th"])) for G in geo.values())
    radii = [hi(geo[(0, j)]["L"]) for j in range(1, k)]
    report["regularity"] = {"min_r_over_L_lower": mp.nstr(rL, 10), "max_abs_theta_upper": mp.nstr(thmax, 12),
                            "max_abs_theta_over_2pi_upper": mp.nstr(thmax / (2 * mp.pi), 12),
                            "min_abs_theta_lower": mp.nstr(thmin, 10),
                            "max_radius_upper": mp.nstr(max(radii), 12)}
    # Jacobian (15 x 15, p0 fixed)
    J = [[I(0) for _ in range(3 * (k - 1))] for _ in prs]
    for rr, (i, j) in enumerate(prs):
        gi, gj = grads(C[i], C[j], geo[(i, j)])
        for a in range(3):
            if i > 0:
                J[rr][3 * (i - 1) + a] = gi[a]
            J[rr][3 * (j - 1) + a] = gj[a]
    # rotation generator v: (-y, x, 0) for each free point; J v must enclose 0
    v = []
    for pt in C[1:]:
        v += [-pt[1], pt[0], I(0)]
    Jv = [sum((J[rr][cc] * v[cc] for cc in range(len(v))), I(0)) for rr in range(len(prs))]
    assert all(contains0(x) for x in Jv), "J v does not enclose 0"
    report["Jv_max_abs_upper"] = mp.nstr(max(hi(iabs(x)) for x in Jv), 3)
    # choose r0, kcol by floating point
    Jf = np.array([[float(mid(x)) for x in row] for row in J])
    U, S, Vt = np.linalg.svd(Jf)
    nf = U[:, -1]
    r0 = int(np.argmax(np.abs(nf)))
    best = None
    for kc in range(Jf.shape[1]):
        if abs(float(mid(v[kc]))) < 1e-3:
            continue
        Af = np.delete(np.delete(Jf, kc, axis=1), r0, axis=0)
        sm = np.linalg.svd(Af, compute_uv=False)[-1]
        if best is None or sm > best[0]:
            best = (sm, kc)
    kcol = best[1]
    assert lo(iabs(v[kcol])) > 0
    cols = [cc for cc in range(Jf.shape[1]) if cc != kcol]
    rows = [rr for rr in range(len(prs)) if rr != r0]
    A = [[J[cc][rr] for cc in rows] for rr in cols]      # A = (J_S without row r0)^T : n'^T J_S' = -J_S[r0]
    b = [-J[r0][cc] for cc in cols]
    xs, beta = verified_solve(A, b)
    n = [None] * len(prs)
    n[r0] = I(1)
    for idx, rr in enumerate(rows):
        n[rr] = xs[idx]
    # n J must enclose 0 on ALL 15 columns (including the dropped one)
    nJ = [sum((n[rr] * J[rr][cc] for rr in range(len(prs))), I(0)) for cc in range(Jf.shape[1])]
    assert all(contains0(x) for x in nJ), "n J does not enclose 0"
    n1 = sum((iabs(x) for x in n), I(0))
    report["cokernel"] = {"r0": r0, "dropped_column": kcol, "krawczyk_beta": mp.nstr(beta, 6),
                          "sigma_min_A_float": float(best[0]), "sigma_14_J_float": float(S[-2]),
                          "sigma_15_J_float": float(S[-1]),
                          "n": [s(x, 15) for x in n], "n_l1": s(n1, 15),
                          "max_width_n": mp.nstr(max(width(x) for x in n), 3)}
    # D1 and ell
    ells = {}
    d1all = {}
    for name, Yv in PERTS.items():
        d1 = [D1(C[i], C[j], Yv, geo[(i, j)]) for (i, j) in prs]
        d1all[name] = d1
        num = sum((n[rr] * d1[rr] for rr in range(len(prs))), I(0))
        ells[name] = num / (2 * n1)
    report["ell"] = {name: s(v_, 20) for name, v_ in ells.items()}
    report["ell_width"] = {name: mp.nstr(width(v_), 3) for name, v_ in ells.items()}
    # symmetry check D1(p,q) = D1(q,p) on a few pairs
    sym = []
    for (i, j) in prs[:4]:
        Gr = geod(mul([-v_ for v_ in C[j]], C[i]))
        d_rev = D1(C[j], C[i], PERTS["a"], Gr)
        sym.append(contains0(d_rev - d1all["a"][prs.index((i, j))]))
    report["D1_symmetry_check"] = all(sym)
    la, lb, lc, ls = ells["a"], ells["b"], ells["c"], ells["su2"]
    Akap = (la + lc) / 12                          # per unit kappa (kappa = 6(a+c))
    u = lc - la
    Bchi_lo = iv.sqrt(iv.mpf(max(lo(iabs(u)), 0)) ** 2 + iv.mpf(max(lo(iabs(lb)), 0)) ** 2) / 4
    Bchi = iv.sqrt(u * u + lb * lb) / 4 if not (contains0(u) and contains0(lb)) else None
    gauge_gap = ls - Akap
    report["derived"] = {"A_C_per_kappa = (ell_a+ell_c)/12": s(Akap, 15),
                         "ell_su2 - (ell_a+ell_c)/12  (gauge identity, should contain 0)": s(gauge_gap, 6),
                         "gauge_identity_holds": contains0(gauge_gap),
                         "B_C_per_chi = |(ell_c-ell_a, ell_b)|/4": s(Bchi, 15) if Bchi else None,
                         "B_C_lower": mp.nstr(lo(Bchi_lo), 12)}
    # gauge directions: ell must enclose 0
    if do_gauge:
        gmax = mp.mpf(0)
        gok = True
        for (Ya, Yb) in P.gauge_basis():
            Yv = (list(Ya), list(Yb))
            d1 = [D1(C[i], C[j], Yv, geo[(i, j)]) for (i, j) in prs]
            val = sum((n[rr] * d1[rr] for rr in range(len(prs))), I(0)) / (2 * n1)
            gok = gok and contains0(val)
            gmax = max(gmax, hi(iabs(val)))
        report["gauge_25_all_enclose_0"] = gok
        report["gauge_max_abs_upper"] = mp.nstr(gmax, 3)
    report["seconds"] = round(time.time() - t0, 1)
    return report, ells


if __name__ == "__main__":
    files = sys.argv[1:] or ["best_config_su2.json", "best_config_chiamp.json"]
    out = []
    for fn in files:
        rep, ells = certify(fn)
        out.append(rep)
        print(json.dumps({kk: rep[kk] for kk in rep if kk not in ("pairs",)}, indent=1), flush=True)
        for name, v_ in ells.items():
            print(f"{fn} {name:>3}: ell in {s(v_, 20)}   nonzero: {not contains0(v_)}", flush=True)
    json.dump(out, open("certificate_iv.json", "w"), indent=1)
