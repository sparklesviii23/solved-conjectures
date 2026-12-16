"""Exact finite part of the proof and additional checks on small families."""

from itertools import combinations
from math import comb, isqrt


def f(e):
    e = max(e, 0)
    p = (isqrt(8 * e + 1) - 1) // 2
    return comb(p, 3) + comb(max(0, e - comb(p + 1, 2) - 1), 2)


def kruskal_katona(g, r):
    # Number of complete (r+1)-sets of the first g colex r-sets.
    result = 0
    while g:
        assert r >= 1
        p = r
        while comb(p + 1, r) <= g:
            p += 1
        result += comb(p, r + 1)
        g -= comb(p, r)
        r -= 1
    return result


def packing_bound(limit):
    max_single = [0] * 4
    best = [0] * (limit + 1)
    for a in range(4, limit + 1):
        block = max(kruskal_katona(a, d - 1) for d in range(4, a + 1))
        best[a] = max(
            best[a - 1],
            max(best[a - b] + max_single[b] for b in range(4, a)) if a > 4 else 0,
            block,
        )
        max_single.append(block)
    return best


def check_bounds():
    bound = packing_bound(63)
    for a in range(64, 512):
        # floor(a^(4/3)/2), using only integer arithmetic
        b = 0
        while 8 * (b + 1) ** 3 <= a**4:
            b += 1
        bound.append(b)
    exceptional = [a for a, b in enumerate(bound) if b > f(a)]
    assert exceptional == [4, 5, 7, 8, 9, 10, 11, 12, 13], exceptional
    for a, b in enumerate(bound):
        assert b <= f(a) + 1
        for ell in range(1, a + 1):
            assert b <= f(a - ell) + comb(ell + 6, 2)
    for a in exceptional:
        for x in range(3, 100):
            assert f(x + a) - f(x) >= bound[a], (x, a)
    print("Finite bound for 0 <= g < 512. Exceptions to H <= f(g):", exceptional)
    print("All required shifted inequalities passed.")


def target(k, m):
    if m == 1:
        return 1
    if m <= k + 1:
        return m + 1
    if m <= comb(k + 2, 2):
        a = 2
        while comb(a, 2) < m - k - 1:
            a += 1
        return m + 2 + a
    assert m <= comb(k + 3, 3)
    a = 0
    while f(a) < m - comb(k + 2, 2):
        a += 1
    return m + k + 4 + a


def order(k, n):
    for top in range(k - 1, n):
        for others in combinations(range(top), k - 1):
            yield (1 << top) + sum(1 << x for x in others)


def test_examples():
    tested = 0
    for k in range(1, 15):
        family = list(order(k, k + 3))
        closure = {0}
        for m, a in enumerate(family, start=1):
            closure.update({a | b for b in closure})
            assert len(closure) - 1 == target(k, m)
            tested += 1
    print("Max-lex initial segments checked:", tested)
    tested = 0
    for n, k in [(5, 2), (6, 3), (6, 4), (7, 5)]:
        family = list(order(k, n))

        def walk(first, closure, m, family, bounds):
            nonlocal tested
            for i in range(first, len(family)):
                new = closure | {family[i] | x for x in closure}
                assert len(new) - 1 >= bounds[m + 1]
                tested += 1
                walk(i + 1, new, m + 1, family, bounds)

        bounds = [0] + [target(k, m) for m in range(1, len(family) + 1)]
        walk(0, {0}, 0, family, bounds)
    print("Nonempty uniform families checked:", tested)


if __name__ == "__main__":
    check_bounds()
    test_examples()
