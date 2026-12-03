"""Exact (rational) checks for the squared-determinant partition study. Standard library only.

A. Reducible 1+2 collapse. For three copies of e_0 and six rays in e_0^perp, the Gram determinant of a
   triple is zero unless it has exactly one copy of e_0 and two planar rays a, b, in which case it equals
   1 - |<q_a, q_b>|^2. Hence exactly 90 of the 280 partitions can carry weight: 15 perfect matchings of the
   planar rays times 3! assignments of the copies, each with weight prod_e (1 - |<q_a,q_b>|^2)^alpha.
B. Z_2 >= Z^2/280 (Cauchy-Schwarz over the 280 partitions) on the same data, and the count 280.
C. COUNTEREXAMPLE to the squared-determinant conjecture. On one exact equal-weight Parseval frame the
   matrix-marginal system with p_2(pi) ~ prod D_T^2 is infeasible for every v >= 13/20 (< 3/4 < t_3).
   Proof data: Hermitian W_i, and for each triple T a Hermitian Y_T and reals t_iT with
   Y_T + t_iT I - W_i >= 0 (i in T). Then every three-outcome measurement X on T with unit-trace effects has
   sum_i tr(W_i X_i) <= h_T := tr Y_T + sum_i t_iT. A feasible table at visibility v gives
   v a + (1 - v) b = sum_T sum_i tr(W_i F_iT) <= sum_T m_T h_T =: c, with a = sum_i tr(W_i P_i),
   b = sum_i tr(W_i)/3, so v <= (c - b)/(a - b) when a > b.
   The exact frame is enclosed by the archived Newton contraction (verify_primal.frame_certificate): its
   projectors lie within operator distance e of rational nominal ones. Each Gram determinant
   D = 1 - sum tr(P_a P_b) + 2 Re tr(P_i P_j P_k) then moves by at most 100 e (in fact 24 e: each pair trace
   by 4 e, the triple trace by 6 e). Masses are bounded by interval arithmetic over the 280 partitions.
"""
from fractions import Fraction as F
from itertools import combinations
import random

class C:
    def __init__(s, re=0, im=0): s.re, s.im = F(re), F(im)
    def __add__(s, o): return C(s.re+o.re, s.im+o.im)
    def __sub__(s, o): return C(s.re-o.re, s.im-o.im)
    def __mul__(s, o): return C(s.re*o.re-s.im*o.im, s.re*o.im+s.im*o.re)
    def conj(s): return C(s.re, -s.im)

def inner(a, b):
    t = C()
    for x, y in zip(a, b): t = t + x.conj()*y
    return t

def gram_det(rays):
    """det of the Gram matrix of the normalised rays, as an exact rational."""
    g = [[inner(a, b) for b in rays] for a in rays]
    d = (g[0][0]*(g[1][1]*g[2][2]-g[1][2]*g[2][1]) - g[0][1]*(g[1][0]*g[2][2]-g[1][2]*g[2][0])
         + g[0][2]*(g[1][0]*g[2][1]-g[1][1]*g[2][0]))
    assert d.im == 0
    return d.re/(g[0][0].re*g[1][1].re*g[2][2].re)

def partitions():
    out = []
    for t in combinations(range(9), 3):
        if t[0] != 0: continue
        rest = sorted(set(range(9)) - set(t))
        for pair in combinations(rest[1:], 2):
            u = (rest[0], *pair); v = tuple(sorted(set(rest) - set(u)))
            out.append((t, u, v))
    return out

def check_reducible(seed):
    rnd = random.Random(seed)
    e0 = [C(0), C(0), C(1)]
    planar = [[C(rnd.randint(-9, 9), rnd.randint(-9, 9)), C(rnd.randint(-9, 9), rnd.randint(-9, 9)), C(0)] for _ in range(6)]
    rays = [e0, e0, e0] + planar
    D = {t: gram_det([rays[i] for i in t]) for t in combinations(range(9), 3)}
    for t, d in D.items():
        axis = sum(1 for i in t if i < 3)
        if axis != 1:
            assert d == 0, (t, d)
        else:
            a, b = [rays[i] for i in t if i >= 3]
            ov = inner(a, b); ov2 = (ov.re*ov.re + ov.im*ov.im)/(inner(a, a).re*inner(b, b).re)
            assert d == 1 - ov2
    P = partitions(); assert len(P) == 280
    structural = [p for p in P if all(sum(1 for i in t if i < 3) == 1 for t in p)]
    assert len(structural) == 90
    for p in P:
        w = D[p[0]]*D[p[1]]*D[p[2]]
        if p not in structural: assert w == 0
    matchings = {}
    for p in structural:
        key = frozenset(frozenset(i for i in t if i >= 3) for t in p)
        matchings.setdefault(key, []).append(D[p[0]]*D[p[1]]*D[p[2]])
    assert len(matchings) == 15 and all(len(v) == 6 and len(set(v)) == 1 for v in matchings.values())
    Z1 = sum(D[p[0]]*D[p[1]]*D[p[2]] for p in P); Z2 = sum((D[p[0]]*D[p[1]]*D[p[2]])**2 for p in P)
    assert 280*Z2 >= Z1*Z1
    return len(matchings)

