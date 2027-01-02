"""Exact check for replication.md. Run with Python 3 and assertions enabled."""
from itertools import product


def compositions(m, n):
    if n == 1:
        yield (m,)
    else:
        for i in range(m + 1):
            for tail in compositions(m - i, n - 1):
                yield (i,) + tail


v = ((12, 2, 3), (12, 5, 54), (2, 18, 41), (2, 18, 41))
stock = (8, 5, 1)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def efx(X):
    for i, row in enumerate(v):
        for slot in X:
            for j in range(3):
                if slot[j] and dot(row, X[i]) < dot(row, slot) - row[j]:
                    return False
    return True


def utility(X):
    return tuple(dot(row, slot) for row, slot in zip(v, X))


def main():
    box = list(product(*(range(k + 1) for k in stock)))
    assert all(len({dot(row, x) for x in box}) == len(box) for row in v)
    all_utilities = []
    fair = []
    for cols in product(*(compositions(k, len(v)) for k in stock)):
        X = tuple(zip(*cols))
        all_utilities.append(utility(X))
        if efx(X):
            fair.append(X)
    efficient = []
    for X in fair:
        u = utility(X)
        if not any(w != u and all(a >= b for a, b in zip(w, u)) for w in all_utilities):
            efficient.append(X)
    expected = set()
    for a in [4, 5]:
        last = ((0, 3, 0), (3, 2, 0))
        for pair in [last, last[::-1]]:
            X = ((a, 0, 0), (5 - a, 0, 1)) + pair
            expected.add(X)
            # Replace one copy of agent 2 and both copies of the mixed high agent.
            old = (X[1], (3, 2, 0), (3, 2, 0))
            new = ((11 - a, 0, 0), (0, 3, 0), (0, 1, 1))
            assert list(map(sum, zip(*old))) == list(map(sum, zip(*new)))
            for row, x, y in zip(v[1:], old, new):
                assert dot(row, y) > dot(row, x)
                assert y in box
    assert efficient == list(dict.fromkeys(efficient))
    assert set(efficient) == expected
    assert (len(all_utilities), len(fair), len(efficient)) == (36960, 13, 4)
    print("PASS 36960 allocations, 13 EFX, 4 EFX and PO, 0 EFX with PO double")


if __name__ == "__main__":
    main()
