"""Exact checks for the v = 3/4 counterexample system. Standard library only.

SYSTEM (nine labels, visibility v). Unknowns: X_i, L_i (3x3 complex), Hermitian H_T and reals d_Ti for the 84
triples, slack factors. With E_i = X_i X_i^*, A_i = L_i L_i^*, s_i = tr A_i, B_i = (1 - v) s_i I/3 - A_i:
  (N)  sum_i E_i = I                       (C)  L_i^* X_i = 0
  (K)  v s_i - 1 = sigma_i^2                               9 constant assignments
  (P)  v s_i I + B_i - B_j - I = C_ij C_ij^*               72 ordered repeated-label pairs
  (T)  H_T + d_Ti I - B_i = C_Ti C_Ti^*,  sum_i d_Ti = 0,  -tr H_T - 1 = tau_T^2      84 triples
A real solution is a POVM E together with costs for which every labelled orthonormal basis scores at most -1
on B while the depolarised POVM scores -v sum tr(A_i E_i) = 0: a counterexample at visibility v.

CONTROL A (feasible side, v = 4/5). Hesse SIC, A_i = I - P_i. Exact data in Q(sqrt(-3)) satisfy (N), (C) and the
semidefinite forms of (K), (P), (T) with margin delta = 1/100; multiplying A, H, d by 100 gives margin one, and
positive semidefinite slacks factor as C C^*. Exercises all three assignment families on all 84 + 72 + 9 patterns.

CONTROL B (infeasible side, any v < 1, in particular v = 3/4). Restricted system: all A_i diagonal in one basis,
and only the 729 labelled assignments of that basis are used. Exact real-Nullstellensatz identity
    -1 = SOS + sum_alpha (-w_alpha) f_alpha + (-1) c + sum_r q_r g_r
with g_r = sum_i x_ir^2 - 1, c = sum_{i,r} l_ir^2 x_ir^2, f_alpha = sum_r (s_{i_r}(1-v)/3 - l_{i_r r}^2) + 1 + t_alpha^2,
w_alpha = prod_r x_{i_r r}^2. Verified as a polynomial identity in 27 + 27 + 729 variables.

SIZE. Counts of real unknowns and equations of the full system, and of degree-two monomials.
"""
from fractions import Fraction as F
from itertools import combinations, permutations, product
import json


# ---------------------------------------------------------------- Q(sqrt(-3)) arithmetic
class K:
    __slots__ = ("a", "b")                       # a + b*sqrt(-3)

    def __init__(s, a=0, b=0): s.a, s.b = F(a), F(b)
    def __add__(s, o): o = kk(o); return K(s.a + o.a, s.b + o.b)
    __radd__ = __add__
    def __sub__(s, o): o = kk(o); return K(s.a - o.a, s.b - o.b)
    def __rsub__(s, o): return kk(o) - s
    def __neg__(s): return K(-s.a, -s.b)
    def __mul__(s, o): o = kk(o); return K(s.a*o.a - 3*s.b*o.b, s.a*o.b + s.b*o.a)
    __rmul__ = __mul__
    def conj(s): return K(s.a, -s.b)
    def __eq__(s, o): o = kk(o); return s.a == o.a and s.b == o.b
    def real(s): assert s.b == 0; return s.a


def kk(x): return x if isinstance(x, K) else K(x)
def madd(A, B): return [[A[i][j] + B[i][j] for j in range(3)] for i in range(3)]
def msub(A, B): return [[A[i][j] - B[i][j] for j in range(3)] for i in range(3)]
def mscale(c, A): return [[kk(c)*A[i][j] for j in range(3)] for i in range(3)]
def mmul(A, B): return [[sum((A[i][k]*B[k][j] for k in range(3)), K()) for j in range(3)] for i in range(3)]
def eye(c=1): return [[K(c) if i == j else K() for j in range(3)] for i in range(3)]
def tr(A): return (A[0][0] + A[1][1] + A[2][2]).real()


