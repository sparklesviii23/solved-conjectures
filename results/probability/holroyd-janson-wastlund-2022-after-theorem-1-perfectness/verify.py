"""Finite witness enumeration for one-color and bipartite instances."""

from functools import lru_cache
from itertools import combinations
from random import Random


def bits(mask):
    while mask:
        q = mask & -mask
        yield q.bit_length() - 1
        mask ^= q


def instance(rng, bipartite, mode):
    n = 12
    V = (1 << 8) - 1
    pts = rng.sample([(i, j) for i in range(1, 30) for j in range(1, 30)], 8)
    pts += rng.sample([(i, j) for i in (-5, -1, 31, 34) for j in range(1, 30)], 4)
    colors = [rng.randrange(2) for _ in pts]
    edges = list(combinations(range(n), 2))

    def dist(i, j):
        a, b = pts[i]
        x, y = pts[j]
        return (a - x) ** 2 + (b - y) ** 2

    radius = rng.choice([2, 4, 6, 9, 13, 16])
    # A cutoff between squared lengths radius**2 and radius**2+1.
    order = sorted(edges, key=lambda ij: dist(*ij))
    scale = 2 ** (len(order) + 2)
    costs = {}
    for i, (x, y) in enumerate(order):
        if bipartite and colors[x] == colors[y]:
            continue
        r = dist(x, y)
        costs[x, y] = costs[y, x] = 2**i + (0 if mode == "lex" else scale * (r - 400))

    def allowed(i, j):
        return (i, j) in costs

    if mode == "lex":
        L = 2 ** sum(dist(*ij) <= radius**2 for ij in edges)
        # Separate the rank of the cutoff from the next rank.
        for key in list(costs):
            if costs[key] >= L:
                costs[key] *= 2
    else:
        L = scale * (radius**2 - 400) + scale // 2

    @lru_cache(None)
    def perfect(mask):
        if not mask:
            return 0
        i = next(bits(mask))
        rest = mask ^ (1 << i)
        return min(
            (
                costs[i, j] + perfect(rest ^ (1 << j))
                for j in bits(rest)
                if allowed(i, j)
            ),
            default=float("inf"),
        )

    def wins(s):
        vals = [(perfect(s ^ (1 << i)), i) for i in bits(s)]
        cost, i = min(vals)
        if cost == float("inf"):
            return -1
        assert sum(u == cost for u, j in vals) == 1
        return i

    A = set()
    for S in range(1, 1 << n):
        if not S & V or S.bit_count() % 2 == 0:
            continue
        if not bipartite and S & V != V:
            continue
        i = wins(S)
        if i >= 0 and V & (1 << i) and all(not allowed(i, j) for j in bits(V & ~S)):
            A.add(i)
    _, Y = min(
        (perfect(y) - L * (y.bit_count() // 2), y)
        for y in range(V + 1)
        if y.bit_count() % 2 == 0
    )
    U = V ^ Y
    B = sum(
        1 << i
        for i in bits(V)
        if min(*pts[i], 30 - pts[i][0], 30 - pts[i][1]) <= radius
    )
    assert len(A) <= U.bit_count() + (Y & B).bit_count()
    for i, j in combinations(bits(Y), 2):
        assert perfect(Y ^ (1 << i) ^ (1 << j)) >= perfect(Y) - L
    return len(A), not bool(Y & B), len(A) == U.bit_count() + (Y & B).bit_count()


for bipartite in (False, True):
    for mode in ("finite", "lex"):
        rng = Random(317)
        cases = [instance(rng, bipartite, mode) for _ in range(60)]
        print(
            "colors",
            1 + int(bipartite),
            mode,
            "instances",
            len(cases),
            "eligible points",
            sum(x[0] for x in cases),
            "empty covered boundary",
            sum(x[1] for x in cases),
            "tight bounds",
            sum(x[2] for x in cases),
        )
