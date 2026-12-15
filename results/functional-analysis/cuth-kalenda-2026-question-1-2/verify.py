"""Finite rational checks of bounds used in the proof."""

from fractions import Fraction as Q
from itertools import product

count = 0
for r, x, z, err in product(range(1, 13), range(1, 25), range(1, 17), range(6)):
    if x < r or z < r:
        continue
    for eta in [Q(1, 21), Q(1, 50), Q(1, 1000)]:
        # x=p(x), z=p(z), r=inf p, and e bounds the two approximation errors.
        pz = r + eta * (z - r) / 4
        e = eta * err / 12
        if pz < (1 + eta / 4) * r and e < eta * r / 2:
            assert x + 2 * pz + e < (3 + eta) * x
            count += 1
print(f"{count} strict distance-profile bounds passed.")

last = Q(-1)
for k in range(5, 31):
    eta = Q(1, 2**k)
    a = Q(1, 4)
    lip = Q(1)
    sizes = []
    floor = a
    for j in range(1, 21):
        scale = floor / 2
        floor = scale / 3
        sizes.append((floor, eta * scale / (2**j)))
        lip = max(2 + eta, lip + eta / (2**j))
        assert lip <= 2 + 2 * eta < 3 + eta
    for j, (rho, _) in enumerate(sizes):
        assert sum(t for _, t in sizes[j + 1 :]) <= eta * rho
    assert sum(t for _, t in sizes) <= eta * a
    assert 1 + 3 * eta <= 3 + eta
    estimate = ((1 - 12 * eta) * (1 - 6 * eta) - 12 * eta * (3 + eta)) / (3 + eta)
    assert Q(1, 3) - 19 * eta <= estimate < Q(1, 3)
    assert last < estimate
    last = estimate
print("26 tolerances and 20 successive scales each passed.")
print(
    "These tests check inequalities only. The extraction and limit arguments are in the paper."
)