def psd(M):
    """Hermitian 3x3 over Q(sqrt(-3)) is positive semidefinite: all seven principal minors >= 0."""
    for i in range(3):
        for j in range(3): assert M[i][j] == M[j][i].conj()
    d = [M[i][i].real() for i in range(3)]
    if min(d) < 0: return False
    for i, j in ((0, 1), (0, 2), (1, 2)):
        if d[i]*d[j] - (M[i][j]*M[j][i]).real() < 0: return False
    det = (M[0][0]*(M[1][1]*M[2][2] - M[1][2]*M[2][1]) - M[0][1]*(M[1][0]*M[2][2] - M[1][2]*M[2][0])
           + M[0][2]*(M[1][0]*M[2][1] - M[1][1]*M[2][0]))
    return det.real() >= 0


def control_A(data):
    v = F(4, 5); delta = F(1, 100)
    w = K(F(-1, 2), F(1, 2))                                   # omega
    rays = []
    for j in range(3):
        for k in range(3):
            base = [K(0), K(1), -(w if k == 1 else (w*w if k == 2 else K(1)))]
            rays.append([base[(c - j) % 3] for c in range(3)])
    P = [[[r[a]*r[b].conj()*K(F(1, 2)) for b in range(3)] for a in range(3)] for r in rays]
    for p in P:
        assert mmul(p, p) == p and tr(p) == 1
    E = [mscale(F(1, 3), p) for p in P]
    total = E[0]
    for e in E[1:]: total = madd(total, e)
    assert total == eye()                                       # (N)
    A = [msub(eye(), p) for p in P]
    zero = [[K()]*3 for _ in range(3)]
    assert all(mmul(a, e) == zero for a, e in zip(A, E))        # (C): A_i E_i = 0
    s = [tr(a) for a in A]; assert all(x == 2 for x in s)
    B = [msub(eye((1 - v)*si/3), a) for si, a in zip(s, A)]
    assert all(v*si >= delta for si in s)                       # (K)
    for i, j in permutations(range(9), 2):                      # (P)
        assert psd(msub(madd(eye(v*s[i]), msub(B[i], B[j])), eye(delta)))
    Dn = F(data["denom"]); triples = list(combinations(range(9), 3)); assert len(data["roofs"]) == 84
    worst = None
    for T, roof in zip(triples, data["roofs"]):                 # (T)
        H = [[K(F(a)/Dn, F(b)/Dn) for a, b in row] for row in roof["H"]]
        d = [F(x)/Dn for x in roof["d"]]; assert sum(d) == 0
        for k, i in enumerate(T):
            assert psd(msub(madd(H, eye(d[k])), B[i])), (T, i)
        t = tr(H); assert t <= -delta
        worst = t if worst is None or t > worst else worst
    return delta, worst


# ---------------------------------------------------------------- sparse polynomials over Q
def pmul(p, q):
    out = {}
    for m1, c1 in p.items():
        for m2, c2 in q.items():
            e = dict(m1)
            for var, k in m2: e[var] = e.get(var, 0) + k
            m = tuple(sorted(e.items())); out[m] = out.get(m, 0) + c1*c2
    return {m: c for m, c in out.items() if c != 0}


def padd(*ps, coeffs=None):
    out = {}
    for n, p in enumerate(ps):
        c0 = 1 if coeffs is None else coeffs[n]
        for m, c in p.items(): out[m] = out.get(m, 0) + c0*c
    return {m: c for m, c in out.items() if c != 0}


def var(name, power=1, coeff=1): return {((name, power),): F(coeff)}
ONE = {(): F(1)}


