"""Exact checks for the binary betting rule and the capital cap."""

from fractions import Fraction as F
from itertools import product

half = F(1, 2)
intervals = [(half, F(3, 4)), (F(1, 4), half)]
for bet, (lo, hi) in enumerate(intervals):
    assert lo <= half <= hi
    assert max(2 * (p if bet else 1 - p) for p in (lo, hi)) == 1
for path in product((0, 1), repeat=12):
    capital = 1
    for bit in path:
        forecast = intervals[bit]
        bet = int(forecast[1] == half)
        capital *= 2 * (bit == bet)
    assert capital == 4096
print(
    "Fair forecast is compatible. All 4,096 encoded length-12 paths double at every step."
)
count = 0
for a, b, p, k in product(
    range(13), range(13), [F(i, 8) for i in range(9)], range(1, 4)
):
    value = (1 - p) * a + p * b
    cap = 2**k
    assert (1 - p) * min(a, cap) + p * min(b, cap) <= min(value, cap)
    count += 1
print("One-step cap inequalities:", count)
