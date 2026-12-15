"""Finite comparison of switch reachability, prefix counts and degree lists."""

from itertools import combinations


def all_matchings(labels):
    if not labels:
        yield ()
        return
    a = labels[0]
    for b in labels[1:]:
        rest = [x for x in labels if x not in (a, b)]
        for m in all_matchings(rest):
            yield ((a, b),) + m


def edges(m):
    for e, f in combinations(m, 2):
        a, b, c, d = sorted(e + f)
        chain = [((a, b), (c, d)), ((a, c), (b, d)), ((a, d), (b, c))]
        for new in chain[chain.index((e, f)) + 1 :]:
            yield tuple(sorted((set(m) - {e, f}) | set(new)))


def rank_mask(m, n):
    # Unary encoding: inclusion of masks is coordinatewise comparison.
    mask = 0
    for p in range(1, n):
        for q in range(p, n):
            value = sum(a < p and b >= q for a, b in m)
            mask = (mask << (n // 2)) | ((1 << value) - 1)
    return mask


def degree_lists(m, n):
    other = sorted(set(combinations(range(n), 2)) - set(m))
    lists = set()
    for mask in range(1 << len(other)):
        d = [1] * n
        while mask:
            bit = mask & -mask
            i, j = other[bit.bit_length() - 1]
            d[i] += 1
            d[j] += 1
            mask ^= bit
        if d == sorted(d, reverse=True):
            lists.add(tuple(d))
    return lists


tested = comparable = 0
for n in range(2, 11, 2):
    ms = list(all_matchings(list(range(n))))
    index = {m: i for i, m in enumerate(ms)}
    reach = [1 << i for i in range(len(ms))]
    # A directed switch increases the lexicographic sorted list of pairs.
    for i in reversed(range(len(ms))):
        for successor in edges(ms[i]):
            j = index[successor]
            assert j > i
            reach[i] |= reach[j]
    ranks = [rank_mask(m, n) for m in ms]
    if n <= 6:
        lists = [degree_lists(m, n) for m in ms]
    for i, x in enumerate(ranks):
        for j, y in enumerate(ranks):
            succeeds = bool(reach[i] & (1 << j))
            assert succeeds == (x & y == x)
            if n <= 6:
                assert succeeds == (lists[i] <= lists[j])
            tested += 1
            comparable += succeeds
    print(f"n={n}: {len(ms)} matchings")
print(f"{tested} ordered pairs. {comparable} directed comparisons including equality.")
print("Degree-list inclusions checked by exhaustive graph construction through n=6.")
