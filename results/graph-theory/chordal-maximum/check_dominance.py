"""Audit strong pointwise domination on small labelled simple graphs."""
from collections import deque
from itertools import combinations, permutations


def connected_after_deletion(adj, removed):
    remaining = set(range(len(adj))) - {removed}
    stack = [min(remaining)]
    seen = set(stack)
    while stack:
        for v in adj[stack.pop()] - seen - {removed}:
            stack.append(v)
            seen.add(v)
    return seen == remaining


def chordal(adj):
    remaining = set(range(len(adj)))
    while remaining:
        for v in remaining:
            if all(b in adj[a] for a, b in combinations(adj[v] & remaining, 2)):
                break
        else:
            return False
        remaining.remove(v)
    return True


def distances(arcs, n):
    adj = [[] for _ in range(n)]
    for u, v in arcs:
        adj[u].append(v)
    entries = []
    for s in range(n):
        row = {s: 0}
        q = deque([s])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if v not in row:
                    row[v] = 1 + row[u]
                    q.append(v)
        entries.extend(row.get(v, 0) for v in range(n) if v != s)
    return tuple(entries)


def audit(n):
    edges = list(combinations(range(n), 2))
    graphs = orientations = failures = c18_failures = 0
    seen_masks = set()
    indices = {e: i for i, e in enumerate(edges)}
    for mask in range(1 << len(edges)):
        if mask in seen_masks:
            continue
        selected = [e for i, e in enumerate(edges) if mask >> i & 1]
        adj = [set() for _ in range(n)]
        for a, b in selected:
            adj[a].add(b)
            adj[b].add(a)
        if not chordal(adj) or not all(connected_after_deletion(adj, v) for v in range(n)):
            continue
        orbit = {sum(1 << indices[tuple(sorted((perm[a], perm[b])))] for a, b in selected)
                for perm in permutations(range(n))}
        seen_masks.update(orbit)
        graphs += len(orbit)
        rows = []
        for signs in range(1 << len(selected)):
            arcs = [edge[::-1] if signs >> i & 1 else edge for i, edge in enumerate(selected)]
            rows.append(distances(arcs, n))
        orientations += len(rows) * len(orbit)
        strong = [row for row in rows if all(row)]
        c18_failures += len(orbit) * (max(map(sum, strong)) != max(map(sum, rows)))
        compatible = {}
        for i in range(n * (n - 1)):
            for d in range(2, n):
                bits = bytearray((len(strong) + 7) // 8)
                for j, s in enumerate(strong):
                    if s[i] >= d:
                        bits[j // 8] |= 1 << (j % 8)
                compatible[i, d] = int.from_bytes(bits, "little")
        for signs, row in enumerate(rows):
            if all(row):
                continue
            demands = [(i, d) for i, d in enumerate(row) if d > 1]
            candidates = (1 << len(strong)) - 1
            for demand in demands:
                candidates &= compatible[demand]
            if not candidates:
                if failures == 0:
                    print('first obstruction', n, selected, signs, row, flush=True)
                failures += len(orbit)
    print(n, graphs, orientations, failures, c18_failures, flush=True)


if __name__ == '__main__':
    for size in range(3, 7):
        audit(size)
