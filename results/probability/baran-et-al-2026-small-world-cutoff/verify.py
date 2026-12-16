"""Finite checks for the small-world cutoff proof. Python 3, standard library."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import prod


def edges(points):
    return [
        (u, v)
        for u, v in combinations(range(len(points)), 2)
        if dist(points[u], points[v]) == 1
    ]


def dist(x, y):
    # For the side-three torus and the binary cube this is Hamming distance.
    return sum(a != b for a, b in zip(x, y))


def rows(n, pairs):
    a = [[] for i in range(n)]
    for x, y in pairs:
        a[x].append(y)
        a[y].append(x)
    return a


def green(a, allowed):
    """Green matrix of the walk killed outside a subset of glued cubes.

    A site has three lattice edges inside the cube, three going to
    the cemetery, and possibly some bridge edges.
    """
    ix = sorted(allowed)
    m = len(ix)
    mat = []
    for x in ix:
        mat.append(
            [Q(x == y) - Q(a[x].count(y), len(a[x]) + 3) for y in ix]
            + [Q(x == y) for y in ix]
        )
    for k in range(m):
        assert mat[k][k] > 0
        den = mat[k][k]
        mat[k] = [p / den for p in mat[k]]
        for j in range(m):
            if k != j and mat[j][k]:
                scale = mat[j][k]
                mat[j] = [p - scale * q for p, q in zip(mat[j], mat[k])]
    return {(x, y): mat[i][m + j] for i, x in enumerate(ix) for j, y in enumerate(ix)}


def bridge_checks():
    base = edges(list(product(range(2), repeat=3)))
    within = [(x + shift, y + shift) for x, y in base for shift in (0, 8, 16)]
    links = [(7, 8), (15, 16)]
    a = rows(24, within + links)
    g = green(a, range(24))

    def hit(x, y):
        return g[x, y] / g[y, y]

    count = 0
    for start in range(8):
        for end in range(16, 24):
            assert 0 < hit(start, end) == hit(start, 8) * hit(8, 16) * hit(16, end)
            count += 1
    for x, y in links:
        # Three possible cemetery exits at each port.
        assert hit(y, x) <= Q(1, 4)
        assert hit(x, y) <= Q(1, 4)
    for missing in links:
        disconnected = green(
            rows(24, within + [e for e in links if e != missing]), range(24)
        )
        assert not disconnected[0, 23]
    bounds = 0
    for start, end in [(0, 8), (8, 16), (16, 23), (15, 16)]:
        ball = {start}
        for radius in range(14):
            outside = {y for x in ball for y in a[x] if y not in ball}
            if end in ball:
                q = green(a, ball)
                inner = q[start, end] / q[end, end]
                error = max((hit(y, end) for y in outside), default=Q(0))
                assert inner <= hit(start, end) <= min(1, inner + error)
                bounds += 1
            ball.update(outside)
    print("bridge factorizations", count)
    print("removed-bridge controls", len(links))
    print("local hitting bounds", bounds)


def torus_checks():
    points = list(product(range(3), repeat=3))
    n = len(points)
    base = edges(points)
    assert len(base) == 3 * n
    norm = sum(Q(1, dist(points[0], x)) for x in points[1:])

    def p(i, j):
        return Q(1, dist(points[i], points[j])) / norm if i != j else Q(0)

    # Test the row likelihood ratio. The rational majorant
    # (1 - s/128)^(-128) is at least exp(s) for 0 <= s <= 1.
    likelihoods = 0
    for i in range(n):
        assert sum(p(i, j) for j in range(n)) == 1
        for size in (0, 1, 6, 13, 20, 25, 26):
            for direction in (1, -1):
                absent = [p(i, (i + direction * j) % n) for j in range(1, size + 1)]
                s = sum(absent, Q(0))
                assert prod(1 - v for v in absent) <= (1 - s / 128) ** 128
                likelihoods += 1
    print("conditional row bounds", likelihoods)

    optional = [(0, 1), (0, 26), (1, 12), (4, 7), (15, 24), (12, 26)]
    t = 6
    xi = Q(2, n + 1)
    nu = [Q(2 * (i + 1), n * (n + 1)) for i in range(n)]
    info = {}
    for mask in range(1 << len(optional)):
        graph = base + [edge for i, edge in enumerate(optional) if mask >> i & 1]
        a = rows(n, graph)
        d = list(map(len, a))
        for sign in (-1, 1):
            values = [(i * i + 2 * i) % 11 - 5 for i in range(n)]
            f = values + [sign * x for x in values]
            cover = sum(
                (f[u] - f[v + n]) ** 2 + (f[u + n] - f[v]) ** 2 for u, v in graph
            )
            assert cover == 2 * sum(
                (values[u] - sign * values[v]) ** 2 for u, v in graph
            )
        law = nu[:]
        b = [Q(0)] * n
        for _ in range(t):
            b = [r + z for r, z in zip(b, law)]
            law = [sum(law[u] / d[u] for u in neighbors) for neighbors in a]
            assert sum(law) == 1
        assert max(b[i] / d[i] for i in range(n)) <= t * xi / 6
        score = sum(max(z - Q(1, n), 0) for z in law)
        info[mask] = d, b, law, score
    toggles = 0
    for mask, (d, b, law, score) in info.items():
        ss = 0
        for i, (u, v) in enumerate(optional):
            _, _, changed, new = info[mask ^ (1 << i)]
            tv = sum(abs(x - y) for x, y in zip(law, changed)) / 2
            assert abs(score - new) <= tv <= b[u] / d[u] + b[v] / d[v]
            c = 1 - p(u, v) if mask >> i & 1 else p(u, v)
            ss += c * (score - new) ** 2
            toggles += 1
        assert ss <= 4 * sum(b[j] ** 2 / d[j] for j in range(n)) <= 4 * t * t * xi / 6
    print("lifted energy identities", len(info) * 2)
    print("single-edge changes", toggles)
    print("squared change bounds", len(info))


if __name__ == "__main__":
    bridge_checks()
    torus_checks()