def psd3(M):
    """Hermitian 3x3 positive semidefinite: all seven principal minors nonnegative (exact)."""
    for i in range(3):
        for j in range(3):
            assert M[i][j].re == M[j][i].re and M[i][j].im == -M[j][i].im
    d = [M[i][i].re for i in range(3)]
    if min(d) < 0: return False
    for i, j in ((0, 1), (0, 2), (1, 2)):
        if d[i]*d[j] - (M[i][j].re**2 + M[i][j].im**2) < 0: return False
    det = (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1]) - M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
           + M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))
    assert det.im == 0
    return det.re >= 0

def check_counterexample(data, rational):
    P, e = rational.frame_certificate(data | {"denom": data["rays_denom"]})
    assert len(P) == 9 and data["alpha"] == 2
    Dn = F(data["witness_denom"])
    mat = lambda tok: [[C(F(a)/Dn, F(b)/Dn) for a, b in row] for row in tok]
    Wm = [mat(x) for x in data["witness"]]; Ym = [mat(x) for x in data["Y"]]
    tv = [[F(x)/Dn for x in row] for row in data["t"]]
    triples = list(combinations(range(9), 3)); assert len(Wm) == 9 and len(Ym) == len(tv) == 84
    conv = lambda z: C(z.re, z.im)
    Pc = [[[conv(z) for z in row] for row in p] for p in P]
    tr = lambda A, B: sum((A[i][j]*B[j][i] for i in range(3) for j in range(3)), C())
    h = []
    for T, Y, t in zip(triples, Ym, tv):
        for k, i in enumerate(T):
            M = [[Y[r][c] - Wm[i][r][c] + (C(t[k]) if r == c else C()) for c in range(3)] for r in range(3)]
            assert psd3(M), (T, i)
        h.append(sum(Y[r][r].re for r in range(3)) + sum(t))
    delta = 100*e
    lo, up = [], []
    for (i, j, k) in triples:
        pair = sum(tr(Pc[x], Pc[y]).re for x, y in ((i, j), (i, k), (j, k)))
        PiPj = [[sum((Pc[i][r][s]*Pc[j][s][c] for s in range(3)), C()) for c in range(3)] for r in range(3)]
        d = 1 - pair + 2*tr(PiPj, Pc[k]).re
        lo.append(max(F(0), d - delta)); up.append(min(F(1), d + delta)); assert d > -delta
    index = {t: n for n, t in enumerate(triples)}
    num = F(0); zlo = F(0); zup = F(0)
    for p in partitions():
        ids = [index[t] for t in p]
        wl = (lo[ids[0]]*lo[ids[1]]*lo[ids[2]])**2; wu = (up[ids[0]]*up[ids[1]]*up[ids[2]])**2
        s_ = h[ids[0]] + h[ids[1]] + h[ids[2]]
        num += (wu if s_ > 0 else wl)*s_; zlo += wl; zup += wu
    assert zlo > 0
    c_up = num/zlo if num > 0 else num/zup
    frob2 = [sum(z.re*z.re + z.im*z.im for row in w for z in row) for w in Wm]
    frob = [F(isqrt_up(x)) for x in frob2]
    a_low = sum(tr(w, p).re for w, p in zip(Wm, Pc)) - 2*e*sum(frob)
    b = sum(w[r][r].re for w in Wm for r in range(3))/3
    assert a_low - b > 0
    bound = (c_up - b)/(a_low - b)
    claimed = F(data["claimed_upper"])
    assert bound < claimed < F(3, 4)
    return bound, e

def isqrt_up(x):
    """Rational upper bound for sqrt(x), x >= 0 rational."""
    from math import isqrt
    s = 10**20
    return F(isqrt((x.numerator*s*s)//x.denominator) + 1, s)

if __name__ == "__main__":
    for seed in range(6): check_reducible(seed)
    print("A. reducible 1+2 collapse: 90 structural partitions = 15 matchings x 6, all other weights zero (6 rational frames)")
    print("B. 280 partitions; 280*Z_2 >= Z_1^2 on the same data")
    import gzip, json, pkgutil, sys
    from pathlib import Path
    try:
        import verify_primal as rational
        raw = pkgutil.get_data("verify_primal", "counterexample.json.gz")
    except ModuleNotFoundError:
        here = Path(__file__).resolve().parent
        sys.path.insert(0, str(here.parent/"qutrit-clock-84-test"/"cert"))
        import verify_primal as rational
        raw = (here/"counterexample.json.gz").read_bytes()
    bound, e = check_counterexample(json.loads(gzip.decompress(raw)), rational)
    print("C. COUNTEREXAMPLE certified: exact tight frame (centre radius %s), squared-determinant law, every feasible v < 13/20; exact bound %.9f" % (e, float(bound)))
    print("ALL EXACT CHECKS PASSED")
