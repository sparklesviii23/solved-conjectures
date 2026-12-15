"""Exact small games and a separate rotation check. Uses only Python 3."""

from functools import lru_cache
from itertools import combinations, permutations
from math import inf


def bits(x):
    while x:
        b = x & -x
        yield b
        x -= b


def submasks(x):
    yield 0
    y = x
    while y:
        yield y
        y = (y - 1) & x


def check_game(n, q, num, den):
    # All balances are integer multiples of 1/den.
    vertices = range(n)
    edges = list(combinations(vertices, 2))
    universe = (1 << len(edges)) - 1
    index = {frozenset(e): 1 << i for i, e in enumerate(edges)}
    cycles = []
    for p in permutations(range(1, n)):
        if p[0] > p[-1]:
            continue
        p = (0,) + p
        cycles.append(sum(index[frozenset((p[i - 1], p[i]))] for i in vertices))

    @lru_cache(None)
    def hamilton(x):
        return any(x & c == c for c in cycles)

    @lru_cache(None)
    def need(x, y):
        if hamilton(x):
            return inf
        if not hamilton(universe ^ y):
            return 0
        free = universe ^ x ^ y
        worst = 0
        for e in bits(free):
            if hamilton(x | e):
                return inf
            best = inf
            for z in submasks(free ^ e):
                b = z.bit_count()
                delta = (b - q) * (den if b > q else num)
                if delta >= best:
                    continue
                best = min(best, max(0, need(x | e, y | z) + delta))
                if best == 0:
                    break
            worst = max(worst, best)
        return worst

    @lru_cache(None)
    def forward(x, y, cash):
        if hamilton(x):
            return False
        if not hamilton(universe ^ y):
            return True
        free = universe ^ x ^ y
        for e in bits(free):
            options = tuple(bits(free ^ e))
            # Extra Breaker edges cost one unit each; saving pays num/den.
            for b in range(min(q + cash // den, len(options)), -1, -1):
                balance = cash + (q - b) * (num if b <= q else den)
                if any(
                    forward(x | e, y | sum(s), balance)
                    for s in combinations(options, b)
                ):
                    break
            else:
                return False
        return True

    assert not hamilton(0) and hamilton(universe)
    count = 0
    positive = 0
    for x in range(universe + 1):
        for y in submasks(universe ^ x):
            if hamilton(x) or not hamilton(universe ^ y):
                continue
            c = need(x, y)
            if c == inf:
                assert not forward(x, y, len(edges) * den)
            else:
                assert forward(x, y, c)
                if c > 0:
                    positive += 1
                    assert not forward(x, y, c - 1)
            count += 1
    assert (need(0, 0) == 0) == (q >= 1)
    return count, positive


def check_rotations(n):
    # Relabel an original path as (0,1,...,n-1). Enumerate chords,
    # possible prescribed pairs, and all rotations about singletons.
    chords = [(i, j) for i in range(n) for j in range(i + 2, n)]
    checks = 0
    for pairs in range(1 << (n - 1)):
        if pairs & (pairs << 1):
            continue
        prescribed = {(i, i + 1) for i in range(n - 1) if pairs >> i & 1}
        singles = set(range(n)) - {u for e in prescribed for u in e}
        for mask in range(1 << len(chords)):
            adj = [{v for v in range(n) if abs(v - u) == 1} for u in range(n)]
            for j, (u, v) in enumerate(chords):
                if mask >> j & 1:
                    adj[u].add(v)
                    adj[v].add(u)
            original = tuple(range(n))
            stack = [original]
            seen = {original}
            while stack:
                path = stack.pop()
                assert all(
                    abs(path.index(i) - path.index(j)) == 1 for i, j in prescribed
                )
                for i in range(1, n - 2):
                    if path[i] in singles & adj[path[-1]]:
                        new = path[: i + 1] + path[i + 1 :][::-1]
                        if new not in seen:
                            seen.add(new)
                            stack.append(new)
            ends = {p[-1] for p in seen}
            targets = set.union(*(adj[v] for v in ends)) & singles
            allowed = ends | {0} | {v + d for v in ends for d in (-1, 1)}
            assert targets <= allowed
            assert len(targets) <= 3 * len(ends) + 1
            checks += 1
    return checks


if __name__ == "__main__":
    total = positive = 0
    for n in range(3, 6):
        for q in range(3):
            for num, den in [(0, 1), (1, 3), (1, 2), (2, 3), (1, 1)]:
                t, p = check_game(n, q, num, den)
                total += t
                positive += p
        print(f"K{n}: initial threshold 1 for the tested savings rates.")
    print("Nonterminal state and parameter combinations:", total)
    print("Positive finite minimum balances:", positive)
    print(
        "Path, chord and prescribed pair tests:",
        sum(check_rotations(n) for n in range(3, 7)),
    )
