"""Small independent checks. Multiplication acts on the right."""

from itertools import permutations, product


def times(x, y):
    return tuple(y[t] for t in x)


def power(x, n=60):
    out = x
    for _ in range(n - 1):
        out = times(out, x)
    assert times(out, out) == out
    return out


def unit(i, j):
    return tuple(j if v == i else 0 for v in range(3))


identity = (0, 1, 2)
zero = (0, 0, 0)
a, b = unit(1, 2), unit(2, 1)
brandt = [identity, zero] + [unit(i, j) for i in [1, 2] for j in [1, 2]]


def condition(S):
    assert all(times(x, y) in S for x, y in product(S, repeat=2))
    checks = 0
    for e in S:
        if e != times(e, e):
            continue
        T = {times(times(e, x), e) for x in S}
        for u in T:
            if not any(times(u, v) == e == times(v, u) for v in T):
                continue
            for x in T:
                assert power(times(x, u)) == power(x)
                checks += 1
    return checks


def loops(n, A):
    for i in range(n):
        if i not in A:
            for j in A | {i}:
                yield [(i, j)] if i == j else [(i, j), (j, i)]


def projection(n, steps):
    assert all(x >= 0 and y >= -1 for x, y in steps)
    value = identity
    for _ in steps:
        value = times(value, times(a, b))
    assert value == unit(1, 1)
    for i in range(n):
        x = identity
        for p, q in steps:
            if p == i:
                x = times(x, a)
            if q == i:
                x = times(x, b)
        yield x


def test(n):
    count = 0
    A = set(range(1, n // 2))
    P = A | {0}
    for r in set(range(n)) - P:
        for u, v in product(loops(n, A), loops(n, P)):
            w = u + [(0, -1)] + v + [(r, 0)] + u
            for i, y in enumerate(projection(n, w * 2)):
                if i != r:
                    assert y in (identity, unit(1, 1), unit(2, 2))
            count += 1
    return count


if __name__ == "__main__":
    print("Brandt local checks:", condition(brandt))
    # Product of the Brandt monoid with the permutation group on three points.
    S = [
        p + tuple(3 + x for x in q) for p, q in product(brandt, permutations(range(3)))
    ]
    print("Product local checks:", condition(S))
    assert times(zero, (1, 0, 2)) == (1, 1, 1) != zero
    print(
        "Short loop and exceptional-place combinations:",
        sum(test(n) for n in range(4, 11)),
    )
