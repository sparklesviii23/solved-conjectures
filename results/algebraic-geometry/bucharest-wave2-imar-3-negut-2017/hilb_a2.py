"""Fixed-point model of the Hecke operators e_d, f_d on K_T(Hilb^n(A^2)) (rank r = 1).

Conventions (see answer.md, Section 3):
  * T = (C*)^2 acts on A^2; the coordinate functions x, y have characters t1, t2.
    Then Omega^1 at the origin has weights t1, t2, i.e. q1 = t1, q2 = t2, q = t1 t2.
  * Characters are dicts {(a, b): multiplicity} meaning sum mult * t1^a t2^b.
  * Basis of K_M (localized): structure sheaves [O_lam] of fixed points.
    K_{M x S} = K_M (x) R(T) via [O_mu] boxtimes 1.
  * T_lam = chi(O,O) - chi(I,I) = Q + Qbar/(t1 t2) - Pbar Q Qbar, with
    chi(F,G) = conj(ch F) ch G (1-1/t1)(1-1/t2), P = (1-t1)(1-t2).
  * Z_1 = {F > F'} (F = I_lam, F' = I_mu, mu = lam + box), virtual tangent space
        T^vir = T_lam + T_0 S + L * U_lam^dual - 1,
    U_lam = I_lam|^L_0 = 1 - (1-t1)(1-t2) Q_lam, L = character chi of the added box
    (Z_1 is the zero locus of W^dual(1) in P(V), source Def. 4.12).
  * e_d = (p_+ x p_S)_* (L^d p_-^*)            (source (5.1)),
    f_d = -(p_- x p_S)_* (L^{d-1} p_+^*)       (source (5.2) with r = 1, det U = 1).
  Localization gives
    e_d [O_lam] = sum_mu  chi^d / Lam(V)                      [O_mu]
    f_d [O_mu]  = sum_lam -chi^{d-1} Lam(T_mu)/(Lam(T_lam) Lam(V)) [O_lam]
  with V = chi * U_lam^dual - 1 and Lam(W) = prod_w (1 - 1/w)^{mult} (= Lambda_{-1} of W^dual).
Everything is exact (sympy rationals or symbols).
"""
import itertools
from functools import lru_cache
import sympy as sp


def partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


def boxes(lam):
    # box (row i, column j) <-> monomial x^j y^i, character t1^j t2^i
    return [(j, i) for i, row in enumerate(lam) for j in range(row)]


def addable(lam):
    out = []
    lam = list(lam)
    for i in range(len(lam) + 1):
        row = lam[i] if i < len(lam) else 0
        prev = lam[i - 1] if i > 0 else None
        if i == 0 or prev > row:
            mu = lam[:] + ([0] if i == len(lam) else [])
            mu[i] += 1
            out.append((tuple(mu), (row, i)))  # new box at column row, row i
    return out


def cadd(*cs):
    out = {}
    for c in cs:
        for k, v in c.items():
            out[k] = out.get(k, 0) + v
    return {k: v for k, v in out.items() if v != 0}


def cscale(c, s):
    return {k: v * s for k, v in c.items() if v * s != 0}


def cmul(c1, c2):
    out = {}
    for (a, b), m in c1.items():
        for (x, y), n in c2.items():
            k = (a + x, b + y)
            out[k] = out.get(k, 0) + m * n
    return {k: v for k, v in out.items() if v != 0}


def cdual(c):
    return {(-a, -b): v for (a, b), v in c.items()}


ONE = {(0, 0): 1}
P = {(0, 0): 1, (1, 0): -1, (0, 1): -1, (1, 1): 1}   # (1-t1)(1-t2)


@lru_cache(maxsize=None)
def Qc(lam):
    return tuple(sorted({b: 1 for b in boxes(lam)}.items()))


def Q(lam):
    return dict(Qc(lam))


def U(lam):
    return cadd(ONE, cscale(cmul(P, Q(lam)), -1))


def Tan(lam):
    q = Q(lam)
    return cadd(q, cmul({(-1, -1): 1}, cdual(q)), cscale(cmul(cdual(P), cmul(q, cdual(q))), -1))


def mono(c, t1, t2):
    (a, b) = c
    return t1 ** a * t2 ** b


def Lam(c, t1, t2):
    """prod_w (1 - 1/w)^mult ; error if trivial weight present."""
    if (0, 0) in c:
        raise ZeroDivisionError("trivial weight")
    r = sp.Integer(1)
    for w, m in c.items():
        r *= (1 - 1 / mono(w, t1, t2)) ** m
    return r


def Vvir(lam, chi):
    return cadd(cmul({chi: 1}, cdual(U(lam))), cscale(ONE, -1))


