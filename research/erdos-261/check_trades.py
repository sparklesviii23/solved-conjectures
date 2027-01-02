"""Small certificate and constructor for the multiplicity-three variant."""

# A string gives the digits at H+2, H+3, ... in that order.
# '-' means to reuse the first string.
TABLE = """\
1 4 02 -
2 4 1 -
0 16 021 -
3 16 0202 11
4 16 002 101
7 16 0102 1002
11 16 0002 11
8 32 00122 102
28 32 001 01122
31 64 010022 0221
47 64 0021 020022
56 64 01111 102
63 64 012122 0221
12 128 001 1002102
15 128 0021 020011
24 128 0010002 102
44 128 001 1001202
76 128 0022102 11022
88 128 1010002 102
79 256 0021 02110202
108 256 001 0200021
207 256 000011 02002002
236 512 001 100200022
492 512 001 100020022"""
M = 1024
H0 = 127


def coefficients(word):
    assert set(word) <= set('012') and 1 <= len(word) <= 9
    x = sum(int(d) << (10-i) for i, d in enumerate(word, 2))
    y = sum((i*int(d)) << (10-i) for i, d in enumerate(word, 2))
    return x, y


def table():
    rows = {}
    for line in TABLE.splitlines():
        h, mod, s, t = line.split()
        h, mod = int(h), int(mod)
        if t == '-':
            t = s
        assert M % mod == 0 and 0 <= h < mod
        x, y = coefficients(s)
        u, v = coefficients(t)
        for a, b in ((x, y), (u, v)):
            assert (h*a+b) % M == 0 and mod*a % M == 0
        # The three linear inequalities hold from H0 on.
        assert 3*x <= M and 4*u >= M and 3*u-2*x <= M
        f, g, B = H0*x+y, H0*u+v, M*(H0+2)
        assert 3*f <= B and 4*g >= B and 3*g-2*f <= B
        for r in range(h, M, mod):
            assert r not in rows
            rows[r] = s, t
    assert len(rows) == M
    return rows


ROWS = table()


def construct(n):
    assert n >= 1
    if n in (1, 2):
        return {3: 1, 6: 1, 8: 1}
    if n == 6:
        return {8: 2, 9: 1, 11: 2, 12: 1}
    t = n.bit_length()-2
    while (4 << t) <= n+t+3:
        t += 1
    H = n+t
    B = H+2
    L = 1 << t
    assert t >= 1 and 2*L <= B and 4*L > B+1
    g, tail = B-2*L, ''
    if g >= L:
        for word in ROWS[H % M]:
            x, y = coefficients(word)
            assert (H*x+y) % M == 0
            delta = g-(H*x+y)//M
            if 0 <= delta < L:
                g, tail = delta, word
                break
        else:
            raise AssertionError((n, H))
    assert 0 <= g < L
    out = {}
    prev = 0
    for i in range(1, t+1):
        curr = (g >> (t-i)) & 1
        out[n+i] = 1-curr+2*prev
        prev = curr
    out[H+1] = 2*prev
    out.update((H+i, int(d)) for i, d in enumerate(tail, 2))
    return {k: v for k, v in out.items() if v}


def verify(n):
    word = construct(n)
    m = max(word)
    assert min(word) > n and len(word) >= 2
    assert m-n <= n.bit_length()+10
    assert all(1 <= d <= 3 for d in word.values())
    assert all(word.get(k+1, 0) < 3 for k, d in word.items() if d == 3)
    assert sum((k*d) << (m-k) for k, d in word.items()) == n << (m-n)


if __name__ == '__main__':
    for n in range(1, 100001):
        verify(n)
    for m in (31, 63, 127, 511, 1000):
        for r in range(-10, 11):
            verify((1 << m)+r)
            verify((3 << m)+r)
    print('24 rows, 1024 residues, 100000 consecutive starts and 210 large examples passed.')
