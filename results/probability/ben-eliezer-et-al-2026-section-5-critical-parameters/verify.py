"""Exact finite leaf polynomials, with a second enumeration at small sizes."""

from collections import Counter
from functools import lru_cache
from fractions import Fraction as F
from itertools import product
from math import prod, factorial


# A rooted tree is the sorted tuple of the rooted trees below its children.
@lru_cache(None)
def size(t):
    return 1 + sum(map(size, t))


@lru_cache(None)
def leaves(t):
    return sum(map(leaves, t)) if t else 1


def transitions(t, k, depth=0):
    # Return the weight, ordinary birth and forest after a marked birth.
    # None means the mark fails to reach the removed parent of the root.
    yield 1 + len(t), tuple(sorted(t + ((),))), t if depth <= k - 2 else None
    for i, sub in enumerate(t):
        rest = t[:i] + t[i + 1 :]
        for weight, grown, cut in transitions(sub, k, depth + 1):
            yield (
                weight,
                tuple(sorted(rest + (grown,))),
                None if cut is None else tuple(sorted(rest + cut)),
            )


def leaf_polynomials(nmax, k):
    # Expected component counts times the deterministic common denominator.
    dist = {(): [1]}
    for n in range(1, nmax):
        new = {}
        for tree, f in dist.items():

            def add(t, q, b=0):
                if q == 0:
                    return
                arr = new.setdefault(t, [0] * (n + 1))
                for i, v in enumerate(f):
                    arr[i + b] += q * v

            outside = 2 * (n - size(tree))
            add(tree, outside)
            add(tree, outside, 1)
            for weight, ordinary, cut in transitions(tree, k):
                add(ordinary, weight)
                if cut is None:
                    add(ordinary, weight, 1)
                else:
                    for part in cut:
                        add(part, weight, 1)
        dist = new
        coeff = [0] * (n + 1)
        for t, f in dist.items():
            for i, v in enumerate(f):
                coeff[i] += v * leaves(t)
        yield coeff


def direct(n, k):
    coeff = [0] * n
    for parents in product(*(range(i) for i in range(1, n))):
        edges = (-1,) + parents
        degree = Counter(parents)
        weight = prod(factorial(c) for c in degree.values())
        for marks in product((0, 1), repeat=n - 1):
            live = {0}
            for i, flag in enumerate(marks, 1):
                if edges[i] not in live:
                    continue
                live.add(i)
                if flag:
                    path = []
                    j = i
                    while j in live:
                        path.append(j)
                        j = edges[j]
                    if len(path) <= k:
                        live.difference_update(path)
            coeff[sum(marks)] += weight * len(live - degree.keys())
    return coeff


def value(coeff, p):
    n = len(coeff)
    return sum(a * p**i * (1 - p) ** (n - 1 - i) for i, a in enumerate(coeff)) / prod(
        range(1, 2 * n - 1, 2)
    )


for k in (5, 13):
    for n, coeff in enumerate(leaf_polynomials(13, k), 2):
        if n <= 7:
            assert coeff == direct(n, k)
        if n == 13:
            p = F(391, 1000) if k == 5 else F(39, 100)
            val = value(coeff, p)
            assert val > 1
            print("k =", k, "n = 13, coefficients by number of marks:", coeff)
            print("At p =", p, "expected active leaves =", val, "> 1")
print("Direct weighted enumeration agreed for sizes 2 through 7 at both depths.")
f = lambda j: 1 if j <= 1 else 2 ** (j - 1)
for j in range(101):
    growth = (1 if j <= 3 else 2) * f(j + 1) + (
        0 if not j else (1 if j <= 4 else 2) * f(j)
    )
    loss = (f(j) if j <= 3 else 0) + 2 * sum(
        f(j) - f(j - i - 1) for i in range(min(j, 4))
    )
    if j == 1:
        loss += 2
    assert loss >= growth
    if j >= 5:
        assert F(loss, f(j)) == F(49, 8)
print("Drift coefficients checked for depths 0 through 100.")
