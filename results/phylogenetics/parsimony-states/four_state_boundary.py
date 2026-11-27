"""Exact distance and minimum convex-optimal state count for one 12-taxon pair."""

from collections import Counter
from itertools import product


def partitions(n, limit):
    """Restricted-growth strings, one per partition into at most limit blocks."""
    def extend(prefix, used):
        if len(prefix) == n:
            yield prefix, used
            return
        for state in range(min(used + 1, limit)):
            yield from extend(prefix + (state,), max(used, state + 1))

    yield from extend((0,), 1)


def fitch_step(left, right):
    a, x = left
    b, y = right
    return (a & b or a | b), x + y + int(not (a & b))


def quartet(states, crossed):
    a, b, c, d = ((1 << s, 0) for s in states)
    if crossed:
        b, c = c, b
    return fitch_step(fitch_step(a, b), fitch_step(c, d))


def direct(states, center, crossed):
    """Minimize changes on all seven edges with the center state prescribed."""
    a, b, c, d = states
    if crossed:
        b, c = c, b
    palette = set(states) | {center}
    return min((a != x) + (b != x) + (c != y) + (d != y) +
               (x != z) + (y != z) + (z != center)
               for x, y, z in product(palette, repeat=3))


def check():
    conditional = Counter()
    for pattern, _ in partitions(5, 5):
        states, center = pattern[:4], pattern[4]
        scores = []
        for crossed in (False, True):
            mask, changes = quartet(states, crossed)
            cost = changes + int(not (mask & (1 << center)))
            assert cost == direct(states, center, crossed)
            scores.append(cost)
        if scores[0] != scores[1]:
            assert min(scores) >= 1
        conditional[scores[1] - scores[0]] += 1
    assert sum(conditional.values()) == 52 and max(map(abs, conditional)) == 1

    # Three disjoint quartets meet at the same degree-three central vertex.
    # Rooting on the edge to the third quartet gives this binary expression.
    def score(colors, crossed):
        a, b, c = (quartet(colors[i:i + 4], crossed) for i in (0, 4, 8))
        return fitch_step(fitch_step(a, b), c)[1]

    seen, best_convex, best_any = Counter(), {}, {}
    for colors, r in partitions(12, 3):
        t, u = score(colors, False), score(colors, True)
        gap = abs(t - u)
        seen[r] += 1
        best_any[r] = max(best_any.get(r, 0), gap)
        if min(t, u) == r - 1:
            best_convex[r] = max(best_convex.get(r, 0), gap)
    assert dict(seen) == {1: 1, 2: 2047, 3: 86526}
    assert max(best_convex.values()) < 3
    witness = (0, 0, 1, 1, 0, 0, 2, 2, 0, 0, 3, 3)
    scores = tuple(score(witness, crossed) for crossed in (False, True))
    # Independent full-tree minimization via exact conditional assignments.
    direct_scores = tuple(min(sum(direct(witness[i:i + 4], center, crossed)
                                      for i in (0, 4, 8)) for center in set(witness))
                          for crossed in (False, True))
    assert scores == direct_scores == (3, 6)
    print("conditional signed gaps", dict(sorted(conditional.items())))
    print("partitions by used states", dict(seen))
    print("maximum convex gap", best_convex, "maximum unrestricted gap", best_any)
    binary = (0, 0, 1, 1) * 3
    binary_scores = tuple(score(binary, crossed) for crossed in (False, True))
    assert binary_scores == (3, 6)
    print("two-state nonconvex witness", binary, "scores", binary_scores)
    print("four-state convex witness", witness, "scores", scores)


if __name__ == "__main__":
    check()
