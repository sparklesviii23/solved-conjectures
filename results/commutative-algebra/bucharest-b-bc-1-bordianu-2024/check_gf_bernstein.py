"""Independent second check re-certification of (A') and (B') of proof_gf.md.

No sympy: polynomials in (r,c) are dicts {(i,j): Fraction}, built by exact
multiplication. On a box [a1,b1]x[a2,b2] the polynomial is re-expanded in
x,y in [0,1] (r = a1+h1 x, c = a2+h2 y) and converted to tensor Bernstein
form of degree (n1,n2) = (total degree in r, total degree in c) of the
original polynomial (degree elevation is harmless: the coefficients stay
valid bounds). Box accepted iff all Bernstein coefficients are >= 0.
Boxes are split uniformly into a grid first (so the test does not rely on
the original adaptive scheme), then bisected if needed.

Also checks the Bernstein routine itself: corner coefficients equal corner
values, and the min coefficient is <= the min over a sample grid.
"""
from fractions import Fraction as Fr
from math import comb
import sys

def mul(A, B):
    out = {}
    for (i, j), u in A.items():
        for (k, l), v in B.items():
            key = (i + k, j + l)
            out[key] = out.get(key, 0) + u * v
    return {k: v for k, v in out.items() if v != 0}

def add(A, B, s=1):
    out = dict(A)
    for k, v in B.items():
        out[k] = out.get(k, 0) + s * v
    return {k: v for k, v in out.items() if v != 0}

def pw(A, e):
    out = {(0, 0): Fr(1)}
    for _ in range(e):
        out = mul(out, A)
    return out

def const(a): return {(0, 0): Fr(a)}
R = {(1, 0): Fr(1)}
Cc = {(0, 1): Fr(1)}
P = {(0, 0): Fr(1), (2, 0): Fr(1), (1, 1): Fr(2)}
Q = {(0, 0): Fr(1), (2, 0): Fr(-1), (4, 0): Fr(1), (1, 1): Fr(2), (3, 1): Fr(2), (2, 2): Fr(4)}
one_minus_r_sq = {(0, 0): Fr(1), (1, 0): Fr(-2), (2, 0): Fr(1)}

def evalp(A, rv, cv):
    return sum(v * rv**i * cv**j for (i, j), v in A.items())

# P, Q against complex arithmetic at exact rational points via cos/sin from Pythagorean triples
for (p_, q_, h_) in [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25)]:
    for sgn in (1, -1):
        cth, sth = Fr(sgn * p_, h_), Fr(q_, h_)
        for rv in (Fr(1, 3), Fr(1, 2), Fr(9, 10)):
            wr, wi = rv * cth, rv * sth
            # |1+w|^2
            assert (1 + wr)**2 + wi**2 == evalp(P, rv, cth)
            # w^2
            w2r, w2i = wr*wr - wi*wi, 2*wr*wi
            assert (1 + wr + w2r)**2 + (wi + w2i)**2 == evalp(Q, rv, cth)

def to_box(A, a1, h1, a2, h2):
    """Coefficients of A(a1+h1 x, a2+h2 y) as dict over (x,y) degrees."""
    out = {}
    for (i, j), v in A.items():
        for s in range(i + 1):
            cs = comb(i, s) * a1**(i - s) * h1**s
            if cs == 0: continue
            for t in range(j + 1):
                ct = comb(j, t) * a2**(j - t) * h2**t
                if ct == 0: continue
                key = (s, t)
                out[key] = out.get(key, 0) + v * cs * ct
    return out

def bern(A, n1, n2):
    B = [[Fr(0)] * (n2 + 1) for _ in range(n1 + 1)]
    for (i, j), v in A.items():
        if v == 0: continue
        # x^i y^j = sum_{I>=i, J>=j} [C(I,i)/C(n1,i)] [C(J,j)/C(n2,j)] B_I B_J
        for I in range(i, n1 + 1):
            fi = Fr(comb(I, i), comb(n1, i))
            for J in range(j, n2 + 1):
                B[I][J] += v * fi * Fr(comb(J, j), comb(n2, j))
    return B

def degs(A):
    return max(i for i, j in A), max(j for i, j in A)

