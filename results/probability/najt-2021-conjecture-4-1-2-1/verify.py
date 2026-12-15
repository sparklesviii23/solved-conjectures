"""Enumerate all connected partitions and check conditional exploration counts."""

from collections import Counter


def check(n):
    V = range(n * n)
    edges = [
        (i, j)
        for i in V
        for j in V
        if i < j and abs(i // n - j // n) + abs(i % n - j % n) == 1
    ]
    adj = [{v for v in V if (u, v) in edges or (v, u) in edges} for u in V]

    def blocks(mask):
        labels = list(V)
        for k, (i, j) in enumerate(edges):
            if mask >> k & 1:
                a, b = labels[i], labels[j]
                labels = [a if t == b else t for t in labels]
        return tuple(min(u for u in V if labels[u] == v) for v in labels)

    partitions = {blocks(mask) for mask in range(1 << len(edges))}
    counts = Counter()
    for root in V:
        for lab in partitions:
            R = {root}
            D = set()
            while new := set().union(*(adj[u] for u in R)) - R - D:
                v = min(new)
                accepted = lab[v] == lab[root]
                counts[(root, tuple(sorted(R)), tuple(sorted(D)), v), accepted] += 1
                (R if accepted else D).add(v)
            assert R == {i for i in V if lab[i] == lab[root]}
    histories = {key for key, answer in counts}
    for key in histories:
        assert counts[key, True] <= counts[key, False]
    # Check the injection used in the lower bound with full rows.
    signatures = set()
    for lab in partitions:
        if any(len(set(lab[i * n : (i + 1) * n])) == 1 for i in range(n)):
            continue
        for row in range(n):
            mask = bits = 0
            for k, (i, j) in enumerate(edges):
                a, b = i // n == row, j // n == row
                same = lab[i] == lab[j]
                if a or b:
                    bits |= same << k
                mask |= ((a and b) or (not a and not b and same)) << k
            result = blocks(mask)
            assert [
                i for i in range(n) if len(set(result[i * n : (i + 1) * n])) == 1
            ] == [row]
            assert (result, bits) not in signatures
            signatures.add((result, bits))
    print(
        n,
        "by",
        n,
        "partitions:",
        len(partitions),
        "histories:",
        len(histories),
        "segment records:",
        len(signatures),
    )


for n in (2, 3):
    check(n)
