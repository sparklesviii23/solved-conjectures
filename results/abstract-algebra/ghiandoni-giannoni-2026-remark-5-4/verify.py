"""Test sums of three scalar copies of U over small finite fields."""

from itertools import product, combinations


def table(n, f):
    return [[f(x, y) for y in range(n)] for x in range(n)]


def base(q):
    if q == 4:
        return quadratic(*base(2))
    return table(q, lambda a, b: (a + b) % q), table(q, lambda a, b: a * b % q)


def quadratic(A, M):
    # z^2=c+bz, with no root in the base field.
    n = len(A)
    c, b = next(
        (c, b)
        for c, b in product(range(n), repeat=2)
        if all(M[x][x] != A[c][M[b][x]] for x in range(n))
    )

    def add(x, y):
        return A[x % n][y % n] + n * A[x // n][y // n]

    def mul(x, y):
        s, t = divmod(x, n)
        u, v = divmod(y, n)
        w = M[s][u]
        return A[M[t][v]][M[c][w]] + n * A[A[M[s][v]][M[t][u]]][M[b][w]]

    return table(n * n, add), table(n * n, mul)


def normalized(q):
    # In the quotient by the first basis vector, enumerate 2-row RREFs.
    for i, j in combinations(range(1, 6), 2):
        cells = [
            (row, col)
            for row, pivot in enumerate([i, j])
            for col in range(pivot + 1, 6)
            if col != j
        ]
        for values in product(range(q), repeat=len(cells)):
            rows = [q**i, q**j]
            for (row, col), v in zip(cells, values):
                rows[row] += v * q**col
            yield rows


def check(q):
    plus, times = base(q)
    A, M = quadratic(plus, times)
    _, P = quadratic(A, M)
    k = q * q
    # F=K[e]/(e^3-b*e-c). A cubic with no root is irreducible.
    c, b = next(
        (c, b)
        for c, b in product(range(k), repeat=2)
        if all(M[M[x][x]][x] != A[c][M[b][x]] for x in range(k))
    )

    def power(x, n):
        result = 1
        for _ in range(n):
            result = P[result][x]
        return result

    # L is a quadratic extension of K with basis 1,alpha.
    alpha = k
    U = []
    for i in range(8):
        x, y = (q**i, 0) if i < 4 else (0, q ** (i - 4))
        v = [x % k, x // k, y % k, y // k]
        tx = P[alpha][power(y, q)]
        ty = power(x, q**3)
        T = [tx % k, tx // k, ty % k, ty // k]
        U.append(list(zip(v, T)))

    def scaled(s):
        # Multiply v+e*T by s in K[e]. Record the 24 base-field coordinates.
        z = [s % k, s // k % k, s // (k * k)]
        ez = [M[c][z[2]], A[z[0]][M[b][z[2]]], z[1]]
        rows = []
        for u in U:
            row = []
            for x, y in u:
                for a, g in zip(z, ez):
                    h = A[M[a][x]][M[g][y]]
                    row.extend([h % q, h // q])
            rows.append(row)
        return rows

    neg = [plus[x].index(0) for x in range(q)]
    inv = [0] + [times[x].index(1) for x in range(1, q)]

    def full(rows):
        pivots = [None] * 24
        for v in rows:
            for i in range(24):
                t = v[i]
                if not t:
                    continue
                if pivots[i] is None:
                    pivots[i] = [times[inv[t]][a] for a in v]
                    break
                add = times[neg[t]]
                v = [plus[x][add[y]] for x, y in zip(v, pivots[i])]
            else:
                return False
        return True

    scalars = {1: scaled(1)}
    count = 0
    for x, y in normalized(q):
        for s in (x, y):
            if s not in scalars:
                scalars[s] = scaled(s)
        assert full(scalars[1] + scalars[x] + scalars[y])
        count += 1
    assert count == (q**5 - 1) * (q**4 - 1) // ((q * q - 1) * (q - 1))
    print("q", q, "normalized scalar spaces", count, "all ranks 24")
    return count


if __name__ == "__main__":
    print("Total", sum(check(q) for q in (2, 3, 4)))
