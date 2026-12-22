# (c) 2026 Vlad-Andrei Pomirleanu
import sys, json
import numpy as np
from omega.runtime import setup
from sigma.capacity import packets, scale, marginal


def witness():
    x = np.arange(16)
    u = np.full(16, 0.5)

    def channels(k):
        return np.where((x[:, None] < k) == (np.arange(8) < 4), 1.0, 0.001)

    return u, channels(8), channels(12)


def dense():
    u, d, a = witness()

    def packet(x):
        return np.lib.stride_tricks.sliding_window_view(
            np.pad(x * u[:, None], ((2, 2), (0, 0))), 5, axis=0
        )

    k = packet(d).reshape(16, -1) @ packet(a)[:, :, ::-1].reshape(16, -1).T
    c = np.ones(16)
    for _ in range(4):
        r = u / (1e-8 + k @ c)
        c = u / (1e-8 + k.T @ r)
    z = r[:, None] * k * c
    z = (z + z.T) / 2
    t = np.minimum(1, u / (z.sum(1) + 1e-8))
    return z, z * t[:, None] * t


def measure(engine):
    o = setup(engine)
    u, d, a = [o.array(x.astype(np.float32)) for x in witness()]
    packet = packets(o, u, d, a)
    data = {}
    for cap, ref in zip((False, True), dense()):
        x, y = scale(o, u, *packet, cap=cap)
        raw = o.numpy(x @ y.T)
        z = (raw + raw.T) / 2
        data["corrected" if cap else "literal"] = {
            "matrix": z.tolist(),
            "mass": o.numpy(marginal(o, x, y)).tolist(),
        }
    return data


if __name__ == "__main__":
    print(json.dumps(measure(sys.argv[1]), allow_nan=False))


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
