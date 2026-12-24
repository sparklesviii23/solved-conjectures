"""Closed forms of A_{Q,n}(1) for |n| = 3, symbolic in the numbers of arrows, from Hua's formula.

Vertex 0 has g loops, vertex 1 has h loops, m = (#arrows 0->1) + (#arrows 1->0).
Hua's formula (see kac.py) only involves t^{g <p0,p0> + m <p0,p1> + h <p1,p1> - <p0,p0> - <p1,p1>};
we write G = t^g, M = t^m, H = t^h, and the Adams operation psi_r sends t, G, M, H to their r-th powers.
A_n(t) = (t - 1) * [Log LHS]_n is then a rational function of t, G, M, H; we put t = 1 + e,
G = (1+e)^g, ... and expand in e to get A_n(1) as a function of the symbols g, m, h.
Checked against kac.py for numerical g, m, h.
"""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sympy import symbols, Rational, series, simplify, expand, factor, Function, S, together, cancel, limit
from kac import partitions, pair

t, G, M, H, e, g, m, h = symbols('t G M H e g m h')


def bfac(lam):
    from collections import Counter
    r = S(1)
    for k, mult in Counter(lam).items():
        for j in range(1, mult + 1):
            r *= (1 - t ** (-j))
    return r


def lhs_coeff(n):
    s = S(0)
    for p0 in partitions(n[0]):
        for p1 in partitions(n[1]):
            s += (G ** pair(p0, p0) * M ** pair(p0, p1) * H ** pair(p1, p1)
                  * t ** (-pair(p0, p0) - pair(p1, p1)) / (bfac(p0) * bfac(p1)))
    return s


def psi(expr, r):
    return expr.subs({t: t ** r, G: G ** r, M: M ** r, H: H ** r}, simultaneous=True)


def A_symbolic(N):
    box = [n for n in itertools.product(range(N[0] + 1), range(N[1] + 1)) if n != (0, 0)]
    L = {n: lhs_coeff(n) for n in box}
    # log(1 + sum L_n X^n) up to box
    def mul(A, B):
        C = {}
        for a, x in A.items():
            for b, y in B.items():
                c = (a[0] + b[0], a[1] + b[1])
                if c[0] <= N[0] and c[1] <= N[1]:
                    C[c] = C.get(c, 0) + x * y
        return C
    logL = {}
    P = dict(L)
    k = 1
    while P:
        for n, v in P.items():
            logL[n] = logL.get(n, 0) + Rational((-1) ** (k + 1), k) * v
        P = mul(P, L)
        k += 1
    from math import gcd
    from sympy import mobius
    A = {}
    for n in box:
        d = gcd(n[0], n[1])
        s = S(0)
        for r in range(1, d + 1):
            if d % r == 0 and mobius(r) != 0:
                s += Rational(mobius(r), r) * psi(logL[(n[0] // r, n[1] // r)], r)
        A[n] = (t - 1) * s
    return A


def at_one(expr, order=6):
    f = expr.subs({G: (1 + e) ** g, M: (1 + e) ** m, H: (1 + e) ** h, t: 1 + e}, simultaneous=True)
    ser = series(f, e, 0, 1).removeO()
    return factor(simplify(ser.subs(e, 0)))


if __name__ == "__main__":
    A = A_symbolic((3, 1))
    for n in [(1, 0), (2, 0), (3, 0), (1, 1), (2, 1)]:
        a1 = at_one(A[n])
        print(n, "A_n(1) =", a1, flush=True)
