"""Finite rational checks of the reductions. See paper.tex for the inequalities."""
from fractions import Fraction as Q
from itertools import product

if not __debug__:
    raise RuntimeError("Run without -O.")

count = 0
for i, j in product(range(-31, 32), range(-32, 33)):
    x, y = Q(i, 32), Q(j, 32)
    den = 1+x*y
    # Second derivative of (1-x^2)y^2/(1+xy) by the product rule.
    second = y*y*(-2/den + 4*x*y/den**2 + 2*(1-x*x)*y*y/den**3)
    assert second == -2*y*y*(1-y*y)/den**3 <= 0
    plus = (1+x)*(1+y)
    minus = (1-x)*(1-y)
    assert (plus+minus)/2 == den
    assert (plus-minus)/(plus+minus) == (x+y)/den
    count += 1
print(count, "curvature and posterior identities passed.")
for i in range(1, 200):
    a = Q(i, 200)
    x = -a/(2-a)
    w = 1-a/2
    assert w*(1+abs(x)) == 1
    assert w*x+(1-w) == 0
    assert w*(1+x) == 1-a and w*(1-x) == 1
print("199 endpoint identities for Z channels passed.")
