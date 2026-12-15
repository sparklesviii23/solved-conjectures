"""Integer checks for the path estimates in the renorming argument."""

from itertools import product


def model(n):
    # Units of 1/n^3 for values of the original functionals on nodes.
    scale = n**3
    nodes = [()]
    fvals = {(): {}}
    b = {}
    paths = [()]
    for k in range(1, n + 1):
        fresh = []
        for parent in paths:
            pair = [parent + (i,) for i in (0, 1)]
            for node in pair:
                vals = {f: fvals[parent].get(f, 0) + 1 for f in nodes if f}
                for sibling in pair:
                    vals[sibling] = scale if sibling == node else (-1) ** k * scale
                fvals[node] = vals
                b[node] = 1 if node[-1] else -1  # units of 1/16
            nodes.extend(pair)
            fresh.extend(pair)
        paths = fresh
    prefixes = {p: tuple(p[:j] for j in range(1, n + 1)) for p in paths}
    offsets = {p: sum(b[t] for t in prefixes[p]) for p in paths}
    count = 0
    for p, q in product(paths, repeat=2):
        a = sum(fvals[p].get(t, 0) for t in prefixes[q])
        if p == q:
            assert abs(a - n * scale) <= n * n
        else:
            j = next(i + 1 for i in range(n) if p[i] != q[i])
            assert abs(a) <= j * scale + n * n
            assert abs(offsets[p] - offsets[q]) <= 2 * (n - j + 1)
        # Clear the denominator 16 n^4 from the scaling estimate.
        assert (
            abs(16 * a + scale * offsets[q])
            <= 16 * n * scale + 16 * n * n + scale * abs(offsets[p]) + 2 * scale
        )
        count += 1
    return count


print(
    "Ordered path pairs in binary trees, depths 1 through 8:",
    sum(model(n) for n in range(1, 9)),
)
count = 0
for n in range(1, 1001):
    for j in range(1, n + 1):
        assert 8 * j + n - j + 1 <= 8 * n + 1
        count += 1
print("First divergence estimates through depth 1000:", count)
