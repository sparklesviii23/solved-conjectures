"""Arithmetic and finite graph checks. These do not simulate the high dimension."""

from fractions import Fraction as F
from heapq import heappop, heappush
from itertools import product


def constants():
    q = 1000
    eta = F(1, 10**7)
    slack = F("998.9998")
    k = F(".992")
    assert q * (1 - eta) - 1 > slack
    assert q * (1 + eta) - slack == F("1.0003")
    assert F("1.0003") + F(".0022") < F("1.003")
    assert k * F("1.003") < F(".9955") < F(".996")
    assert k + F(".9955") - slack + F(".996") * (q - 1) < -2
    assert k * slack / q > F(".99")
    assert F(".75") * F(".99") > F(".74")
    assert 2 * F(".27") - F(".74") < 0
    assert 1 + 6 * (F(".27") - F(".74")) < -1
    assert F(".9") * F(".99") == F(".891")
    assert 1 + F(".01") - q * F(".0004") == F(".61")
    assert max(F(".24") + F(".61"), F(".902")) < F(".92") < 1 - 5 * F(".011")
    assert 10 + 10 * q - 16 * q == -5990
    assert 10 + 100 - q == -890
    assert 81 + 17 - 500 == -402
    assert F(2) / (1 - F(1, 32)) < 5
    # Compare each term of the band count with n/a^5 at n>=a^2500.
    # All exponents of a below are negative, so a=2 is sufficient.
    a = F(2)
    assert (
        a**7
        * (
            12 / a**100
            + 2 / a**10
            + 3 / a**2500
            + 6 / a**890
            + a**17 * (1 / a**2500 + 6 / a**890)
        )
        < 1
    )
    l = 4096
    assert 2 ** (l // 100) > 10 * l
    assert (l + 1) ** 100 < 2 * l**100
    assert 1000 * 480 * (2000 * (l + 1) + 1) < 2 ** (l - 1)
    assert 1000 * (4 * l + 1) * 9 * 2 ** (2 * l) < 2**8300
    print("Exponent, summability, band and dimension inequalities passed")


def grid(costs):
    # Three rows, three columns. Each horizontal or vertical line has one cost.
    edges = {}
    for x, y in product(range(3), repeat=2):
        edges[x, y] = []
        for z in range(3):
            if abs(z - x) == 1:
                edges[x, y].append(((z, y), costs[y]))
            if abs(z - y) == 1:
                edges[x, y].append(((x, z), costs[3 + x]))
    return edges


def check_grid(edges):
    origin = (0, 0)
    # Reveal costs of edges adjacent to settled vertices only.
    queue = [(0, origin, None)]
    t = {}
    parents = {}
    while queue:
        time, v, prev = heappop(queue)
        if v in t:
            continue
        t[v] = time
        parents[v] = prev
        for w, c in edges[v]:
            if w not in t:
                heappush(queue, (time + c, w, v))
    # Independent relaxation with all edge costs in view.
    d = {v: 10**6 for v in edges}
    d[origin] = 0
    for _ in range(len(edges) - 1):
        for v in edges:
            for w, c in edges[v]:
                d[w] = min(d[w], d[v] + c)
    assert d == t
    for v in t:
        path = [v]
        while parents[path[-1]] is not None:
            path.append(parents[path[-1]])
        for i, z in enumerate(path):
            for j in range(i + 2, len(path)):
                w = path[j]
                if w[0] != z[0] and w[1] != z[1]:
                    continue
                step = (
                    z[0] + (w[0] > z[0]) - (w[0] < z[0]),
                    z[1] + (w[1] > z[1]) - (w[1] < z[1]),
                )
                unit = dict(edges[z])[step]
                length = abs(w[0] - z[0]) + abs(w[1] - z[1])
                assert t[z] - t[w] <= unit * length


constants()
for costs in product((1, 2, 7), repeat=6):
    check_grid(grid(costs))
print("Search times and straight-segment comparisons on 729 weighted grids passed")
