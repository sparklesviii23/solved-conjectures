"""Rational checks for conditional tests, waiting and exponential tilts."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import factorial, prod

# Give one pair exactly one label, or no edge. Test distinct slots.
# The vector holds joint masses of a slot and all tests so far failing.
tests = 0
for slots in range(1, 7):
    for K in (F(1, 5), F(2, 3), F(1)):
        for factors in product((F(0), F(1, 2), F(1)), repeat=slots):
            mass = [K / slots] * slots + [1 - K]
            survival = F(1)
            for i, factor in enumerate(factors):
                desired = K * factor / slots
                hit = mass[i] / sum(mass)
                assert hit >= K / slots
                coin = desired / hit
                assert 0 <= coin <= 1
                assert mass[i] * coin == survival * desired
                mass[i] *= 1 - coin
                survival *= 1 - desired
                assert sum(mass) == survival
                tests += 1
print(tests, "single-label tests with exact conditional acceptance probabilities.")


def convolution(measure, steps):
    state = {(0, 0): F(1)}
    for _ in range(steps):
        new = defaultdict(F)
        for (x, y), p in state.items():
            for (i, j), q in measure.items():
                new[x + i, y + j] += p * q
        state = dict(new)
    return state


# A particle waits and has additional possible births in its own cube.
mu = {
    (0, 0): F(5, 4),
    (-1, 0): F(1, 4),
    (1, 0): F(1, 4),
    (0, -1): F(1, 4),
    (0, 1): F(1, 4),
}
count = 0
for m in range(1, 13):
    base = convolution(mu, m)
    assert sum(base.values()) == sum(mu.values()) ** m
    for z in (F(3, 2), F(2), F(4)):
        Z = sum(q * z**x for (x, y), q in mu.items())
        law = {(x, y): q * z**x / Z for (x, y), q in mu.items()}
        tilted = convolution(law, m)
        for (x, y), p in base.items():
            assert tilted[x, y] * Z**m == p * z**x
            count += 1
        counts = {k: int(m * p) for k, p in law.items() if k != (0, 0)}
        counts[0, 0] = m - sum(counts.values())
        L = counts[1, 0] - counts[-1, 0]
        assert counts[0, 1] == counts[0, -1]
        lower = (factorial(m) // prod(factorial(i) for i in counts.values())) * prod(
            mu[k] ** i for k, i in counts.items()
        )
        assert lower <= base[L, 0]
print(count, "tilted displacement identities and 36 multinomial lower bounds.")
