# (c) 2026 Vlad-Andrei Pomirleanu
from functools import lru_cache
import numpy as np
import pytest
from sigma.partition import inside, WEIGHTS, INIT, STACK


def enumerate_valid(x):
    @lru_cache(None)
    def states(i, j):
        if i > j:
            return [()]
        out = list(states(i + 1, j))
        for k in range(i + 4, j + 1):
            if WEIGHTS[x[i], x[k]]:
                out.extend(
                    ((i, k),) + a + b for a in states(i + 1, k - 1) for b in states(k + 1, j)
                )
        return out

    def weight(q):
        z = 1.0
        for i, j in q:
            if (i - 1, j + 1) in q:
                s = STACK
            elif (i + 1, j - 1) in q:
                s = INIT
            else:
                return 0.0
            z *= s * WEIGHTS[x[i], x[j]]
        return z

    return {q: weight(q) for q in states(0, len(x) - 1) if weight(q) > 0}


@pytest.mark.parametrize("seed", [1, 6, 9, 10, 15, 20, 30, 31, 32])
def test_exhaustive(seed):
    x = np.random.default_rng(seed).integers(0, 4, 16)
    if seed == 1:
        x = np.arange(16) % 2 + 1
    v = inside(x)
    cases = enumerate_valid(x)
    total = sum(cases.values())
    pred = tuple(map(tuple, v.pairs))
    assert abs(np.log(total) - v.log_z) < 1.0e-12
    assert abs(np.log(max(cases.values())) - v.log_mode) < 1.0e-12
    assert abs(cases[pred] - max(cases.values())) < 1.0e-10
    p = np.zeros_like(v.p, dtype=float)
    for q, z in cases.items():
        for i, j in q:
            p[i, j] += z / total
            p[j, i] += z / total
    assert abs(v.p - p).max() < 1.0e-6
    assert abs(v.open - (1 - p.sum(1))).max() < 1.0e-6


def test_band():
    y = np.zeros(301, dtype=np.uint8)
    y[:18] = np.arange(18) % 2 + 1
    v = inside(y)
    assert v.banded and v.p.shape == (301, 96)
    cases = enumerate_valid(y[:18])
    # The band disallows two distinct nested helices.
    rods = {}
    for q, w in cases.items():
        if all(
            not (a < i < j < b)
            or ((i - a) == b - j and all((a + h, b - h) in q for h in range(i - a)))
            for a, b in q
            for i, j in q
        ):
            rods[q] = w
    assert abs(np.log(sum(rods.values())) - v.log_z) < 1.0e-10
    for i in range(18):
        for j in range(i + 1, 18):
            expected = sum(w for q, w in rods.items() if (i, j) in q) / sum(rods.values())
            assert abs(float(v.p[i, j - i]) - expected) < 1.0e-6


def test_unpaired():
    z = inside([0] * 48)
    assert z.p.sum() == 0 and np.all(z.open == 1) and not len(z.pairs)
