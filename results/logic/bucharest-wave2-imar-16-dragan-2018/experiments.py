"""Exact minimum (2-1/k)-approximate diameter certificates on small graphs, and
checks of the constructive upper bounds (Propositions 3-5 of answer.md).

Part A: exact minimum certificate sizes (k = 3, 4) for random G(n,p), grids,
random trees, cycles with chords (n <= 36). Reports the largest ratio size/n^{1/k}.
Part B: on random graphs of diameter 3 and 4 (n up to 400) build the certificates
of Propositions 4 and 5 and check them with the certificate condition.
"""
import math
import random
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from graphs import (apsp, bfs, cover_sets, min_cover, is_certificate, gnp, grid,
                    random_tree, cycle_chords, num_edges)

rng = random.Random(20261224)


def exact(adj, k):
    dist = apsp(adj)
    sets, ecc, D = cover_sets(dist, 2 * k - 1, k)
    size, _ = min_cover(sets, (1 << len(adj)) - 1)
    return size, D


def partA():
    fams = []
    for n in (16, 24, 32):
        for pr in (0.12, 0.2, 0.35):
            for _ in range(3):
                fams.append(("gnp", gnp(n, pr, rng)))
    for a, b in ((3, 3), (4, 4), (5, 5), (3, 9), (6, 6)):
        fams.append((f"grid{a}x{b}", grid(a, b)))
    for n in (16, 24, 32):
        for _ in range(3):
            fams.append(("tree", random_tree(n, rng)))
    for n in (18, 24, 30, 36):
        for c in (0, 2, 4, 8):
            fams.append((f"cyc+{c}", cycle_chords(n, c, rng)))
    worst = {3: (0, None), 4: (0, None)}
    print("family n D | min cert k=3  k=4")
    for name, adj in fams:
        n = len(adj)
        row = []
        for k in (3, 4):
            size, D = exact(adj, k)
            row.append(size)
            ratio = size / n ** (1 / k)
            if ratio > worst[k][0]:
                worst[k] = (ratio, (name, n, D, size))
        print(f"{name:9s} {n:3d} {D:2d} | {row[0]:3d} {row[1]:3d}")
        sys.stdout.flush()
    for k in (3, 4):
        print(f"max size/n^(1/{k}) = {worst[k][0]:.3f} at {worst[k][1]}")


def hitting(family, universe_list):
    """Greedy hitting set for a list of sets (python sets)."""
    left = [set(f) for f in family]
    H = []
    while left:
        cnt = {}
        for f in left:
            for x in f:
                cnt[x] = cnt.get(x, 0) + 1
        x = max(cnt, key=cnt.get)
        H.append(x)
        left = [f for f in left if x not in f]
    return H


def nearest(dist, v, q):
    return set(sorted(range(len(dist)), key=lambda u: (dist[v][u], u))[:q])


def prop5_d4(adj, dist):
    """Certificate for diameter-4 graphs following Proposition 5 (greedy hitting)."""
    n = len(adj)
    deg = [len(a) for a in adj]
    y = min(range(n), key=lambda v: deg[v])
    candA = [y] + list(adj[y])
    q = max(1, math.ceil(math.sqrt(n * (deg[y] + 1))))
    S = hitting([nearest(dist, v, q) for v in range(n)], None)
    far = [v for v in range(n) if min(dist[v][x] for x in S) > 3]
    if not far:
        cand = S
    else:
        w = far[0]
        S2 = [u for u in range(n) if dist[w][u] == 2]
        T = hitting([set(adj[u]) | {u} for u in S2], None)
        cand = [w] + T
    return min((candA, cand), key=len)


def prop4_d3(adj, dist):
    n = len(adj)
    y = min(range(n), key=lambda v: len(adj[v]))
    return [y] + list(adj[y])


def partB():
    print("Part B: constructive certificates on random graphs")
    for target_D, n_list, prs in ((3, (100, 200, 400), (0.2, 0.13, 0.09)),
                                  (4, (100, 200, 400), (0.08, 0.05, 0.035))):
        for n, pr in zip(n_list, prs):
            for _ in range(4):
                adj = gnp(n, pr, rng)
                dist = apsp(adj)
                D = max(max(r) for r in dist)
                if D != target_D:
                    print(f"  n={n} p={pr}: D={D} (skip)")
                    continue
                k = D
                U = prop4_d3(adj, dist) if D == 3 else prop5_d4(adj, dist)
                ok = is_certificate(dist, U, 2 * k - 1, k)
                m = num_edges(adj)
                print(f"  D={D} n={n} m={m} |U|={len(U)} valid={ok} "
                      f"m^(1/k)={m ** (1 / k):.2f} n^(1/k)={n ** (1 / k):.2f}")
                sys.stdout.flush()


if __name__ == "__main__":
    partA()
    partB()
