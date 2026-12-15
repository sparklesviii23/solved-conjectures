"""Check the transfer inequality for integer lists with a fixed tail."""

from itertools import accumulate, combinations_with_replacement
from fractions import Fraction as F

count = 0
for n in range(1, 11):
    for entries in combinations_with_replacement(range(6), n):
        tail = [1, 3, 7]
        before = list(accumulate(sorted(entries + tuple(tail), reverse=True)))
        # Every transferred list is bounded by the uniform mean.
        after = list(
            accumulate(sorted([sum(entries)] * n + [n * t for t in tail], reverse=True))
        )
        assert all(s <= n * t for s, t in zip(after, before))
        count += 1
print("Partial sum comparisons:", count)
for n in range(1, 101):
    for j in range(1, 100):
        theta = F(j, 100)
        k = 1 + int(theta * n)
        assert k <= n and (n + k - 1) // k <= 2 / theta
        assert n - k + 1 >= (1 - theta) * n
print("Deletion counts checked for 9,900 parameter pairs.")
