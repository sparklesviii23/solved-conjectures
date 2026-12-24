"""Check the lower-bound family G_3(p)^{box r} box K_p^{box s} (k = D = 3r+s).

For each instance: diameter, that every eccentricity equals D, the largest number
of targets in L* within distance D-1 of one vertex (claimed <= (2r+s) p^{r+s-1}),
the resulting lower bound ceil(|L*| / maxcov) on any (2-1/k)-approximate diameter
certificate, and n, m, n^{1/k}, m^{1/k}. Exact minimum certificates for small cases.
"""
import math
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from graphs import product_family, apsp, num_edges, cover_sets, min_cover

CASES = [(1, 0, p) for p in (3, 4, 5, 6, 8, 12, 20, 30)] + \
        [(1, 1, p) for p in (3, 4, 6, 9)] + \
        [(1, 2, p) for p in (3, 4, 5)] + \
        [(2, 0, p) for p in (3, 4, 5)] + \
        [(2, 1, p) for p in (3, 4)]

EXACT_MAX_N = 64

print("r s p | n m D allEccD | maxcov claim |L*| LB | n^(1/k) m^(1/k) | exact_min")
ok = True
for r, s, p in CASES:
    adj, L = product_family(p, r, s)
    n, m = len(adj), num_edges(adj)
    dist = apsp(adj)
    ecc = [max(row) for row in dist]
    D = max(ecc)
    k = 3 * r + s
    self_centered = min(ecc) == D
    maxcov = max(sum(1 for l in L if dist[x][l] <= D - 1) for x in range(n))
    claim = (2 * r + s) * p ** (r + s - 1)
    LB = -(-len(L) // maxcov)
    exact = "-"
    if n <= EXACT_MAX_N:
        sets, _, _ = cover_sets(dist, 2 * k - 1, k)  # ratio (2k-1)/k
        size, chosen = min_cover(sets, (1 << n) - 1)
        exact = size
    good = (D == k) and self_centered and maxcov <= claim
    ok &= good
    print(f"{r} {s} {p:2d} | {n:4d} {m:6d} {D} {self_centered} | {maxcov:4d} {claim:4d} "
          f"{len(L):4d} {LB:3d} | {n ** (1 / k):6.2f} {m ** (1 / k):6.2f} | {exact}"
          + ("" if good else "  FAIL"))
    sys.stdout.flush()
print("ALL CHECKS PASS" if ok else "SOME CHECK FAILED")
