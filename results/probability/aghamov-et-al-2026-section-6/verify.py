"""Enumerate ordered DAGs. Sum full assignments with integer weights."""

from itertools import combinations

B = 2**32


def connected(pa, i, j, Z):
    # Moralize the ancestral graph, then remove the conditioning set.
    n = len(pa)
    nodes = (1 << i) | (1 << j) | Z
    adj = [0] * n
    for v in reversed(range(n)):
        if nodes >> v & 1:
            nodes |= pa[v]
            family = pa[v] | (1 << v)
            for w in range(n):
                if family >> w & 1:
                    adj[w] |= family
    reached = 1 << i
    while True:
        old = reached
        for v in range(n):
            if reached >> v & 1:
                reached |= adj[v] & ~Z
        if old == reached:
            return bool(reached >> j & 1)


for n in range(2, 6):
    edges = list(combinations(range(n), 2))
    hits = misses = 0
    for mask in range(1 << len(edges)):
        pa = [0] * n
        for h, (i, j) in enumerate(edges):
            if mask >> h & 1:
                pa[j] |= 1 << i
        # The common denominator of joint probabilities is B**(2*n).
        moment = []
        for x in range(1 << n):
            weight = 1
            for v in range(n):
                one = B + (1 << (x & pa[v]).bit_count()) - 1
                weight *= one if x >> v & 1 else B * B - one
            moment.append(weight)
        for i in range(n):
            for x in range(1 << n):
                if not x >> i & 1:
                    moment[x] += moment[x | (1 << i)]
        assert moment[0] == B ** (2 * n)
        for i, j in edges:
            a, b = 1 << i, 1 << j
            for Z in range(1 << n):
                if Z & (a | b):
                    continue
                delta = moment[Z | a | b] * moment[Z] - moment[Z | a] * moment[Z | b]
                if connected(pa, i, j, Z):
                    assert delta > 0
                    hits += 1
                else:
                    assert delta == 0
                    misses += 1
    print(
        n, "vertices", 1 << len(edges), "ordered DAGs", hits, "positive", misses, "zero"
    )
