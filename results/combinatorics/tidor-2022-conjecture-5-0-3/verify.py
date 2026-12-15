"""Exact checks for the truncated product and cyclic coefficient arguments."""

from itertools import combinations_with_replacement, permutations, product
from math import factorial, prod
from random import Random


def difference_checks():
    count = 0
    for p in (2, 3, 5, 7, 11):
        for d in range(p + 1, p + 16):
            ell, r0 = divmod(d - 1, p - 1)
            r = r0 + 1
            q = p ** (ell + 1)
            values = [a**r for a in range(p)]
            for step in range(1, d + 2):
                values = [(values[(a + 1) % p] - values[a]) % q for a in range(p)]
                if step == d:
                    assert values == [((-p) ** ell * factorial(r)) % q] * p
            assert values == [0] * p
            count += 1
    print(count, "top and next unit differences checked")


def coefficient_checks():
    rng = Random(181)
    count = 0
    for p, d, n in ((2, 3, 4), (2, 4, 3), (3, 4, 3), (3, 5, 3), (5, 6, 2)):
        indices = list(combinations_with_replacement(range(n), d))
        perms = list(permutations(range(n)))
        for _ in range(25):
            c = rng.randrange(1, p)
            # All free symmetric entries are randomized, subject to (2).
            data = {}
            for key in indices:
                mult = max(key.count(i) for i in key)
                data[key] = c if mult == d else 0 if mult >= p else rng.randrange(p)
            coefficient = 0
            for cols in product(perms, repeat=d - 1):
                coefficient += prod(
                    data[tuple(sorted((i,) + tuple(col[i] for col in cols)))]
                    for i in range(n)
                )
            assert coefficient % p == pow(c, n, p)
            count += 1
    print(count, "squarefree coefficients checked by permutation sums")


def two_forms(p):
    # All ordered pairs of bilinear forms on F_p^2 x F_p^2.
    vectors = list(product(range(p), repeat=2))
    basis = [(0, 0), (0, 1), (1, 0), (1, 1)]
    count = 0
    for a, b in product(product(range(p), repeat=4), repeat=2):
        terms = {}
        for (i, j), c in zip(basis, a):
            for (k, l), d in zip(basis, b):
                ex = (2 - i - k, i + k, 2 - j - l, j + l)
                if max(ex) < p:
                    terms[ex] = (terms.get(ex, 0) + c * d) % p
        if not any(terms.values()):
            continue
        alpha = max(ex[:2] for ex, c in terms.items() if c)
        overlap = [sum(min(i, j) for i, j in zip(u, alpha)) for u in vectors]
        survival = []
        zeros = 0
        for x, y in vectors:
            v, w = [
                ((z[0] * x + z[2] * y) % p, (z[1] * x + z[3] * y) % p) for z in (a, b)
            ]
            survives = (v[0] * w[1] + v[1] * w[0]) % p != 0
            if p > 2:
                survives |= any(i * j % p for i, j in zip(v, w))
            survival.append(2 if survives else int(any(v + w)))
            zeros += sum(
                (i * v[0] + j * v[1]) % p == 0 and (i * w[0] + j * w[1]) % p == 0
                for i, j in vectors
            )
        for t in (1, 2):
            assert sum(x < t for x in survival) <= sum(x < t for x in overlap)
        # q_2^2 is 3/4 at p=2, and 1/3+2/(3 sqrt(3)) at p=3.
        if p == 2:
            assert 4 * zeros <= 3 * p**4
        else:
            assert 3 * max(0, 3 * zeros - p**4) ** 2 <= 4 * p**8
        count += 1
    print("p =", p, ":", count, "bilinear pairs with nonzero truncated product checked")


if __name__ == "__main__":
    difference_checks()
    coefficient_checks()
    for prime in (2, 3):
        two_forms(prime)
