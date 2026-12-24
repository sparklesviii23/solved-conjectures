"""Round-2 core: fixed-point model of K_T(Hilb(A^2)), r = 1, written independently of hilb_a2.py.

Conventions (as in answer.md section 3):
  box (row i, column j) has character chi = t1^j t2^i; q1 = t1, q2 = t2, q = t1 t2.
  Lam(V) = prod_w (1 - 1/w)^mult.  T_0 S = t1^-1 + t2^-1, omega = q.
  A(lam, a) = 1/Lam(a*conj(U_lam) - 1)   (e-coefficient, Cor. 3.2)
  closed form: A(lam,a) = prod_{r removable}(1 - q r/a) / prod_{b addable, b != a}(1 - b/a).
Characters: dict {(x, y): mult} for t1^x t2^y.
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


def cells(lam):
    return [(i, j) for i, row in enumerate(lam) for j in range(row)]


def addable(lam):
    """list of (i, j) cells that can be added."""
    out = []
    L = list(lam)
    for i in range(len(L) + 1):
        row = L[i] if i < len(L) else 0
        if i == 0 or L[i - 1] > row:
            out.append((i, row))
    return out


def removable(lam):
    out = []
    L = list(lam)
    for i in range(len(L)):
        if i == len(L) - 1 or L[i + 1] < L[i]:
            out.append((i, L[i] - 1))
    return out


def add_cell(lam, c):
    i, j = c
    L = list(lam) + [0]
    assert L[i] == j
    L[i] += 1
    return tuple(x for x in L if x > 0)


def rem_cell(lam, c):
    i, j = c
    L = list(lam)
    assert L[i] == j + 1
    L[i] -= 1
    return tuple(x for x in L if x > 0)


def wt(c):
    """character exponent (x, y) of cell (i, j): t1^j t2^i."""
    return (c[1], c[0])


# ---------- characters ----------
def cadd(*cs):
    out = {}
    for c in cs:
        for k, v in c.items():
            out[k] = out.get(k, 0) + v
    return {k: v for k, v in out.items() if v != 0}


def csc(c, s):
    return {k: v * s for k, v in c.items() if v * s != 0}


def cmul(a, b):
    out = {}
    for (x1, y1), m in a.items():
        for (x2, y2), n in b.items():
            k = (x1 + x2, y1 + y2)
            out[k] = out.get(k, 0) + m * n
    return {k: v for k, v in out.items() if v != 0}


def cdual(c):
    return {(-x, -y): v for (x, y), v in c.items()}


ONE = {(0, 0): 1}
PP = {(0, 0): 1, (1, 0): -1, (0, 1): -1, (1, 1): 1}      # (1-t1)(1-t2)
T0S = {(-1, 0): 1, (0, -1): 1}
OMEGA_INV = {(-1, -1): 1}


def Qch(lam):
    return {wt(c): 1 for c in cells(lam)}


def Uch(lam):
    return cadd(ONE, csc(cmul(PP, Qch(lam)), -1))


def Tch(lam):
    Q = Qch(lam)
    return cadd(Q, cmul(OMEGA_INV, cdual(Q)), csc(cmul(cdual(PP), cmul(Q, cdual(Q))), -1))


def TZ1(lam, a):
    """T Z_1 at (I_lam > I_{lam+a}, 0), Lemma 3.1(i): T_lam + T_0S + a*conj(U_lam) - 1."""
    return cadd(Tch(lam), T0S, cmul({wt(a): 1}, cdual(Uch(lam))), csc(ONE, -1))


def TZ2(lam, a, b):
    """T Z._2 at flag I_lam > I_{lam+a} > I_{lam+a+b} (a added first = L_2, b second = L_1),
    Lemma 3.1(iii): TZ1(lam+a, b) - U_{lam+a} w^-1 L_2^-1 - 1 + L_1 L_2^-1 w^-1."""
    la = add_cell(lam, a)
    A2 = wt(a)
    B1 = wt(b)
    return cadd(TZ1(la, b),
                csc(cmul(cmul(Uch(la), OMEGA_INV), {(-A2[0], -A2[1]): 1}), -1),
                csc(ONE, -1),
                {(B1[0] - A2[0] - 1, B1[1] - A2[1] - 1): 1})


def TZk(lam, seq):
    """T^vir of Z._k at the flag adding seq[0], seq[1], ... in this order (k >= 2):
    sum of TZ2 over consecutive pairs minus TZ1 of the middle steps (derived fibre product)."""
    states = [lam]
    for c in seq:
        states.append(add_cell(states[-1], c))
    k = len(seq)
    tot = {}
    for j in range(k - 1):
        tot = cadd(tot, TZ2(states[j], seq[j], seq[j + 1]))
    for j in range(1, k - 1):
        tot = cadd(tot, csc(TZ1(states[j], seq[j]), -1))
    return tot


def mono(w, t1, t2):
    return t1 ** w[0] * t2 ** w[1]


def Lam(c, t1, t2):
    if (0, 0) in c:
        raise ZeroDivisionError("trivial weight in " + str(c))
    r = sp.Integer(1)
    for w, m in c.items():
        r *= (1 - 1 / mono(w, t1, t2)) ** m
    return r


# ---------- closed forms ----------
def Aclosed(lam, a, t1, t2):
    q = t1 * t2
    x = mono(wt(a), t1, t2)
    num = sp.Integer(1)
    for r in removable(lam):
        num *= (1 - q * mono(wt(r), t1, t2) / x)
    den = sp.Integer(1)
    for b in addable(lam):
        if b != a:
            den *= (1 - mono(wt(b), t1, t2) / x)
    return num / den


def Bclosed(mu, r, t1, t2):
    """f-coefficient in the basis [O]: f_d|mu> = sum_r r^d B(mu,r) |mu - r>,
    B(mu,r) = -r^-1 prod_{a addable}(1 - q r/a) / prod_{s removable, s != r}(1 - r/s)."""
    q = t1 * t2
    x = mono(wt(r), t1, t2)
    num = sp.Integer(1)
    for a in addable(mu):
        num *= (1 - q * x / mono(wt(a), t1, t2))
    den = sp.Integer(1)
    for s in removable(mu):
        if s != r:
            den *= (1 - x / mono(wt(s), t1, t2))
    return -num / (den * x)


def g_fun(x, t1, t2):
    q = t1 * t2
    return (1 - 1 / x) * (1 - q / x) / ((1 - t1 / x) * (1 - t2 / x))


def zeta(x, t1, t2):
    q = t1 * t2
    return (1 - x * t1) * (1 - x * t2) / ((1 - x) * (1 - x * q))


def hfun(lam, z, t1, t2):
    """h_lam(z) = prod_{u in U_lam} ((1 - u/(q z))/(1 - u/z))^mult  (= wedge(U(q^-1 - 1)/z))."""
    q = t1 * t2
    r = sp.Integer(1)
    for w, m in Uch(lam).items():
        u = mono(w, t1, t2)
        r *= ((1 - u / (q * z)) / (1 - u / z)) ** m
    return r


# ---------- path sums ----------
def paths(lam, k):
    """all sequences of k cells added one at a time to lam; yields (seq, final)."""
    if k == 0:
        yield (), lam
        return
    for a in addable(lam):
        for seq, fin in paths(add_cell(lam, a), k - 1):
            yield (a,) + seq, fin


def base_weight(lam, seq, t1, t2):
    w = sp.Integer(1)
    st = lam
    for c in seq:
        w *= Aclosed(st, c, t1, t2)
        st = add_cell(st, c)
    return w


def pathsum_matrix(cy, k, n, t1, t2):
    """operator K(Hilb^n) -> K(Hilb^{n+k}): sum over paths of cy(y_1..y_k) * base weight,
    y_1 = first added cell character."""
    M = {}
    for lam in partitions(n):
        for seq, fin in paths(lam, k):
            ys = [mono(wt(c), t1, t2) for c in seq]
            v = cy(*ys) * base_weight(lam, seq, t1, t2)
            M[(fin, lam)] = M.get((fin, lam), 0) + v
    return M


def flag_matrix_tvir(d, n, t1, t2):
    """e_{d.} from the T^vir character of Z._k (Prop. A), d = (d_1..d_k) with L_1 = last added.
    coefficient chi^d Lam(T_lam) Lam(T_0S) / Lam(T^vir)."""
    k = len(d)
    M = {}
    for lam in partitions(n):
        for seq, fin in paths(lam, k):
            if k == 1:
                T = TZ1(lam, seq[0])
            else:
                T = TZk(lam, seq)
            # L_i = i-th quotient F_i/F_{i-1}: L_1 = last added, L_k = first added
            mon = sp.Integer(1)
            for i in range(k):
                mon *= mono(wt(seq[k - 1 - i]), t1, t2) ** d[i]
            v = mon * Lam(Tch(lam), t1, t2) * Lam(T0S, t1, t2) / Lam(T, t1, t2)
            M[(fin, lam)] = M.get((fin, lam), 0) + v
    return M


def compose(A, B):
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
        for kk, v in M.items():
            out[kk] = out.get(kk, 0) + c * v
    return out


def maxabs(M):
    return max([abs(sp.nsimplify(v)) for v in M.values()] + [0])
