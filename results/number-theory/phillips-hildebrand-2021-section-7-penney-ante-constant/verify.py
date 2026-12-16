"""Exact coefficient, reduction, binary prefix and rational approximation tests."""

from fractions import Fraction


def series(limit):
    c = [0, 0, 0, 4, 2, 2]
    for n in range(6, limit + 5):
        c.append(2 * c[-1] - (-1) ** n * c[n // 2 + 1])
    assert c[3:16] == [4, 2, 2, 2, 6, 10, 22, 42, 86, 166, 338, 666, 1342]
    d = [v // 2 for v in c[4:]]
    assert all(v % 4 == 2 for v in c[4:])
    t = [0, 0, (1 + d[0]) // 2]
    for i in range(1, limit - 1):
        t.append((d[i] - d[i - 1]) // 2)
    for i in range(limit + 1):
        ct = t[i] - (t[i - 1] if i else 0) - (2 * t[i - 2] if i >= 2 else 0)
        bt = (-1) ** i * t[i // 2]
        assert ct + bt == {2: 1, 3: -1, 4: -1}.get(i, 0)
        # (1+z)(S^2+S) over F_2
        assert (t[i] + (t[i - 1] if i else 0) + t[i // 2]) % 2 == int(2 <= i <= 4)
    return d, t


def binary_prefix(d, n):
    # D has coefficients 0 <= d[j] <= 8*2^j. Use a geometric tail bound.
    length = len(d)
    value = sum(v << (2 * (length - 1 - i)) for i, v in enumerate(d))
    upper = Fraction(1, 16) - Fraction(value, 64 << (2 * (length - 1)))
    lower = upper - Fraction(1, 4 << length)
    prefix = int(lower * (1 << n))
    assert prefix == int(upper * (1 << n))
    bits = f"{prefix:0{n}b}"
    assert bits[2:].startswith(
        "001010011001100111010000101011000001011010010011010100101"
    )
    assert int(10**17 * upper) == int(10**17 * lower) == 4062582064001969
    return bits


def game_count(n):
    # Conway overlap numbers, scaled by a common factor of two.
    def overlap(a, b):
        return sum(
            1 << k for k in range(1, n + 1) if (a & ((1 << k) - 1)) == b >> (n - k)
        )

    words = range(1 << n)
    diag = [overlap(a, a) for a in words]
    best_response = []
    for a in words:
        lo, den = 1, 1
        for b in words:
            if b == a:
                continue
            x = diag[b] - overlap(b, a)
            y = diag[a] - overlap(a, b)
            if x * den < lo * (x + y):
                lo, den = x, x + y
        best_response.append(Fraction(lo, den))
    return best_response.count(max(best_response))


def order_check(t, n):
    # Annihilate the coefficients of z^(n+1), ..., z^(2n) in Q*T.
    mat = [[Fraction(t[k - j]) for j in range(n + 1)] for k in range(n + 1, 2 * n + 1)]
    pivots = []
    for j in range(n + 1):
        r = len(pivots)
        index = next((i for i in range(r, n) if mat[i][j]), None)
        if index is None:
            continue
        mat[r], mat[index] = mat[index], mat[r]
        mat[r] = [x / mat[r][j] for x in mat[r]]
        for i in range(n):
            if i != r and mat[i][j]:
                mat[i] = [x - mat[i][j] * y for x, y in zip(mat[i], mat[r])]
        pivots.append(j)
    free = next(i for i in range(n + 1) if i not in pivots)
    q = [Fraction(0)] * (n + 1)
    q[free] = Fraction(1)
    for i, j in enumerate(pivots):
        q[j] = -mat[i][free]
    s = next(i for i, v in enumerate(q) if v)
    order = next(
        k for k in range(n + 1, 2 * n + 5) if sum(v * t[k - j] for j, v in enumerate(q))
    )
    assert order >= 2 * n + 1 and s <= 3
    assert 2 * n - 2 <= order - s <= 2 * n + 4
    return order - s - 2 * n


if __name__ == "__main__":
    d, t = series(2048)
    assert [game_count(n) for n in range(3, 10)] == [4] + [2 * v for v in d[:6]]
    print("All ordered pairs of distinct game strings checked for lengths 3 to 9.")
    print("Functional equations checked through degree", len(t) - 1)
    bits = binary_prefix(d, 1024)
    print("Certified digits:", len(bits), " First 64:", bits[:64])
    offsets = [order_check(t, n) for n in range(4, 41)]
    print(
        "Exact rational approximations for N=4,...,40. Offsets from 2N:",
        sorted(set(offsets)),
    )
