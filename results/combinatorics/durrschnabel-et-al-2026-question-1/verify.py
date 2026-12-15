"""Exhaustive small cases for the dyadic density lemma."""

from itertools import combinations


def intervals(n):
    if n == 1:
        return []
    m = n // 2
    left = intervals(m)
    return left + [(x + m, y + m) for x, y in left] + [(x, n - 1) for x in range(m)]


def check(h, F):
    n = 2**h
    rows = intervals(n)
    assert len(set(rows)) == len(rows) == h * n // 2
    patterns = []
    for k in range(1, n + 1):
        for marks in combinations(range(n), k):
            limits = marks + (n,)
            needs = []
            for i, j in combinations(range(k), 2):
                req = sum(
                    1 << p
                    for p, (x, y) in enumerate(rows)
                    if x == marks[i] and marks[j] <= y < limits[j + 1]
                )
                needs.append(req)
            if all(needs):
                patterns.append((k, sum(1 << x for x in marks), needs))
    patterns.sort(reverse=True)
    opt = [0] * (n + 2)
    checks = 0
    for family in range(1 << len(rows)):
        starts = 0
        counts = [0] * n
        for p, (x, y) in enumerate(rows):
            if family >> p & 1:
                starts |= 1 << x
                counts[x] += 1
        size = sum(counts)
        pairs = sum(c * (c - 1) // 2 for c in counts)
        allowed = starts
        while True:
            largest = next(
                (
                    k
                    for k, m, req in patterns
                    if m & allowed == m and all(family & s for s in req)
                ),
                0,
            )
            for k in range(largest + 1, n + 2):
                opt[k] = max(opt[k], size)
                if k >= 2:
                    upper = sum(
                        2 ** (h - j - 1) * (F[j][min(k - 1, 2**j + 1)] + 2**j)
                        for j in range(h)
                    )
                    assert pairs <= upper
            checks += 1
            if allowed == 2**n - 1:
                break
            allowed = (allowed + 1) | starts
    F.append(opt)
    assert opt[1] == 0 and opt[-1] == len(rows)
    print(f"H={h}: {checks} families with permitted marks, f_k={opt[1:]}")


if __name__ == "__main__":
    F = []
    for h in range(4):
        check(h, F)
