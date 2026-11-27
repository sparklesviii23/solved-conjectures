"""All unordered pairs of distinct unrooted binary trees on the same six taxa."""
from collections import Counter
from itertools import combinations, permutations

from eight_leaf_boundary import fitch
from four_state_boundary import partitions


def trees():
    current = [[(0, 6), (1, 6), (2, 6)]]
    for leaf in range(3, 6):
        node = leaf + 4
        current = [edges[:i] + edges[i+1:] + [(u,node), (node,v), (node,leaf)]
                   for edges in current for i, (u,v) in enumerate(edges)]
    return current


def topology(edges):
    neighbors = [[] for _ in range(10)]
    for u, v in edges:
        neighbors[u].append(v)
        neighbors[v].append(u)

    def branch(v, p):
        children = [w for w in neighbors[v] if w != p]
        if not children:
            return v
        return tuple(sorted((branch(w, v) for w in children), key=repr))

    return 0, branch(neighbors[0][0], 0)


def cut_partitions(edges):
    """Group leaves whose path survives deletion of the specified edge subset."""
    costs = {}
    for cuts in range(1 << len(edges)):
        parents = list(range(10))

        def root(v):
            while parents[v] != v:
                v = parents[v]
            return v

        for i, (u,v) in enumerate(edges):
            if not (cuts >> i) & 1:
                parents[root(u)] = root(v)
        components = tuple(root(i) for i in range(6))
        equalities = frozenset((i,j) for i,j in combinations(range(6), 2)
                               if components[i] == components[j])
        costs[equalities] = min(costs.get(equalities, 10), cuts.bit_count())
    return costs


def splits(tree):
    """One smaller side of each internal edge, with either side for a tie."""
    sides = set()
    taxa = frozenset(range(6))

    def visit(branch):
        if isinstance(branch, int):
            return frozenset([branch])
        a, b = branch
        side = visit(a) | visit(b)
        other = taxa - side
        if min(len(side), len(other)) >= 2:
            sides.add(min((side, other), key=lambda s: (len(s), sorted(s))))
        return side

    visit(tree)
    return {s for s in sides if len(s) == 2}, next((s for s in sides if len(s) == 3), None)


def sharp_by_shape(first, second):
    cherries, central = first
    other, cut = second
    if central is not None:
        cherries, other, central, cut = other, cherries, cut, central
    if central is not None or cherries & other:
        return False
    return cut is None or sum(len(c & cut) == 1 for c in cherries) == 1


def sharp_orbits(graphs, topologies, sharp):
    index = {tree: i for i, tree in enumerate(topologies)}
    remaining = set(sharp)
    sizes = []
    while remaining:
        i, j = min(remaining)
        orbit = set()
        stabilizer = 0
        for perm in permutations(range(6)):
            rename = perm + (6, 7, 8, 9)
            pair = tuple(sorted(index[topology([(rename[u], rename[v]) for u, v in graphs[k]])]
                                for k in (i, j)))
            orbit.add(pair)
            stabilizer += pair == (i, j)
        assert orbit <= remaining and len(orbit) * stabilizer == 720
        remaining -= orbit
        sizes.append(len(orbit))
        print("sharp orbit", len(orbit), "stabilizer", stabilizer,
              "representative", topologies[i], topologies[j])
    assert sum(sizes) == len(sharp)


def check():
    chars = list(partitions(6, 6))
    topologies, tables = [], []
    graphs = trees()
    for edges in graphs:
        tree = topology(edges)
        cuts = cut_partitions(edges)
        row = []
        for c, _ in chars:
            allowed = {(i,j) for i,j in combinations(range(6), 2) if c[i] == c[j]}
            score = min(cost for required, cost in cuts.items() if required <= allowed)
            assert score == fitch(c, tree)[1]
            row.append(score)
        topologies.append(tree)
        tables.append(row)
    assert len(chars) == 203 and len(set(topologies)) == len(tables) == 105
    census = Counter()
    sharp = set()
    example = None
    for i,j in combinations(range(len(tables)), 2):
        rows = list(zip(tables[i], tables[j], chars))
        k = max(abs(a-b) for a,b,_ in rows)
        optima = [(r,c,a,b) for a,b,(c,r) in rows if abs(a-b) == k and min(a,b) == r-1]
        best = min(optima)
        census[k,best[0]] += 1
        if (k,best[0]) == (2,3):
            sharp.add((i, j))
            if example is None:
                example = topologies[i], topologies[j], best
    assert census == {(1, 2): 1980, (2, 2): 3060, (2, 3): 420}
    assert sum(census.values()) == 5460 and example is not None
    print("counts (distance, minimum convex-optimal states)", sorted(census.items()))
    print("sharp pair and optimum", example)
    shapes = list(map(splits, topologies))
    predicted = {(i, j) for i, j in combinations(range(105), 2)
                 if sharp_by_shape(shapes[i], shapes[j])}
    assert predicted == sharp
    sharp_orbits(graphs, topologies, sharp)


if __name__ == "__main__":
    check()
