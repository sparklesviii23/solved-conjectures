"""Check the separating graph and small products over the field of order five."""

from functools import cache
from itertools import combinations
from math import prod


def bits(mask):
    while mask:
        b = mask & -mask
        yield b
        mask ^= b


@cache
def trees(mask):
    if mask.bit_count() == 1:
        return (mask,)
    result = []
    left = (mask - 1) & mask
    while left:
        if left & (mask & -mask):
            for a in trees(left):
                for b in trees(mask ^ left):
                    result.append((a, b))
        left = (left - 1) & mask
    return tuple(result)


def check(n):
    whole = (1 << n) - 1
    edge = {a | b: 1 << i for i, (a, b) in enumerate(combinations(bits(whole), 2))}

    @cache
    def cuts(t):
        if isinstance(t, int):
            return t, (), 0
        a, c, u = cuts(t[0])
        b, d, v = cuts(t[1])
        cross = sum(edge[i | j] for i in bits(a) for j in bits(b))
        # Flip both child graphs. The new root has bit zero.
        alternating = (u | v) ^ (sum(c) + sum(d))
        return a | b, c + d + (cross,), alternating

    ts = trees(whole)
    assert len(ts) == prod(range(1, 2 * n - 1, 2))
    special = {cuts(t)[2]: t for t in ts}
    assert len(special) == len(ts)
    hits = 0
    for t in ts:
        _, c, _ = cuts(t)
        unions = [0]
        for x in c:
            unions += [x | z for z in unions]
        for z in unions:
            if z in special:
                assert special[z] == t
                hits += 1
    assert hits == len(ts)
    print("leaves", n, "unique characters", hits)
    if n > 5:
        return
    # Each vector is a pair of n-bit words over F_2.
    # Use eta=2 over F_5. Evaluate the entire product without pruning.
    for graph in range(1 << len(edge)):
        vectors = {
            i: i | (sum(j for j in bits(i - 1) if graph & edge[i | j]) << n)
            for i in bits(whole)
        }
        full = whole
        for v in vectors.values():
            full ^= v & ~whole

        @cache
        def product(t):
            if isinstance(t, int):
                return {vectors[t]: 1}
            result = {}
            for u, a in product(t[0]).items():
                for v, b in product(t[1]).items():
                    assert u != v
                    pairing = ((u >> n) & v) ^ ((v >> n) & u)
                    if pairing.bit_count() % 2:
                        for k, sign in ((u, 1), (v, 1), (u ^ v, -1)):
                            result[k] = (result.get(k, 0) + sign * a * b) % 5
            return result

        for t in ts:
            indicator = all((x & graph).bit_count() % 2 for x in cuts(t)[1])
            assert product(t).get(full, 0) == ((-1) ** (n - 1) * indicator) % 5
        product.cache_clear()
    print("direct evaluations", len(ts) << len(edge))


if __name__ == "__main__":
    for n in range(1, 8):
        check(n)
