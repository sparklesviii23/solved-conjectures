"""Finite checks for the five-copy construction."""

from itertools import product
from math import gcd


def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (
        (a * e + b * g) % 3,
        (a * f + b * h) % 3,
        (c * e + d * g) % 3,
        (c * f + d * h) % 3,
    )


one = (1, 0, 0, 1)
i = (0, 1, 2, 0)
j = (1, 1, 1, 2)
minus = (2, 0, 0, 2)
assert mul(i, i) == mul(j, j) == minus
assert mul(j, i) == mul(minus, mul(i, j))
Q = {
    mul(sign, x): int(x in (i, mul(i, j)))
    for sign in (one, minus)
    for x in (one, i, j, mul(i, j))
}
assert len(Q) == 8
assert all((a * d - b * c) % 3 == 1 for a, b, c, d in Q)
assert all(Q[mul(a, b)] == (Q[a] ^ Q[b]) for a, b in product(Q, repeat=2))
assert all(not Q[a] for a in Q if mul(a, a) == one)
pairs = [
    (a, b)
    for a, b in product(Q, repeat=2)
    if mul(a, b) == mul(b, a) and mul(a, a) == mul(b, b) == one
]
assert all(Q[a] == Q[b] == 0 for a, b in pairs)
print(len(pairs), "commuting generator pairs of exponent dividing two")


def shifts(x):
    u = sum(Q[a] for a in x) % 2
    return u, tuple(Q[a] ^ u for a in x)


def rotate(x):
    return x[1:] + x[:1]


for x in product(Q, repeat=5):
    u, p = shifts(x)
    assert sum(p) % 2 == 0 and shifts(rotate(x)) == (u, rotate(p))
    assert Q[x[0]] ^ u == p[0]
assert shifts((i,) * 5) == (1, (0,) * 5)
assert gcd(144, 5) == 1
print(8**5, "tuples checked for the local complement and rotation")
print("G order", 144 * 8**5 * 16 * 2 * 5, "index", 5)
