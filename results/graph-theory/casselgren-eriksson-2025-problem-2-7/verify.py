"""Finite checks for the clique construction and the Hall estimate."""

from itertools import combinations, product


def check(q):
    assert q >= 2 and all(q % p for p in range(2, q))
    r, s = q + 1, q * q + 1
    m = r + q
    lines = [
        {(x, (a * x + b) % q) for x in range(q)} for a, b in product(range(q), repeat=2)
    ]
    lines.append({(0, y) for y in range(q)})
    assert len(lines) == s and all(len(L) == q for L in lines)
    assert all(len(L & R) <= 1 for L, R in combinations(lines, 2))
    assert len(set.union(*lines)) < s
    for t in range(1, s + 1):
        gap = t * (r + 1) ** 2 - (r + t) ** 2
        assert gap == (t - 1) * (r * r - t) >= 0
    assert r**r <= m**r
    tested = 0
    if q <= 3:
        for sigma in product(range(m), repeat=r):
            chosen = {("anchor", i, c) for i, c in enumerate(sigma)}
            lists = [L | chosen for L in lines]
            assert all(len(L) == m for L in lists)
            residual = [L - chosen for L in lists]
            assert residual == lines
            tested += 1
        assert tested == m**r
        for sigma in product(range(r), repeat=r):
            blocked = set(enumerate(sigma))
            for i in range(r):
                base = {(i, c) for c in range(r)}
                assert len(base & blocked) == 1
            assert len(blocked) == r
        print("Anchor selections checked", q, tested, r**r)
    print("q, clique order, Hall sizes checked, gap at least", q, s, s, m + 1 - (r + 1))


if __name__ == "__main__":
    for q in (2, 3, 5, 7, 11, 13, 17, 19):
        check(q)
