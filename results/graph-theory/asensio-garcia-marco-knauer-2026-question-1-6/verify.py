"""Small rings over F_9 with i^2 = -1. Only integer arithmetic is used."""
from itertools import product

K = list(product(range(3), repeat=2))
zero, one, i = (0, 0), (1, 0), (0, 1)


def add(a, b):
    return tuple((x+y) % 3 for x, y in zip(a, b))


def mul(a, b):
    x, y = a
    z, w = b
    return ((x*z-y*w) % 3, (x*w+y*z) % 3)


def cube(a):
    return mul(mul(a, a), a)


c = (1, 1)
assert all(mul(a, a) != c for a in K)


def empty(x, y):
    return mul(c, cube(mul(x, y)))


def edge(x, y):
    return tuple(a*b % 3 for a, b in zip(x, y))


def colour(u):
    a, x = u
    if a == zero:
        return int(x[0] == 0)
    t = next(v for v in K if mul(v, x) == a)
    return int(t > mul((2, 0), t))


R = list(product(K, repeat=2))
for beta in (empty, edge):
    def times(u, v):
        a, x = u
        b, y = v
        return (add(mul(a, b), beta(x, y)), add(mul(a, y), mul(b, x)))
    assert all(times((one, zero), u) == u for u in R)
    assert any(times(times(u, v), w) != times(u, times(v, w))
               for u, v, w in product(R, repeat=3))
    pairs = [(u, v) for u, v in product(R[1:], repeat=2)
             if times(u, v) == (zero, zero)]
    if beta is empty:
        assert not pairs
    else:
        assert ((zero, one), (zero, i)) in pairs
        assert colour((zero, one)) == 0 and colour((zero, i)) == 1
        assert all(colour(u) != colour(v) for u, v in pairs)
    print(beta.__name__, len(pairs), "ordered zero products of nonzero factors")
for n in range(2, 501):
    d = 4*n + 6
    for t in range(1, d+1):
        assert 2*n-2-d < 0
        assert (d-1)*t + (t-1) - d*t == -1
        assert d-t + (2*(n-2) - 2*(d-t) if t <= n+1 else n+1-d) < 0
print("Negative exponents for all path lengths, 2 <= n <= 500")
