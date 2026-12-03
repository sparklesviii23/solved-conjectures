"""Exact checks for the kappa-bridge note. Standard library only.

HESSE FIVE-SUBSETS. For each of the 72 five-subsets of the Hesse SIC that contain exactly one affine line of
F_3^2, the weights 1 on the three rays of the line and 2 on the other two give
    S = sum_a w_a P_a   with   (3/2) I <= S <= 4 I,   and both bounds attained (det(S - (3/2) I) = det(4 I - S) = 0),
so lambda_max(S)/lambda_min(S) = 8/3 exactly and kappa*(Q) <= 8/3. Arithmetic in Q(sqrt(-3)).
(That 8/3 is optimal for these subsets, and that no nine-ray cone does worse, are floating-point observations.)
"""
from fractions import Fraction as F
from itertools import combinations


class K:                                             # a + b sqrt(-3)
    __slots__ = ("a", "b")
    def __init__(s, a=0, b=0): s.a, s.b = F(a), F(b)
    def __add__(s, o): o = kk(o); return K(s.a + o.a, s.b + o.b)
    __radd__ = __add__
    def __sub__(s, o): o = kk(o); return K(s.a - o.a, s.b - o.b)
    def __neg__(s): return K(-s.a, -s.b)
    def __mul__(s, o): o = kk(o); return K(s.a*o.a - 3*s.b*o.b, s.a*o.b + s.b*o.a)
    __rmul__ = __mul__
    def conj(s): return K(s.a, -s.b)
    def __eq__(s, o): o = kk(o); return s.a == o.a and s.b == o.b


def kk(x): return x if isinstance(x, K) else K(x)


def minors(M):
    """principal minors of a Hermitian 3x3 over Q(sqrt(-3)); returns (all >= 0, determinant)."""
    for i in range(3):
        for j in range(3): assert M[i][j] == M[j][i].conj()
    d = [M[i][i] for i in range(3)]; assert all(x.b == 0 for x in d)
    ok = all(x.a >= 0 for x in d)
    for i, j in ((0, 1), (0, 2), (1, 2)):
        m = d[i]*d[j] - M[i][j]*M[j][i]; assert m.b == 0; ok = ok and m.a >= 0
    det = (M[0][0]*(M[1][1]*M[2][2] - M[1][2]*M[2][1]) - M[0][1]*(M[1][0]*M[2][2] - M[1][2]*M[2][0])
           + M[0][2]*(M[1][0]*M[2][1] - M[1][1]*M[2][0]))
    assert det.b == 0
    return ok and det.a >= 0, det.a


def main():
    w = K(F(-1, 2), F(1, 2)); rays = []; pts = []
    for j in range(3):
        for k in range(3):
            base = [K(0), K(1), -(K(1) if k == 0 else (w if k == 1 else w*w))]
            rays.append([base[(c - j) % 3] for c in range(3)]); pts.append((j, k))
    P = [[[r[a]*r[b].conj()*K(F(1, 2)) for b in range(3)] for a in range(3)] for r in rays]
    # dependent triples of the Hesse SIC: Gram determinant zero
    def gram_det(T):
        g = [[sum((rays[a][c].conj()*rays[b][c] for c in range(3)), K())*K(F(1, 2)) for b in T] for a in T]
        d = (g[0][0]*(g[1][1]*g[2][2] - g[1][2]*g[2][1]) - g[0][1]*(g[1][0]*g[2][2] - g[1][2]*g[2][0]) + g[0][2]*(g[1][0]*g[2][1] - g[1][1]*g[2][0]))
        assert d.b == 0; return d.a
    lines = [T for T in combinations(range(9), 3) if gram_det(T) == 0]
    assert len(lines) == 12 and all(gram_det(T) == F(3, 8) for T in combinations(range(9), 3) if T not in lines)
    count = 0
    for S in combinations(range(9), 5):
        inside = [T for T in lines if set(T) <= set(S)]
        if len(inside) != 1: continue
        wt = {i: (1 if i in inside[0] else 2) for i in S}
        Sm = [[sum((wt[i]*P[i][a][b] for i in S), K()) for b in range(3)] for a in range(3)]
        lo = [[Sm[a][b] - (K(F(3, 2)) if a == b else K()) for b in range(3)] for a in range(3)]
        hi = [[(K(4) if a == b else K()) - Sm[a][b] for b in range(3)] for a in range(3)]
        ok1, d1 = minors(lo); ok2, d2 = minors(hi)
        assert ok1 and ok2 and d1 == 0 and d2 == 0
        count += 1
    assert count == 72
    two = sum(1 for S in combinations(range(9), 5) if sum(1 for T in lines if set(T) <= set(S)) == 2)
    assert two == 54 and count + two == 126
    print("Hesse: 12 dependent triples; 72 five-subsets contain exactly one, 54 contain two.")
    print("On each of the 72, weights (1,1,1,2,2) give (3/2) I <= S <= 4 I with both bounds attained: kappa* <= 8/3 exactly.")
    print("ALL EXACT CHECKS PASSED")


if __name__ == "__main__":
    main()
