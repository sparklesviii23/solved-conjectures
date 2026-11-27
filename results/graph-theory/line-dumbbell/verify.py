"""Exhaust all labelled simple graphs of orders 3 through 6."""
from itertools import combinations


def audit(n):
    pairs = list(combinations(range(n), 2))
    connected = 0
    best = best_bridge = -1
    winners = 0
    for mask in range(1 << len(pairs)):
        edges = [e for i, e in enumerate(pairs) if mask & (1 << i)]
        if len(edges) < n - 1:
            continue
        d = [[0 if i == j else n for j in range(n)] for i in range(n)]
        for u, v in edges:
            d[u][v] = d[v][u] = 1
        for k in range(n):
            for i in range(n):
                for j in range(n):
                    d[i][j] = min(d[i][j], d[i][k] + d[k][j])
        if n in d[0]:
            continue
        connected += 1
        score = sum(1 + min(d[i][j] for i in e for j in f)
                    for e, f in combinations(edges, 2))
        if score > best:
            best, winners = score, 0
        if score == best:
            winners += 1
        # Enumerate proper cuts with vertex 0 on their complementary side.
        for side in range(2, 1 << n, 2):
            if sum(((side >> u) ^ (side >> v)) & 1 for u, v in edges) == 1:
                best_bridge = max(best_bridge, score)
                break
    return n, connected, best, winners, best_bridge


if __name__ == "__main__":
    for order in range(3, 7):
        print(*audit(order))