def control_B(n, v):
    alpha = (1 - v)/3
    x2 = {(i, r): var(("x", i, r), 2) for i in range(n) for r in range(3)}
    l2 = {(i, r): var(("l", i, r), 2) for i in range(n) for r in range(3)}
    s = {i: padd(*[l2[i, r] for r in range(3)]) for i in range(n)}
    N = [padd(*[x2[i, r] for i in range(n)]) for r in range(3)]
    g = [padd(N[r], ONE, coeffs=[1, -1]) for r in range(3)]
    U = [padd(*[pmul(s[i], x2[i, r]) for i in range(n)], coeffs=[alpha]*n) for r in range(3)]
    Cr = [padd(*[pmul(l2[i, r], x2[i, r]) for i in range(n)]) for r in range(3)]
    c = padd(*Cr)
    V = [padd(U[r], Cr[r], coeffs=[1, -1]) for r in range(3)]
    # sum_alpha w_alpha f_alpha, and the slack sum of squares sum_alpha w_alpha t_alpha^2
    wf = {}; sos_t = {}
    for a in product(range(n), repeat=3):
        w = pmul(pmul(x2[a[0], 0], x2[a[1], 1]), x2[a[2], 2])
        t2 = var(("t",) + a, 2)
        f = padd(*[s[a[r]] for r in range(3)], *[l2[a[r], r] for r in range(3)], ONE, t2,
                 coeffs=[alpha]*3 + [-1]*3 + [1, 1])
        for m, co in pmul(w, f).items(): wf[m] = wf.get(m, 0) + co
        for m, co in pmul(w, t2).items(): sos_t[m] = sos_t.get(m, 0) + co
    sos = padd(*U, sos_t)                       # every term is a positive multiple of a squared monomial
    assert all(co > 0 and all(k % 2 == 0 for _, k in m) for m, co in sos.items())
    q = [padd(pmul(N[1], N[2]), pmul(N[2], V[1]), pmul(N[1], V[2])),
         padd(N[2], pmul(N[2], V[0]), V[2]),
         padd(ONE, V[0], V[1])]
    # claim: -1 = sos - wf - c + sum_r q_r g_r   <=>   1 + sos - wf - c + sum_r q_r g_r == 0
    lhs = padd(ONE, sos, wf, c, *[pmul(q[r], g[r]) for r in range(3)], coeffs=[1, 1, -1, -1, 1, 1, 1])
    # wf = sum_r M_r V_r + N1 N2 N3 + sos_t, so 1 + sos - wf - c = -(N1 N2 N3 - 1) - sum_r (M_r - 1) V_r = -sum_r q_r g_r
    assert lhs == {}, len(lhs)
    return len(wf), len(sos)


def sizes():
    labels, tri, pairs = 9, 84, 72
    unknowns = {"X_i (3x3 complex)": 18*labels, "L_i (3x3 complex)": 18*labels, "sigma_i": labels,
                "C_ij (3x3 complex)": 18*pairs, "H_T (Hermitian)": 9*tri, "d_Ti": 3*tri,
                "C_Ti (3x3 complex)": 18*3*tri, "tau_T": tri}
    equations = {"(N) Hermitian 3x3": 9, "(C) complex 3x3 per label": 18*labels, "(K)": labels,
                 "(P) Hermitian 3x3 per pair": 9*pairs, "(T) Hermitian 3x3 per slot": 9*3*tri,
                 "(T) sum d = 0": tri, "(T) trace": tri}
    nv = sum(unknowns.values()); ne = sum(equations.values())
    mono2 = (nv + 2)*(nv + 1)//2
    return unknowns, equations, nv, ne, mono2


if __name__ == "__main__":
    import pkgutil, sys
    from pathlib import Path
    try:
        raw = pkgutil.get_data("__main__", "hesse_four_fifths.json")
    except Exception:
        raw = None
    if raw is None:
        raw = (Path(__file__).resolve().parent/"hesse_four_fifths.json").read_bytes()
    delta, worst = control_A(json.loads(raw))
    print("CONTROL A (v = 4/5, feasible): Hesse with A_i = I - P_i satisfies (N), (C), 9 constants, 72 pairs, 84 triples"
          " with margin delta = %s; largest tr H_T = %.9f. The polynomial system at 4/5 has a real solution." % (delta, float(worst)))
    for n in (2, 3, 9):
        a, b = control_B(n, F(3, 4))
        print("CONTROL B (v = 3/4, infeasible, commuting costs): identity -1 = SOS + sum q_j f_j verified for %d labels"
              " (%d monomials in sum w f, %d squared monomials)" % (n, a, b))
    unknowns, equations, nv, ne, mono2 = sizes()
    print("SIZE: %d real unknowns, %d real quadratic equations; monomials of degree <= 2: %d" % (nv, ne, mono2))
    print("ALL EXACT CHECKS PASSED")
