"""Finite dyadic and flux checks with rational coordinates."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, pairwise


def adjacent(s, t):
    x, y, a = s
    z, w, b = t
    return ((x + a == z or z + b == x) and max(y, w) < min(y + a, w + b)) or (
        (y + a == w or w + b == y) and max(x, z) < min(x + a, z + b)
    )


def children(s):
    x, y, a = s
    return [(x + i * a / 2, y + j * a / 2, a / 2) for i in (0, 1) for j in (0, 1)]


def inside(s, p):
    x, y, a = s
    return x < p[0] < x + a and y < p[1] < y + a


left = (Q(-1), Q(0), Q(1))
right = (Q(0), Q(0), Q(1))


def side_check():
    leaves = [right]
    s = right
    y = Q(1, 3)
    for level in range(1, 21):
        leaves.remove(s)
        new = children(s)
        leaves.extend(new)
        s = next(c for c in new if c[0] == 0 and c[1] < y < c[1] + c[2])
        linked = [t for t in leaves if adjacent(left, t)]
        assert len(linked) == level + 1
        assert sum(t[2] for t in linked) == 1
        assert all(not (t[1] <= y <= t[1] + t[2]) for t in linked if t != s)
    assert not adjacent(left, (Q(0), Q(1), Q(1)))
    print("nested side refinements", 20)
    print("corner control", 1)


def flux_check():
    squares = [left, right]
    # Refine toward several different terminal squares.
    points = [(Q(1, 3), Q(1, 5)), (Q(2, 3), Q(4, 5)), (Q(3, 5), Q(1, 7))]
    for p in points:
        s = next(c for c in squares if inside(c, p))
        while s[2] > Q(1, 64):
            squares.remove(s)
            squares.extend(children(s))
            s = next(c for c in squares if inside(c, p))
    targets = [next(c for c in squares if inside(c, p)) for p in points]
    assert len(set(targets)) == len(points)
    xs = sorted({x for t in squares for x in (t[0], t[0] + t[2])})
    ys = sorted({y for t in squares for y in (t[1], t[1] + t[2])})
    edge = Counter()
    meet = Counter()
    divergence = Counter()
    total = 0
    for j in range(1, 16):
        for end in points:
            start = (-Q(5, 9), Q(j, 17))
            dx, dy = end[0] - start[0], end[1] - start[1]
            tx = {(x - start[0]) / dx for x in xs}
            ty = {(y - start[1]) / dy for y in ys}
            if any(0 < t < 1 for t in tx & ty):
                continue
            breaks = sorted({Q(0), Q(1)} | {t for t in tx | ty if 0 < t < 1})
            path = []
            for a, b in pairwise(breaks):
                t = (a + b) / 2
                p = (start[0] + t * dx, start[1] + t * dy)
                (cell,) = (s for s in squares if inside(s, p))
                if not path or path[-1] != cell:
                    path.append(cell)
            assert (
                path[0] == left and path[-1] in targets and len(set(path)) == len(path)
            )
            total += 1
            meet.update(path)
            for s, t in pairwise(path):
                assert adjacent(s, t)
                edge[s, t] += 1
                edge[t, s] -= 1
                divergence[s] += 1
                divergence[t] -= 1
    assert total >= 30
    assert divergence[left] == total
    assert sum(divergence[s] for s in targets) == -total
    for s in squares:
        if s != left and s not in targets:
            assert divergence[s] == 0
        assert sum(abs(edge[s, t]) for t in squares) <= 2 * meet[s]
    energy = sum(edge[s, t] ** 2 for s, t in combinations(squares, 2))
    assert 0 < energy <= 2 * sum(meet[s] ** 2 for s in squares)
    print("segment paths", total)
    print("dyadic cells checked for current conservation", len(squares))
    print("edge energy", Q(energy, total**2))


def circle_check():
    # A point on the adjustable arc, at (-1/5,2^j+9/10).
    # All tested ancestor circles miss the ball of radius 1/100.
    count = 0
    for j in range(5, 20):
        x, y = -Q(1, 5), 2**j + Q(9, 10)
        assert (x + Q(1, 2)) ** 2 + (y - 2**j - Q(1, 2)) ** 2 == Q(1, 4)
        for k in range(1, 31):
            r = 2 ** (k - 1)
            for sign in (-1, 1):
                center_x = sign * r
                center_y = (2**j if k <= j else 0) + r
                v = (x - center_x) ** 2 + (y - center_y) ** 2
                assert v < (r - Q(1, 100)) ** 2 or v > (r + Q(1, 100)) ** 2
                count += 1
    print("ancestor circle exclusions", count)


if __name__ == "__main__":
    side_check()
    flux_check()
    circle_check()
