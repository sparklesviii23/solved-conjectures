"""Arithmetic checks only. The measure-zero argument is in paper.tex."""

from itertools import product


def words(k, n):
    vectors = {(0,) * k}
    for _ in range(n):
        vectors = {
            tuple(3 * x + b for x, b in zip(u, d))
            for u in vectors
            for d in product((0, 1), repeat=k)
        }
    assert len(vectors) == 2 ** (k * n)
    return len(vectors)


def fourier(M):
    q = 3**M
    for b in range(1, q + 1):
        for j in range(1, M + 1):
            t = 3**j
            # Twice the distance from b/t to the nearest half integer,
            # multiplied by t, is a positive integer.
            assert abs(2 * (b % t) - t) >= 1
    # pi < 22/7 implies 1 - pi^2/16 > 1/3.
    assert 3 * 22**2 < 2 * 16 * 7**2
    return q


def exponents(k, m):
    M = (k - 1) * m
    L = k * (1 + M * (M + 1) // 2)
    r = M + 2 * L + 4
    log_N = 8 * m**3
    # The checks use pi < 4 and compare integer powers instead of decimals.
    assert 64 * k <= 3 ** (r - M - L)
    assert 3**log_N > M + L + 128 * k * k
    assert 32 * r * 3 ** (2 * L + m) <= 3**log_N


if __name__ == "__main__":
    for k, n in [(2, 8), (3, 5), (4, 4)]:
        print("k, length, distinct coefficient vectors:", k, n, words(k, n))
    print("Nonvanishing factor tests for positive frequencies through", fourier(9))
    for k in range(2, 7):
        for m in range(5 * k**3, 5 * k**3 + 6):
            # Avoid constructing the huge values for this range.
            M = (k - 1) * m
            L = k * (1 + M * (M + 1) // 2)
            r = M + 2 * L + 4
            assert 64 * k <= r - M - L
            assert 8 * m**3 > M + L + 128 * k * k
            assert 8 * m**3 >= 2 * L + m + r and r >= 6
            # 3^r >= 32 r at r=6 and hence above it.
    for m in range(2, 16):
        exponents(2, m)
    print("Arithmetic bounds checked at 44 pairs of parameters.")
