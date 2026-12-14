"""Exact algebra tests for interactions of pairs of Fourier waves."""

from itertools import combinations, product


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def mode(n, i, j, s, q):
    e = tuple(int(k == i) + s * int(k == j) for k in range(n))
    v = tuple(int(k == i) - s * int(k == j) for k in range(n))
    assert dot(e, v) == 0
    return tuple(q * a for a in e), v, (i, j, s)


self_terms = 0
mixed = 0
for n in range(2, 7):
    waves = [
        mode(n, i, j, s, q)
        for i, j in combinations(range(n), 2)
        for s in (-1, 1)
        for q in range(-4, 5)
        if q
    ]
    for (a, v, t), (b, w, u) in product(waves, repeat=2):
        f = tuple(i + j for i, j in zip(a, b))
        support = [i for i in range(n) if f[i]]
        if len(support) != 2:
            continue
        i, j = support
        if abs(f[i]) != abs(f[j]):
            continue
        e = f[j] // f[i]
        # Bilinear cross coefficient, with both orderings included.
        val = dot(a, w) * dot(b, v) + e * dot(v, w) * (a[i] * b[j] + a[j] * b[i])
        if t == u:
            assert t == (i, j, e)
            assert val == 4 * a[i] * b[i]
            self_terms += 1
        else:
            assert val == 0
            mixed += 1
        # The linear differential operator annihilates this output mode.
        for k in range(n):
            assert f[k] == e * (f[j] * (k == i) + f[i] * (k == j))
print(self_terms, "same-line and", mixed, "mixed resonant ordered pairs.")
