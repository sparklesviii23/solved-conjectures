"""Small exact checks for the two likelihood ratios and residual correction."""

from fractions import Fraction as F
from itertools import product, combinations
from math import prod

words = list(product((0, 1), repeat=4))
zero = (0,) * 4
count = 0
for rho, q in product((F(1, 10), F(1, 4)), (F(1, 2), F(3, 5), F(9, 10))):

    def bern(a, x):
        return prod(a if bit else 1 - a for bit in x)

    def channel(x, y):
        return bern(rho, [a ^ b for a, b in zip(x, y)])

    for x in words:
        assert (
            sum(channel(zero, y) * channel(x, y) / channel(zero, y) for y in words) == 1
        )
        count += 1
    for y in words:
        marginal = bern(rho + (1 - 2 * rho) * q, y)
        assert sum(bern(q, x) * channel(x, y) / marginal for x in words) == 1
        count += 1
print(f"{count} exact conditional likelihood checks.")

bins = [set(range(i, i + 3)) for i in range(0, 9, 3)]
count = 0
for bits in product(range(2), repeat=9):
    S = {i for i, v in enumerate(bits) if v}
    for words in product(*[[None, *sorted(b)] if S & b else [None] for b in bins]):
        H = set(words) - {None}
        U = S - H
        checked = set().union(*(b & H for b in bins if b & U))
        assert U | (H - checked) | (S & checked) == S
        count += 1
print(f"{count} residual correction cases on three bins of size three.")

# Check the deletion identity with history-dependent pools.
rho = F(1, 5)
total = 0
for k in range(1, 6):
    for conf in combinations(range(5), k):
        S = set(conf)

        def walk(hist, mass):
            if len(hist) == 4:
                return [F(0)] * (k + 1)
            pool = {i for i in range(5) if (3 * i + sum(hist) + len(hist)) % 5 < 2}
            bit = int(bool(pool & S))
            diffs = [int(bit != int(bool(pool & (S - {j})))) for j in conf]
            here = [mass * d for d in diffs + [int(len(S & pool) == 1)]]
            for t in (0, 1):
                child = walk(hist + [t], mass * (rho if t != bit else 1 - rho))
                here = [a + b for a, b in zip(here, child)]
            return here

        vals = walk([], F(1))
        assert sum(vals[:-1]) == vals[-1]
        total += 1
print(f"Deletion counts agreed for {total} hidden sets under adaptive tests.")
