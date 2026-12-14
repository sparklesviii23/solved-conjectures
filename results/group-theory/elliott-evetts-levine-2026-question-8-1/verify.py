"""Check the tree recursions on finite levels."""


def mul(*p):
    x = tuple(range(len(p[0])))
    for f in reversed(p):
        x = tuple(f[i] for i in x)
    return x


def pair(p, q):
    return p + tuple(len(p) + i for i in q)


def inv(p):
    r = [0] * len(p)
    for i, j in enumerate(p):
        r[j] = i
    return tuple(r)


def comm(p, q):
    return mul(inv(p), inv(q), p, q)


e = a = b = c = d = x = (0,)
for j in range(1, 13):
    E = pair(e, e)
    A = tuple(i ^ len(e) for i in E)
    B, C, D = pair(a, c), pair(a, d), pair(e, b)
    X = mul(A, B, A, B)
    assert all(mul(p, p) == E for p in (A, B, C, D))
    assert mul(B, C, D) == E
    assert X == pair(mul(c, a), mul(a, c))
    assert mul(A, D, A, D) == pair(b, b)
    assert comm(X, D) == pair(e, mul(c, x, c))
    if j >= 2:
        assert X != E
    e, a, b, c, d, x = E, A, B, C, D, X
assert all(8 * s <= 7 * (w + 3) for s, w in [(7, 5), (6, 4), (5, 3)])
print("Group identities through level 12 and contraction bounds passed.")
m = 2
for i in range(7):
    print(i, m)
    m = m * (m + 1) // 2
