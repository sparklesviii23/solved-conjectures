"""Simulate switches using exact gap/velocity ratios from the two matrices."""

from fractions import Fraction as F

d = F(1, 100)
A = [[0, 0, 1], [1, 0, 0], [0, 1, 0], [F(51, 100), d, F(51, 100)]]
B = [[1, 0, 0], [0, 1, 0], [0, 0, 1], [F(49, 100), F(51, 100), 0]]
cycle = [(0, 0), (3, 0), (1, 0), (1, 1), (2, 1), (2, 2), (0, 2)]
P = [[1, 1, 1], [1, 0, 1], [1, 0, 0]]
assert all(sum(a * b for a, b in zip(row, col)) > 0 for row in P for col in zip(*P))


def step(r, c, profile):
    i, j = profile
    dr, dc = [row[j] for row in A], B[i]
    hits = []
    for side, s, v, lead in [(0, r, dr, i), (1, c, dc, j)]:
        assert max(s) == s[lead]
        for k in range(len(s)):
            if k != lead and s[k] == s[lead]:
                assert v[k] < v[lead]
            if v[k] > v[lead]:
                hits.append((F(s[lead] - s[k]) / (v[k] - v[lead]), side, k))
    hits.sort()
    duration, side, new = hits[0]
    assert duration > 0
    assert len(hits) == 1 or hits[1][0] > duration
    r = [x + duration * v for x, v in zip(r, dr)]
    c = [x + duration * v for x, v in zip(c, dc)]
    return r, c, (i, new) if side else (new, j)


def scores(a, b, v, h, M, N):
    return [M, M - a, M - b, M - F(a, 2) + d * h], [N, N - v, N]


def simulate(a, b, v, h):
    M, N = 5, 11
    r, c = scores(a, b, v, h, M, N)
    profile = cycle[0]
    for _ in range(10):
        for expected in cycle:
            assert profile == expected
            r, c, profile = step(r, c, profile)
        assert profile == cycle[0]
        for _ in range(3):
            M, N, h = M + a + v, N + a, h + 2 * a + v
            a, b, v = a + b + v, a + v, a
            assert 0 < v <= b <= a <= 3 * v and 0 < h <= 5 * a
        assert (r, c) == scores(a, b, v, h, M, N)


count = 0
for v in range(1, 5):
    for a in range(v, 3 * v + 1):
        for b in range(v, a + 1):
            for h in (1, 2 * a, 5 * a):
                simulate(a, b, v, h)
                count += 1
print(f"{count} initial sections, {count * 10} returns, {count * 70} switches.")
print("All exact best-response profiles, crossing times and return identities passed.")
print("The square of the three-gap matrix is positive.")
