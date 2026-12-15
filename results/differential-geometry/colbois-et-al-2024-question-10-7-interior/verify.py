"""Exact Fourier check for one perturbation of constant speed."""

from collections import defaultdict
from fractions import Fraction as Q


def check(n, a):
    # Coefficients in the exp(ikx) basis.
    trial = {0: -a / 2, n: Q(1, 2), -n: Q(1, 2), 2 * n: a / 4, -2 * n: a / 4}
    speed = {0: Q(1), n: a / 2, -n: a / 2}
    residual = defaultdict(Q)
    for k, v in trial.items():
        residual[k] += abs(k) * v
        for ell, w in speed.items():
            residual[k + ell] -= n * v * w
    actual = {k: v for k, v in residual.items() if v}
    expected = {}
    for sign in (-1, 1):
        expected[sign * n] = n * a * a / 8
        expected[sign * 3 * n] = -n * a * a / 8
    assert actual == expected
    # The projection onto constants in the perturbed inner product vanishes.
    assert sum(trial[-k] * v for k, v in speed.items()) == 0


count = 0
for n in range(1, 101):
    for power in (4, 8, 16, 32, 64):
        check(n, Q(1, 2**power))
        count += 1
print(f"Exact single-stage residuals and weighted means checked: {count}")

# Normalize by exp(-s). When |cos y| <= 1/2, |sin y| >= 1/2 as well.
small = Q(1, 8)
cut = Q(1, 2)
assert 1 - cut**2 >= cut**2
assert (1 + small) / (cut - small) == 3
# Beyond the strip r <= a/4. Bound the total of the oscillations and
# the error in units of a, for a <= 1 and |E| <= a/16.
assert Q(1, 4) + Q(1, 2) * Q(1, 4) ** 2 + Q(1, 16) < Q(1, 2)
print("Slope bound 3 and outer strip sign checked.")
