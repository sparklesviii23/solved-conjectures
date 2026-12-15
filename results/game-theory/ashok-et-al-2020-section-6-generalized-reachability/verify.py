"""Exact finite checks of the word and distribution maps."""

from fractions import Fraction as F
from itertools import product


def fraction(word):
    return sum(F(int(c), 4**j) for j, c in enumerate(word, 1))


def moment(x, y):
    return x, y, x * x, x * y, y * y


def discrepancy(z):
    return z[2] - 2 * z[3] + z[4]


def prepend(edge, z):
    u, v = edge
    a, b = fraction(u), fraction(v)
    r, s = F(1, 4 ** len(u)), F(1, 4 ** len(v))
    x, y, xx, xy, yy = z
    return (
        a + r * x,
        b + s * y,
        a * a + 2 * a * r * x + r * r * xx,
        a * b + b * r * x + a * s * y + r * s * xy,
        b * b + 2 * b * s * y + s * s * yy,
    )


def distribution(i, x, y):
    z = x + y if i == 0 else y + x
    d = tuple(F(1, 11) + F(c, 242) for c in z + (-sum(z),))
    assert min(d) > 0 and sum(d) == 1
    return d


def mean(a, b):
    return tuple((x + y) / 2 for x, y in zip(a, b))


def check():
    zero = (0,) * 5
    words = ["1", "2", "11", "12", "21", "22"]
    edges = list(product(words, repeat=2))
    n = 0
    for e in edges:
        for x, y in product((F(0), F(1, 3), F(2, 3), F(1)), repeat=2):
            z = prepend(e, moment(x, y))
            assert moment(*z[:2]) == z
            assert discrepancy(z) == (z[0] - z[1]) ** 2
            n += 1
    print(n, "moment and squared-difference identities")
    cube = list(product((0, 1), repeat=5))
    n = 0
    for e in edges:
        for z in cube:
            w = prepend(e, z)
            assert all(0 <= a <= 1 for a in w)
            for i in (0, 1):
                d = distribution(i, tuple(2 * a for a in w), tuple(-a for a in z))
                first = distribution(i, w, zero)
                assert mean(distribution(1 - i, z, zero), d) == first
                bad = (1 - z[0],) + z[1:]
                assert mean(distribution(1 - i, bad, zero), d) != first
                n += 1
    print(n, "chance splits with a matched and a changed continuation")
    n = 0
    for e, f in product(edges, repeat=2):
        z = (F(1, 5), F(1, 2), F(2, 3), F(1), F(0))
        w = prepend(e, prepend(f, z))
        assert w == prepend((e[0] + f[0], e[1] + f[1]), z)
        n += 1
    print(n, "two-edge concatenations")
    # Two opposite errors agree in the first moments only.
    a, b = moment(F(1, 3), F(2, 3)), moment(F(2, 3), F(1, 3))
    z = mean(a, b)
    assert z[0] == z[1] and discrepancy(z) == F(1, 9)
    # A loop with labels of different lengths and identical infinite words.
    z = moment(F(1, 3), F(1, 3))
    assert prepend(("1", "11"), z) == z and discrepancy(z) == 0
    assert (
        mean(distribution(0, z, zero), distribution(0, tuple(-a for a in z), zero))
        == (F(1, 11),) * 11
    )
    print("Opposite errors fail the test. The equal-stream loop gives the uniform law.")


if __name__ == "__main__":
    check()
