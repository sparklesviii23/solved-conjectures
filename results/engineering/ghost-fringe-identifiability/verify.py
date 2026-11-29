"""Exact Gaussian-rational and finite-lattice checks for the note."""
from itertools import product
from random import Random
from sympy import I, expand, prod, Poly, symbols, sympify

rng = Random(241128)
t = symbols('t')
fixtures = 0

for q in range(5):
    for m in range(4):
        Z = [I, -I, -1][:m]
        Q = sympify(prod(t - (k - I) for k in range(1, q + 1)))
        assert Poly(Q, t).degree() == q
        P = sum(rng.randint(-4, 4)*t**k for k in range(q + 1))
        c = [1 + I*rng.randint(-4, 4) for _ in Z]
        R = expand(prod((t-z)**(q+1) for z in [1, *Z]))
        p = Poly(R, t)
        d = p.degree()
        assert d == (m+1) * (q+1) and p.nth(0) != 0
        def W(n):
            return expand(P.subs(t, n) + Q.subs(t, n)*sum(
                ck*z**n for ck, z in zip(c, Z))) if hasattr(P, 'subs') else expand(
                    P+Q.subs(t, n)*sum(ck*z**n for ck,z in zip(c,Z)))
        for n in range(6):
            assert expand(sum(p.nth(k)*W(n+k) for k in range(d+1))) == 0
            fixtures += 1

for d in range(1, 11):
    even = set()
    odd = set()
    for x in product((0, 1), repeat=d):
        (odd if sum(x) % 2 else even).add(x)
    assert len(even) == len(odd) == 2**(d-1)
    for j in range(d):
        left = {x[:j] + x[j+1:] for x in even}
        right = {x[:j] + x[j+1:] for x in odd}
        assert left == right
print(f'{fixtures} exact recurrence identities and 55 hypercube projection aliases pass.')
