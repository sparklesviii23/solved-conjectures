"""Smallest leaf count allowing distance three to require four convex states."""

from collections import Counter
from four_state_boundary import fitch_step, partitions


# Leaf 7 is the outgroup in the parenthesizations. Suppressing the binary
# root yields the two unrooted graphs in EDGES, each with six internal vertices.
TREES = (
    (((((((0, 1), 2), 3), 4), 5), 6), 7),
    (((3, 5), (((1, 2), 4), (0, 6))), 7),
)
EDGES = (
    [(0,8),(1,8),(8,9),(2,9),(9,10),(3,10),(10,11),(4,11),
     (11,12),(5,12),(12,13),(6,13),(7,13)],
    [(3,8),(5,8),(1,9),(2,9),(9,10),(4,10),(0,11),(6,11),
     (10,12),(11,12),(8,13),(12,13),(7,13)],
)


def fitch(colors, tree):
    if isinstance(tree, int):
        return 1 << colors[tree], 0
    return fitch_step(fitch(colors, tree[0]), fitch(colors, tree[1]))


def cut_scores(edges):
    """Cut edges, then allow equal colors on different components."""
    best = {}
    for cut in range(1 << len(edges)):
        parent = list(range(14))

        def component(v):
            while v != parent[v]:
                v = parent[v]
            return v

        for i, (u, v) in enumerate(edges):
            if not (cut >> i) & 1:
                parent[component(u)] = component(v)
        names = {}
        partition = tuple(names.setdefault(component(v), len(names)) for v in range(8))
        cost = cut.bit_count()
        best[partition] = min(cost, best.get(partition, cost))

    # Every refinement can reach each of its coarsenings by successive merges.
    for r in range(8, 1, -1):
        for colors, used in partitions(8, r):
            if used != r or colors not in best:
                continue
            for a in range(r):
                for b in range(a):
                    names = {}
                    merged = tuple(names.setdefault(b if x == a else x, len(names))
                                   for x in colors)
                    best[merged] = min(best[colors], best.get(merged, best[colors]))
    return best


def check():
    exact = [cut_scores(edges) for edges in EDGES]
    seen = Counter()
    best_convex = {}
    overall = 0
    for colors, r in partitions(8, 8):
        scores = tuple(fitch(colors, t)[1] for t in TREES)
        assert scores == tuple(table[colors] for table in exact)
        delta = abs(scores[0] - scores[1])
        overall = max(overall, delta)
        if min(scores) == r - 1:
            best_convex[r] = max(best_convex.get(r, 0), delta)
        seen[r] += 1
    witness = (0, 0, 1, 1, 2, 2, 3, 3)
    scores = tuple(table[witness] for table in exact)
    assert sum(seen.values()) == 4140 and overall == 3 and scores == (3, 6)
    assert max(best_convex[r] for r in (1, 2, 3)) < 3
    print("partitions", sum(seen.values()), "distance", overall)
    print("maximum convex gap by state count", sorted(best_convex.items()))
    print("witness", witness, "scores", scores)


if __name__ == "__main__":
    check()
