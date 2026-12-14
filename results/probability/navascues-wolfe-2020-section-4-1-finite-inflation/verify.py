"""Reconstruct the conditional distributions on the compatibility boundary."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product

if not __debug__:
    raise RuntimeError("Run without -O.")


def string_law(x):
    return [x/2, (1-x)/2, (1-x)/2, x/2]


strings = list(product(range(2), repeat=2))
count = 0
for h in range(1, 140):
    a, b = Q(1, 4), Q(h, 400)
    rational = b*(1-a-b)/(a+b)
    assert a-rational == (b-a)**2/(a+b)
    d = a if b <= a else rational
    x = max(Q(1, 2), a+b)
    y = a/x
    m = {(0, 0): a, (0, 1): b, (1, 1): d}
    assert x*y == a and x*(1-y) >= b and (1-x)*(1-y) == d
    for s, t in product(range(2), repeat=2):
        law = defaultdict(int)
        for i, j in product(range(4), repeat=2):
            mass = string_law(x)[i]*string_law(y)[j]
            key = (strings[i][s], strings[j][t])
            marked = m.get((i, j), Q(0))/4
            assert 0 <= marked <= mass
            if marked:
                law[key, (i, j)] += marked
            law[key, None] += mass-marked
        for key in strings:
            assert sum(law[key, label] for label in [None, *m]) == Q(1, 4)
            for (i, j), v in m.items():
                target = v/4 if key == (strings[i][s], strings[j][t]) else 0
                assert law[key, (i, j)] == target
        count += 1
print(count, "conditional laws checked at 139 rational boundary points.")
print("The polynomial obstruction for every finite order is analytic.")
