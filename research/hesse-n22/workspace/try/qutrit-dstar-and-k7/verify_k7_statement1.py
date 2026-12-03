"""Statement 1 for k = 7, with an elementary proof. Standard library only; exact rational arithmetic.

THEOREM. Let A_i = c_i P_i (i = 1..9) be rank-one positive matrices on C^3 with sum_i A_i = I (so sum c_i = 3).
Then some pair {i, j} has lambda_max(A_i + A_j) <= 1/2. Hence the other seven rays, with their inherited weights,
satisfy (1/2) I <= I - A_i - A_j <= I: condition number at most 2. Complex rays are allowed; no interlacing theorem
is used.

PROOF. Write x_ij = tr(P_i P_j). For a pair, S = A_i + A_j has rank at most two, and its two possibly non-zero
eigenvalues l1 >= l2 are the roots of
        h_ij(x) = x^2 - (c_i + c_j) x + c_i c_j (1 - x_ij).
(1) Fix i. Compressing sum_j A_j = I by I - P_i gives sum_{j != i} c_j (1 - x_ij) = tr((I - P_i)(I - c_i P_i)) = 2, and
    sum_{j != i} c_j = 3 - c_i. Therefore
        sum_{j != i} h_ij(1/2) = 8/4 - (8 c_i + 3 - c_i)/2 + 2 c_i = (1 - 3 c_i)/2.
(2) Choose i with the smallest weight: c_i <= 1/3, so the sum in (1) is >= 0 and some j has h_ij(1/2) >= 0, i.e.
        (1/2 - l1)(1/2 - l2) >= 0.
(3) h_ij(c_i) = - c_i c_j x_ij <= 0, so c_i lies between the roots: l2 <= c_i <= 1/3 < 1/2.
(4) From (2) and (3): 1/2 - l2 > 0, hence 1/2 - l1 >= 0.                                                    QED

Averaged form (not needed for the proof): over the 36 pairs, the mean of det(x I - S) is x (x - 1/2)(x - 1/6).

WHAT THIS SCRIPT CHECKS
A. The identities in (1) and (3), exactly, on the Hesse SIC (in Q(sqrt(-3))) and on a rational frame with unequal
   weights; the averaged polynomial x^3 - (2/3) x^2 + x/12 on both; and the algebra of (1) as a polynomial identity.
B. The constructive rule: with i a smallest-weight index, a j with h_ij(1/2) >= 0 exists and A_i + A_j <= (1/2) I holds
   (all principal minors of (1/2) I - S non-negative), on both frames and on reweighted variants of the rational frame.
C. Sharpness of the constant: on Hesse every pair has lambda_max(A_i + A_j) = 1/2 exactly.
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
def real(z): assert z.b == 0; return z.a
def proj(r):
    n = sum(((z*z.conj()).a for z in r), F(0))
    return [[r[a]*r[b].conj()*K(1/n) for b in range(3)] for a in range(3)]
def tr2(A, B): return real(sum((A[i][j]*B[j][i] for i in range(3) for j in range(3)), K()))


def psd(M):
    d = [real(M[i][i]) for i in range(3)]
    if min(d) < 0: return False
    for i, j in ((0, 1), (0, 2), (1, 2)):
        if d[i]*d[j] - real(M[i][j]*M[j][i]) < 0: return False
    det = real(M[0][0]*(M[1][1]*M[2][2] - M[1][2]*M[2][1]) - M[0][1]*(M[1][0]*M[2][2] - M[1][2]*M[2][0]) + M[0][2]*(M[1][0]*M[2][1] - M[1][1]*M[2][0]))
    return det >= 0


def check_frame(P, c, name):
    n = 9
    tot = [[sum((kk(c[i])*P[i][a][b] for i in range(n)), K()) for b in range(3)] for a in range(3)]
    assert all(tot[a][b] == (1 if a == b else 0) for a in range(3) for b in range(3)), name
    x = [[tr2(P[i], P[j]) for j in range(n)] for i in range(n)]
    # identities of step (1) and (3)
    for i in range(n):
        assert sum(c[j]*(1 - x[i][j]) for j in range(n) if j != i) == 2
        s = sum(F(1, 4) - (c[i] + c[j])/2 + c[i]*c[j]*(1 - x[i][j]) for j in range(n) if j != i)
        assert s == (1 - 3*c[i])/2
        for j in range(n):
            if j != i: assert c[i]**2 - (c[i] + c[j])*c[i] + c[i]*c[j]*(1 - x[i][j]) == -c[i]*c[j]*x[i][j]
    # averaged polynomial over the 36 pairs: e1 = 2/3, e2 = 1/12, e3 = 0
    e1 = sum(c[i] + c[j] for i, j in combinations(range(n), 2)); e2 = sum(c[i]*c[j]*(1 - x[i][j]) for i, j in combinations(range(n), 2))
    assert (e1/36, e2/36) == (F(2, 3), F(1, 12))
    # constructive rule
    i = min(range(n), key=lambda k: c[k]); assert c[i] <= F(1, 3)
    good = [j for j in range(n) if j != i and F(1, 4) - (c[i] + c[j])/2 + c[i]*c[j]*(1 - x[i][j]) >= 0]
    assert good, name
    for j in good:
        M = [[(K(F(1, 2)) if a == b else K()) - kk(c[i])*P[i][a][b] - kk(c[j])*P[j][a][b] for b in range(3)] for a in range(3)]
        assert psd(M), (name, i, j)
    return i, good


def frames():
    w = K(F(-1, 2), F(1, 2)); hes = []
    for j in range(3):
        for k in range(3):
            base = [K(0), K(1), -(K(1) if k == 0 else (w if k == 1 else w*w))]
            hes.append(proj([base[(col - j) % 3] for col in range(3)]))
    yield "Hesse", hes, [F(1, 3)]*9
    U = ([[1, 0, 0], [0, 1, 0], [0, 0, 1]], [[1, 2, 2], [2, 1, -2], [2, -2, 1]], [[3, -4, 0], [4, 3, 0], [0, 0, 5]])
    P = [proj([K(M[r][col]) for r in range(3)]) for M in U for col in range(3)]
    for wts in ((F(1, 2), F(1, 3), F(1, 6)), (F(1, 3), F(1, 3), F(1, 3)), (F(9, 10), F(1, 20), F(1, 20)), (F(1, 100), F(1, 100), F(49, 50)), (F(2, 5), F(2, 5), F(1, 5))):
        assert sum(wts) == 1
        yield "three rational bases, weights %s" % (tuple(str(q) for q in wts),), P, [wts[b] for b in range(3) for _ in range(3)]


def algebra():
    for c in (F(0), F(1, 7), F(1, 3), F(2, 5), F(1), F(5, 2)):
        assert 8*F(1, 4) - (8*c + 3 - c)/2 + 2*c == (1 - 3*c)/2
    # x (x - 1/2)(x - 1/6) = x^3 - (2/3) x^2 + x/12
    for x in (F(0), F(1, 5), F(1, 2), F(2), F(-3, 7)):
        assert x*(x - F(1, 2))*(x - F(1, 6)) == x**3 - F(2, 3)*x**2 + x/12


def hesse_sharp():
    name, P, c = next(frames())
    for i, j in combinations(range(9), 2):
        x = tr2(P[i], P[j]); assert x == F(1, 4)
        # h(1/2) = 1/4 - 1/3 + (1/9)(3/4) = 0: 1/2 is an eigenvalue of every pair sum, and the other is 1/6
        assert F(1, 4) - F(1, 3) + F(1, 9)*(1 - x) == 0 and F(2, 3) - F(1, 2) == F(1, 6)


if __name__ == "__main__":
    algebra()
    for name, P, c in frames():
        i, good = check_frame(P, c, name)
        print("%-58s smallest weight %s at index %d; %d partner(s) with A_i + A_j <= I/2" % (name, c[i], i, len(good)))
    hesse_sharp(); print("Hesse: every pair has eigenvalues 1/2 and 1/6, so the constant 1/2 is attained")
    print("ALL EXACT CHECKS PASSED: identities (1), (3), the averaged polynomial x(x - 1/2)(x - 1/6), and the constructive rule")
