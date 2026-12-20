# (c) 2026 Vlad-Andrei Pomirleanu
import numpy as np
import pytest
from gate import dense
from verify_omega2 import verify_matrix


def test_interval():
    # Fixed-point intervals enclose all divisions by positive numbers.
    unit = 10**30

    def coeff(i, k, cut):
        if not 0 <= i < 16:
            return 0
        return 1000 if (i < cut) == (k < 4) else 1

    K = [
        [
            sum(
                coeff(i + t, k, 8) * coeff(j - t, k, 12)
                for k in range(8)
                for t in range(-2, 3)
            )
            * unit
            // 4000000
            for j in range(16)
        ]
        for i in range(16)
    ]

    def update(A, v):
        def step(row):
            l, h = [
                unit // 10**8 * unit + sum(a * b[k] for a, b in zip(row, v))
                for k in range(2)
            ]
            numerator = unit**3 // 2
            return numerator // h, (numerator + l - 1) // l

        return [step(row) for row in A]

    c = [(unit, unit)] * 16
    for _ in range(4):
        r = update(K, c)
        c = update(zip(*K), r)
    lower = sum(
        r[6][0] * K[6][j] * c[j][0] + r[j][0] * K[j][6] * c[6][0] for j in range(16)
    )
    assert lower * 10000 > 5198 * 2 * unit**3


@pytest.mark.parametrize("bad", [np.nan, np.inf, 1.0])
def test_corrupt(bad):
    z = dense()[0]
    for key in ("matrix", "mass"):
        record = dict(matrix=z.copy(), mass=z.sum(1))
        record[key].flat[0] = bad
        with pytest.raises(ValueError):
            verify_matrix(record, z)
