# (c) 2026 Vlad-Andrei Pomirleanu

def interval():
    """Lower and upper integer endpoints for row six before projection."""
    s = 10**30

    def a(i, k, cut):
        if not 0 <= i < 16:
            return 0
        return 1000 if (i < cut) == (k < 4) else 1

    mat = [
        [
            sum(a(i + t, k, 8) * a(j - t, k, 12) for k in range(8) for t in range(-2, 3))
            * s
            // 4000000
            for j in range(16)
        ]
        for i in range(16)
    ]

    def update(matrix, v):
        result = []
        for row in matrix:
            lo, hi = [s * s // 10**8 + sum(row[j] * v[j][q] for j in range(16)) for q in (0, 1)]
            numerator = s**3 // 2
            result.append((numerator // hi, (numerator + lo - 1) // lo))
        return result

    col = [(s, s)] * 16
    for _ in range(4):
        row = update(mat, col)
        col = update(zip(*mat), row)
    low, high = [
        sum(
            row[6][k] * mat[6][j] * col[j][k] + row[j][k] * mat[j][6] * col[6][k] for j in range(16)
        )
        for k in (0, 1)
    ]
    if not low * 10000 > 5198 * 2 * s**3 or low > high:
        raise ArithmeticError("Interval check")
    # Propagate lower and upper endpoints through both capacity multipliers.
    den = 2 * s**3
    mass = lambda i, j, k: row[i][k] * mat[i][j] * col[j][k] + row[j][k] * mat[j][i] * col[i][k]
    factors = []
    for i in range(16):
        lo, hi = [sum(mass(i, j, k) for j in range(16)) + den // 10**8 for k in (0, 1)]
        num = s * den // 2
        factors.append((min(s, num // hi), min(s, (num + lo - 1) // lo)))
    limited = [
        [sum(factors[i][k] * mass(i, j, k) * factors[j][k] for j in range(16)) for k in (0, 1)]
        for i in range(16)
    ]
    if not all(0 <= a <= b <= den * s * s // 2 for a, b in limited):
        raise ArithmeticError("Capped interval")
    return dict(
        unit=s,
        lower=low,
        upper=high,
        denominator=den,
        row=6,
        capped_denominator=den * s * s,
        capped_rows=limited,
    )
