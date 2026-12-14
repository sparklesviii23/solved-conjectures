"""Check the gcd sum and the sign quotient independently."""
from math import gcd

N = 500
phi = [sum(gcd(q, s) == 1 for s in range(q)) for q in range(N + 1)]
prefix = [sum(phi[:q + 1]) for q in range(N + 1)]
total = count = 0
for d in range(1, N + 1):
    seen = set()
    for s in range(d):
        g = gcd(d, s)
        total += g
        for k in range(g):
            seen.add((min(s, -s % d), min(k, -k % g)))
    count += len(seen)
    assert total == sum(h * prefix[d // h] for h in range(1, d + 1))
    assert count <= total <= 4 * count
    if d in (1, 10, 100, N):
        print("d up to", d, "representatives", total, "sign orbits", count)