def box_ok(A, n1, n2, a1, b1, a2, b2):
    B = bern(to_box(A, a1, b1 - a1, a2, b2 - a2), n1, n2)
    return min(min(row) for row in B)

def certify(A, a1, b1, a2, b2, grid=(4, 8), maxdepth=14):
    n1, n2 = degs(A)
    stack = []
    g1, g2 = grid
    for u in range(g1):
        for v in range(g2):
            stack.append((a1 + (b1 - a1) * Fr(u, g1), a1 + (b1 - a1) * Fr(u + 1, g1),
                          a2 + (b2 - a2) * Fr(v, g2), a2 + (b2 - a2) * Fr(v + 1, g2), 0))
    nbox = 0; area = Fr(0); worst = None
    while stack:
        x0, x1, y0, y1, d = stack.pop()
        mn = box_ok(A, n1, n2, x0, x1, y0, y1)
        if mn >= 0:
            nbox += 1; area += (x1 - x0) * (y1 - y0)
            worst = mn if worst is None else min(worst, mn)
            continue
        if d >= maxdepth:
            return False, nbox, (x0, x1, y0, y1)
        xm, ym = (x0 + x1) / 2, (y0 + y1) / 2
        stack += [(x0, xm, y0, ym, d + 1), (xm, x1, y0, ym, d + 1),
                  (x0, xm, ym, y1, d + 1), (xm, x1, ym, y1, d + 1)]
    assert area == (b1 - a1) * (b2 - a2), 'boxes do not tile the domain'
    return True, nbox, worst

# self-test of the Bernstein routine on a random-ish polynomial
T = add(mul(pw(Q, 2), const(Fr(7, 5))), pw(P, 3), -1)
n1, n2 = degs(T)
B = bern(to_box(T, Fr(1, 7), Fr(2, 7), Fr(-1), Fr(2)), n1, n2)
assert B[0][0] == evalp(T, Fr(1, 7), Fr(-1)) and B[n1][n2] == evalp(T, Fr(3, 7), Fr(1))
assert B[n1][0] == evalp(T, Fr(3, 7), Fr(-1)) and B[0][n2] == evalp(T, Fr(1, 7), Fr(1))
gmin = min(evalp(T, Fr(1, 7) + Fr(2, 7) * Fr(u, 10), Fr(-1) + Fr(2) * Fr(v, 10)) for u in range(11) for v in range(11))
assert min(min(r) for r in B) <= gmin

ok = True
# (A'): Q^beta (1 - 3 r^2 - r (1-c)) - P^{1+beta} (1-r)^2 >= 0 on [0,1/10]x[-1,1]
fac = {(0, 0): Fr(1), (2, 0): Fr(-3), (1, 0): Fr(-1), (1, 1): Fr(1)}
for beta in (1, 2):
    N = add(mul(pw(Q, beta), fac), mul(pw(P, 1 + beta), one_minus_r_sq), -1)
    assert all(i >= 1 for (i, j) in N), 'r does not divide N'
    M = {(i - 1, j): v for (i, j), v in N.items()}
    res = certify(M, Fr(0), Fr(1, 10), Fr(-1), Fr(1))
    print("(A') beta=%d:" % beta, res[0], res[1], 'boxes'); ok &= res[0]

INTERVALS = [('1/10', '3/25', '17/1000'), ('3/25', '3/20', '23/1000'), ('3/20', '1/5', '35/1000'),
             ('1/5', '1/4', '62/1000'), ('1/4', '3/10', '95/1000'), ('3/10', '7/20', '11/100'),
             ('7/20', '2/5', '12/100'), ('2/5', '9/20', '11/100'), ('9/20', '51/100', '9/100')]
prev = Fr(1, 10)
for a, b, s in INTERVALS:
    a, b, s = Fr(a), Fr(b), Fr(s)
    assert a == prev; prev = b
    for beta in (1, 2):
        N = add(mul(pw(Q, beta), const(1 - 2 * s)), mul(pw(P, 1 + beta), one_minus_r_sq), -1)
        res = certify(N, a, b, Fr(-1), Fr(1))
        print("(B') r in [%s,%s] sigma=%s beta=%d:" % (a, b, s, beta), res[0], res[1], 'boxes'); ok &= res[0]
assert prev == Fr(51, 100)
print('INDEPENDENT RECERTIFICATION:', 'PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)
