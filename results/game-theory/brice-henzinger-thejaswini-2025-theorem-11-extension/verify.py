"""Two players can stop, or pass with a risk of a third terminal."""

from fractions import Fraction as F
from functools import lru_cache
from itertools import product

pairs = list(product((0, 1), repeat=2))  # 0 stop, 1 pass
signs = (-1, 0, 1)


def utility(x, rho):
    return (1 - F(2) ** (-rho * x)) / rho if rho else F(x)


@lru_cache(None)
def solve(i, rewards, risk, chance):
    g = [utility(x, risk) for x in rewards]
    # At vertex j, stopping pays g[j]. Passing reaches the other
    # vertex with probability chance[j] and pays g[2] otherwise.
    val = {}
    for p in pairs:
        b = [chance[j] * p[j] for j in range(2)]
        a = [(1 - b[j]) * g[2 if p[j] else j] for j in range(2)]
        det = 1 - b[0] * b[1]
        val[p] = tuple(
            (a[j] + b[j] * a[1 - j]) / det if det else F(0) for j in range(2)
        )
    for p, v in val.items():
        if all(
            (q[i] != p[i] or w[j] >= v[j])
            and (q[1 - i] != p[1 - i] or w[j] <= v[j])
            for q, w in val.items()
            for j in range(2)
        ):
            assert max(g[i], chance[i] * v[1 - i] + (1 - chance[i]) * g[2]) == v[i]
            return p[i], v, val
    raise AssertionError("no positional saddle")


total = 0
for rewards in product(signs, repeat=6):
    for risks in product(signs, repeat=2):
        for chance in product((F(1), F(1, 2)), repeat=2):
            data = [solve(i, rewards[i::2], risks[i], chance) for i in range(2)]
            policy = tuple(d[0] for d in data)
            for _, v, val in data:
                assert all(x >= y for x, y in zip(val[policy], v))
            total += 1
print(total, "games at base 2. Both security bounds and first departures checked.")
