"""Exact local factors, prefix list decoding, and reduced denominators."""
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random

H = ((0, 1), (1, 0), (1, -1))
for symbol, allowed in enumerate(((0,), (1,), (0, 1))):
    assert [s for s in range(3) if sum(H[s][j] for j in allowed) == 0] == [symbol]
assert [(2*a+b)*Q(1, 6) for a, b in H] == [Q(1, 6), Q(1, 3), Q(1, 6)]
print("Local cancellation and virtual factors checked.")

rng = Random(518)
maps = list(product(range(3), repeat=4))
for m in range(2, 7):
    blocks = [[(i, j, f) for i in range(j) for f in maps] for j in range(m)]

    def word(t):
        return tuple(f[2*t[i]+t[j]] for block in blocks[:len(t)] for i, j, f in block)

    codes = {t: word(t) for t in product(range(2), repeat=m)}
    D = len(next(iter(codes.values())))
    assert all(w.count(s) == D//3 for w in codes.values() for s in range(3))
    # Pick a forbidden symbol at each coordinate leaving a chosen pair alive.
    for a, b in (rng.sample(list(codes), 2) for _ in range(10)):
        avoid = [rng.choice(sorted({0, 1, 2}-{u, v})) for u, v in zip(codes[a], codes[b])]
        pool = [()]
        for j in range(m):
            pool = [t+(bit,) for t in pool for bit in (0, 1)
                    if all(u != v for u, v in zip(word(t+(bit,)), avoid))]
            assert len(pool) <= 2
        assert set(pool) == {a, b}
print("Prefix decoding checked on 50 masks with two survivors.")
for m in range(3, 11):
    N = 2**m
    D = 81*m*(m-1)//2
    harmonic = sum(Q(1, i) for i in range(1, N+1))
    value = (Q(2, 2**D)+Q(2**(D//3), 6**D)*harmonic/N)/2**(m+D+1)
    for p in range(N//2+1, N+1):
        if all(p % i for i in range(2, int(p**0.5)+1)):
            assert value.denominator % p == 0
print("Large interval prime factors retained for m = 3 through 10.")
