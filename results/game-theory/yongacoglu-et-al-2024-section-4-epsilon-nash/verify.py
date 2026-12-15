"""Finite witness paths. No floating point and no external packages."""

from collections import Counter
from itertools import product

# Three players, two actions. Each code has one bit per opponents' pure
# profile. It gives the action paying 1. The other action pays 0.
players = range(3)
h = 12
profiles = list(product(range(h + 1), repeat=3))
origin = (0, 0, 0)
masks = [sum(1 << i for i in players if x[i]) for x in profiles]
boxes = [[j for j, s in enumerate(masks) if s & ~I == 0] for I in range(8)]


def scaled_regret(code, i, x):
    """Regret multiplied by h**3. The probability of action 1 is x[i]/h."""
    u, v = [x[j] for j in players if j != i]
    gap = sum(
        (u if a else h - u)
        * (v if b else h - v)
        * (2 * ((code >> (2 * a + b)) & 1) - 1)
        for a, b in product(range(2), repeat=2)
    )
    return max(0, h * gap) - x[i] * gap


def active(game, x):
    # Independent evaluation by summing pure profile payoffs.
    def payoff(i, p):
        a, b = [p[j] for j in players if j != i]
        return int(p[i] == ((game[i] >> (2 * a + b)) & 1))

    gains = []
    for i in players:
        val = 0
        change = [0, 0]
        for p in product(range(2), repeat=3):
            mass = 1
            for b, t in zip(p, x):
                mass *= t if b else h - t
            val += mass * payoff(i, p)
            for a in range(2):
                change[a] += mass * payoff(i, p[:i] + (a,) + p[i + 1 :])
        if 4 * (max(change) - val) > h**3:
            gains.append(i)
    return set(gains)


def path(game, table):
    a, b, c = (table[i, game[i]] for i in players)
    D = [u + v + w for u, v, w in zip(a, b, c)]
    queue = [0]
    history = {0: []}
    for I in queue:
        for j in boxes[I]:
            J = D[j]
            if not J:
                return history[I] + [profiles[j]]
            if masks[j] & ~J == 0 and J not in history:
                queue.append(J)
                history[J] = history[I] + [profiles[j]]
    raise AssertionError(("No path on this grid", game))


def check(game, route):
    assert route[0] == origin
    assert len(route) <= 8
    for x, y in zip(route, route[1:]):
        assert {i for i in players if x[i] != y[i]} <= active(game, x)
    assert not active(game, route[-1])


def main():
    table = {
        (i, code): [(4 * scaled_regret(code, i, x) > h**3) << i for x in profiles]
        for i in players
        for code in range(16)
    }
    lengths = Counter()
    for game in product(range(16), repeat=3):
        route = path(game, table)
        check(game, route)
        lengths[len(route) - 1] += 1
    print("Three binary players, tolerance 1/4, denominator 12, start 000")
    print("Verified paths by number of changes", sorted(lengths.items()))
    print("Games", sum(lengths.values()))
    # Player 0 prefers action 1 and has gain exactly 1/4.
    game = (15, 0, 0)
    threshold = (9, 0, 0)
    assert 4 * scaled_regret(game[0], 0, threshold) == h**3
    assert 0 not in active(game, threshold)
    assert 0 in active(game, (8, 0, 0))
    print("Equality freezes player 0. Larger regret permits a move.")


if __name__ == "__main__":
    main()
