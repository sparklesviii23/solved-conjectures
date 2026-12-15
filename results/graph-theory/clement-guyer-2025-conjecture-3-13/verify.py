"""Exhaustive topologically ordered cases and exact extremal examples."""

from itertools import combinations


def bridgeless(adj):
    n = len(adj)
    for skip in range(n):
        seen = {0 if skip else 1}
        todo = list(seen)
        while todo:
            i = todo.pop()
            for j in adj[i]:
                if j != skip and j not in seen:
                    seen.add(j)
                    todo.append(j)
        if len(seen) != n - 1:
            return False
    return True


def search(n):
    m = 2 * n
    prev = [0] * m
    counts = [1] + [0] * (m - 1)
    adj = [set() for _ in range(m)]
    total = best = 0

    def visit(i):
        nonlocal total, best
        if i == m - 1:
            if prev[i] == 3 and bridgeless(adj):
                total += 1
                best = max(best, counts[i])
                assert (counts[i] - 1) ** 2 <= 3**n
            return
        if i and prev[i] not in (1, 2):
            return
        available = [j for j in range(i + 1, m) if prev[j] < 2 + (j == m - 1)]
        for dest in combinations(available, 3 - prev[i]):
            if not prev[i + 1] and i + 1 not in dest:
                continue
            for j in dest:
                prev[j] += 1
                counts[j] += counts[i]
                adj[j].add(i)
                adj[i].add(j)
            visit(i + 1)
            for j in dest:
                prev[j] -= 1
                counts[j] -= counts[i]
                adj[j].remove(i)
                adj[i].remove(j)

    visit(0)
    print(m, "vertices,", total, "ordered graphs, maximum", best)
    if n % 2 == 0:
        assert best == 3 ** (n // 2) + 1


def chain(k):
    paths = [1] + [0] * (4 * k - 1)
    for i in range(len(paths) - 1):
        paths[i + 1] += paths[i]
        if i % 4 in (0, 1):
            paths[i + 2] += paths[i]
    paths[-1] += 1
    assert paths[-1] == 3**k + 1


if __name__ == "__main__":
    for n in range(2, 6):
        search(n)
    for k in range(1, 101):
        chain(k)
    print("Equality for 100 chains with 4 to 400 vertices")
