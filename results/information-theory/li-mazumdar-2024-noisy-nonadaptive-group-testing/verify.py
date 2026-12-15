"""Small deterministic tests. The asymptotic error bounds are in the proof."""

from itertools import product
from heapq import heappop, heappush


def walks():
    for a in range(3):
        for steps in product(range(2), repeat=3):
            path = [a]
            for s in steps:
                path.append((path[-1] + s) % 3)
            yield path


all_walks = list(walks())
for bits in product(range(2), repeat=12):  # already masked
    score = list(bits[:3])
    for j in range(1, 4):
        score = [max(score[x], score[x - 1]) + bits[3 * j + x] for x in range(3)]
    direct = max(sum(bits[3 * j + x] for j, x in enumerate(w)) for w in all_walks)
    assert max(score) == direct
print("Walk dynamic program agrees on all 4096 bit arrays.")


def ancestors(v):
    path = []
    while v:
        path.append(v)
        v //= 2
    return path[::-1]


paths = {v: ancestors(v) for v in range(1, 16)}
runs = 0
for signs in product((-1, 1), repeat=14):
    label = (0, 0) + signs
    score = {v: sum(label[w] for w in path) for v, path in paths.items()}
    draw = {
        v: max(score[a] - score[b] for b in path for a in paths[b])
        for v, path in paths.items()
    }
    for targets in ({10}, {8, 9, 15}, {10, 12}):
        single = len(targets) == 1
        true = set().union(*(paths[v] for v in targets))
        H = max(draw[v] for v in targets)
        remaining = targets.copy()
        q = [(0, 1, 0, 0)]
        while remaining:
            key, v, peak, priority = heappop(q)
            assert priority == draw[v]
            if single:
                assert key == -score[v]
            else:
                assert key == priority <= H
            if v not in true:
                r = max(u for u in paths[v] if u in true)
                if single:
                    i = paths[10].index(r)
                    assert score[v] >= min(score[j] for j in paths[10][i + 1:])
                else:
                    assert score[v] - score[r] >= -H
            if v >= 8:
                remaining.discard(v)
                continue
            for w in (2 * v, 2 * v + 1):
                new_peak = max(peak, score[w])
                new_pr = max(priority, new_peak - score[w])
                heappush(q, (-score[w] if single else new_pr, w, new_peak, new_pr))
        runs += 1
print(runs, "searches. Prefix comparisons and maximum losses checked.")
