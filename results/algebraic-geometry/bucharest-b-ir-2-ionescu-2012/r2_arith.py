# Round 2. For each coindex g, the pairs (n,k) allowed for a DD manifold with Pic = Z<H>
# (n = k + 2g, 1 <= k <= g, plus k = g+1 = 4 for S^10 at g = 3: source Cor. 3.5), and those also
# allowed for an LQEL manifold with delta = k + 2 (L1(b): 2^floor((delta-1)/2) divides n - delta = 2g - 2).
# Run: python -I r2_arith.py
for g in range(2, 13):
    ks = list(range(1, g + 1)) + ([g + 1] if g == 3 else [])
    ok = [k for k in ks if (2 * g - 2) % (2 ** ((k + 1) // 2)) == 0]
    bad = [(k + 2 * g, k) for k in ks if k not in ok]
    print(f"coindex {g:2d}: (n,k) allowed {[(k+2*g,k) for k in ks]}; LQEL-incompatible {bad}")
