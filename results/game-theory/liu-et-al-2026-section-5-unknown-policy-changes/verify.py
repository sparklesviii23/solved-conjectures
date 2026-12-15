"""Exact schedule and regret-identity checks, scaled by a common denominator."""

from itertools import product

schedules = checks = 0
for K in range(1, 9):
    for changes in product((0, 1), repeat=K - 1):
        g = [1]
        for c in changes:
            g.append(3 - g[-1] if c else g[-1])
        assert 1 + sum(x != y for x, y in zip(g, g[1:])) == 1 + sum(changes)
        schedules += 1
        # Probabilities of playing one are x/2. Use gamma=1/16.
        for sign in (-1, 1):
            p = [8 + sign * y for y in g]
            assert (
                max(min(x * y + (2 - x) * (16 - y) for y in p) for x in (0, 1, 2)) == 18
            )
            for policy in product((0, 1, 2), repeat=K):
                T = sum(y * (x - 1) for y, x in zip(g, policy))
                reward = sum(x * y + (2 - x) * (16 - y) for x, y in zip(policy, p))
                loss = 18 * K - reward
                assert loss == 2 * (K - sign * T)
                if (T > 0) != (sign == 1):
                    assert loss >= 2 * K
                checks += 1
print(schedules, "switch patterns through eight episodes")
print(checks, "exact policy, schedule and sign checks")