def check_tangent(lam, chi):
    """T^vir(Z_1) = T_lam + T_0S + V must be an honest 2n+2 dim rep without zero weight."""
    T = cadd(Tan(lam), {(-1, 0): 1, (0, -1): 1}, Vvir(lam, chi))
    n = sum(lam)
    ok = all(v > 0 for v in T.values()) and (0, 0) not in T and sum(T.values()) == 2 * n + 2
    return ok


def e_matrix(d, n, t1, t2):
    """matrix of e_d : K(Hilb^n) -> K(Hilb^{n+1}) (x) R(T), dict (mu, lam) -> coeff."""
    M = {}
    for lam in partitions(n):
        for mu, chi in addable(lam):
            M[(mu, lam)] = mono(chi, t1, t2) ** d / Lam(Vvir(lam, chi), t1, t2)
    return M


def f_matrix(d, n, t1, t2):
    """matrix of f_d : K(Hilb^{n+1}) -> K(Hilb^n) (x) R(T), dict (lam, mu) -> coeff."""
    M = {}
    for lam in partitions(n):
        for mu, chi in addable(lam):
            M[(lam, mu)] = -mono(chi, t1, t2) ** (d - 1) * Lam(Tan(mu), t1, t2) / (
                Lam(Tan(lam), t1, t2) * Lam(Vvir(lam, chi), t1, t2))
    return M


def compose(A, B):
    """(A o B)[(x,z)] = sum_y A[(x,y)] B[(y,z)]"""
    out = {}
    byfirst = {}
    for (y, z), v in B.items():
        byfirst.setdefault(y, []).append((z, v))
    for (x, y), a in A.items():
        for z, b in byfirst.get(y, []):
            out[(x, z)] = out.get((x, z), 0) + a * b
    return out


def lin(*pairs):
    out = {}
    for c, M in pairs:
        for k, v in M.items():
            out[k] = out.get(k, 0) + c * v
    return out


def series_coeffs(c, t1, t2, K, at_infinity=True):
    """coefficients h_0..h_K of prod_w (1 - w/z)^m expanded at z=inf (powers z^{-k})
    or at z=0 (powers z^{k}); exact truncated power-series arithmetic."""
    ser = [sp.Integer(1)] + [sp.Integer(0)] * K
    const = sp.Integer(1)
    for w, m in c.items():
        W = mono(w, t1, t2)
        if at_infinity:
            u = W            # factor (1 - W u), u = 1/z
        else:
            const *= (-W) ** m   # (1 - W/z) = (-W/z)(1 - z/W); z-powers cancel (rank 0)
            u = 1 / W        # factor (1 - u z)
        if m > 0:
            base = [sp.Integer(1), -u] + [sp.Integer(0)] * (K - 1)
        else:
            base = [u ** k for k in range(K + 1)]
        for _ in range(abs(m)):
            ser = [sum(ser[i] * base[k - i] for i in range(k + 1)) for k in range(K + 1)]
    assert sum(c.values()) == 0 or at_infinity
    return [sp.together(const * x) for x in ser]


# ---------- the flag correspondence Z^._2 = {F_2 >_x F_1 >_x F_0} ----------
# T^vir Z^._2 = T Z_1(F_1 > F_0) + [ -U_{F_1} w^{-1} L_2^{-1} - 1 + L_1 L_2^{-1} w^{-1} ]
# (source (4.26): pi_+ is the projectivization of W'^v w - V'^v w + L^{-1} w ; w = omega_S, weight q at 0)
# L_2 = F_2/F_1 = alpha (first box added), L_1 = F_1/F_0 = beta (second box).
TS = {(-1, 0): 1, (0, -1): 1}


def TZ2(lam, a, b):
    mu = [m for m, c in addable(lam) if c == a][0]
    TZ1 = cadd(Tan(mu), TS, Vvir(mu, b))
    rel = cadd(cscale(cmul(U(mu), {(-a[0] - 1, -a[1] - 1): 1}), -1), cscale(ONE, -1),
               {(b[0] - a[0] - 1, b[1] - a[1] - 1): 1})
    return cadd(TZ1, rel)


def e2_matrix(d1, d2, n, t1, t2):
    """e_{(d1,d2)} = (p_+ x p_S)_*(L_1^{d1} L_2^{d2} p_-^*) : K(Hilb^n) -> K(Hilb^{n+2}) (x) R(T)."""
    M = {}
    for lam in partitions(n):
        for mu, a in addable(lam):
            for nu, b in addable(mu):
                T = TZ2(lam, a, b)
                rest = cadd(T, cscale(Tan(lam), -1), cscale(TS, -1))
                c = mono(b, t1, t2) ** d1 * mono(a, t1, t2) ** d2 / Lam(rest, t1, t2)
                M[(nu, lam)] = M.get((nu, lam), 0) + c
    return M
