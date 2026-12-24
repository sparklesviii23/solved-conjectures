"""Kac polynomials A_{Q,n}(t) via Hua's formula (exact, rational functions in t).

Hua's formula:
  sum_{pi=(pi^i)} prod_{e:i->j} t^{<pi^i,pi^j>} / prod_i ( t^{<pi^i,pi^i>} b_{pi^i}(t^{-1}) ) X^{|pi|}
      = Exp( sum_{n != 0} A_{Q,n}(t) X^n / (t - 1) )
with <lam,mu> = sum_k lam'_k mu'_k, b_lam(x) = prod_k prod_{j=1}^{m_k(lam)} (1 - x^j),
Exp(f)(t, X) = exp( sum_{r>=1} f(t^r, X^r) / r ).
We invert: A = (t-1) * Log(LHS), Log(F) = sum_r mu(r)/r psi_r(log F).
Tested on Dynkin quivers (A = 1 on positive roots, 0 otherwise) and the Jordan quiver (A_n = t).
"""
import itertools, sys
from sympy import symbols, cancel, factor, Rational, expand, Poly, together, simplify
from sympy.polys.fields import field
from sympy import QQ
from sympy.utilities.iterables import partitions as sym_partitions
from sympy import mobius

K, t = field("t", QQ)


def partitions(n):
    out = []
    for p in sym_partitions(n):
        lam = []
        for k in sorted(p, reverse=True):
            lam += [k] * p[k]
        out.append(tuple(lam))
    return out


def conj(lam):
    if not lam:
        return ()
    return tuple(sum(1 for x in lam if x > k) for k in range(lam[0]))


def pair(lam, mu):
    a, b = conj(lam), conj(mu)
    return sum(x * y for x, y in zip(a, b))


def bfac(lam):
    from collections import Counter
    c = Counter(lam)
    r = K(1)
    for k, m in c.items():
        for j in range(1, m + 1):
            r *= (1 - t ** (-j))
    return r


def kac(I, arrows, N):
    """I: number of vertices; arrows: list of (i,j); N: tuple of max dims. Returns dict n -> A_n(t) (field elt)."""
    box = list(itertools.product(*[range(Ni + 1) for Ni in N]))
    parts = {m: partitions(m) for m in range(max(N) + 1)}
    # LHS coefficients
    L = {}
    for n in box:
        s = K(0)
        for pis in itertools.product(*[parts[ni] for ni in n]):
            e = 0
            for (i, j) in arrows:
                e += pair(pis[i], pis[j])
            for i in range(I):
                e -= pair(pis[i], pis[i])
            den = K(1)
            for i in range(I):
                den *= bfac(pis[i])
            s += t ** e / den
        L[n] = s
    zero = tuple([0] * I)

    def mul(A, B):
        C = {}
        for a, x in A.items():
            for b, y in B.items():
                c = tuple(u + v for u, v in zip(a, b))
                if all(c[k] <= N[k] for k in range(I)):
                    C[c] = C.get(c, K(0)) + x * y
        return C
    # log of L: L = 1 + G
    G = {n: v for n, v in L.items() if n != zero}
    logL = {}
    P = dict(G)
    k = 1
    while P:
        for n, v in P.items():
            logL[n] = logL.get(n, K(0)) + (Rational((-1) ** (k + 1), k)) * v
        P = mul(P, G)
        P = {n: v for n, v in P.items() if v != 0}
        k += 1
    # Log = sum_r mu(r)/r psi_r(logL)
    Lg = {}
    for n in box:
        if n == zero:
            continue
        from math import gcd
        g = 0
        for x in n:
            g = gcd(g, x)
        s = K(0)
        for r in range(1, g + 1):
            if g % r:
                continue
            m = tuple(x // r for x in n)
            if m in logL and mobius(r) != 0:
                f = logL[m]
                # psi_r : t -> t^r
                num, den = f.numer, f.denom
                fr = K(subs_pow(num, r)) / K(subs_pow(den, r))
                s += Rational(mobius(r), r) * fr
        Lg[n] = s
    A = {n: (t - 1) * v for n, v in Lg.items()}
    return A


def subs_pow(p, r):
    # p polynomial in t (ring element); return p(t^r)
    R = p.ring
    x = R.gens[0]
    res = R(0)
    for (e,), c in p.terms():
        res += c * x ** (e * r)
    return res


def show(A):
    out = {}
    for n, v in sorted(A.items()):
        assert v.denom == 1 or v.denom.degree() == 0, (n, v)
        out[n] = v
    return out


if __name__ == "__main__":
    tests = {
        "A1": (1, [], (4,)),
        "A2": (2, [(0, 1)], (3, 3)),
        "A3": (3, [(0, 1), (1, 2)], (2, 2, 2)),
        "Jordan": (1, [(0, 0)], (5,)),
    }
    for name, (I, ar, N) in tests.items():
        A = show(kac(I, ar, N))
        print(name, {n: str(v.as_expr()) for n, v in A.items() if v != 0})
