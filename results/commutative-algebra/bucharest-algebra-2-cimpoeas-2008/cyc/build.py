# build.py k d out : build the Stanley decomposition of m^k, n = (k+1)(d-1)+1, given by Theorem B
# (stage-0 cones u K[x_G(u)], cores x^w x_sigma K[x_tau] from HS interval partitions), and write it as
# HVZ poset intervals [c, c'] (c' = c with the free coordinates raised to k), one "c c'" per line (digits).
# HS partitions: cert/hs_r<r>_d<d>*.txt (orbits expanded); sets of the core family not covered by a
# certificate interval are taken as singleton intervals [rho, rho] (they have size >= d).
import sys, itertools, glob, os
k, d = int(sys.argv[1]), int(sys.argv[2]); n = (k + 1) * (d - 1) + 1; w_ = d - 1
assert k + 1 <= 9
def good(x):
    c = [(d - 1) * t - 1 for t in x]; S = sum(c); G = []
    for s in range(n):
        p = 0; ok = True
        for m in range(n - 1):
            p += c[(s + m) % n]
            if p <= S: ok = False; break
        if ok: G.append(s)
    return G
def comps(m, s):
    if m == 0:
        if s == 0: yield ()
        return
    for a in range(s + 1):
        for rr in comps(m - 1, s - a): yield (a,) + rr
def hs_partition(r):
    # list of (F, G) bitmask intervals covering all window-hitting subsets of Z_r (window d-1)
    def hits(s): return all(any(s >> ((t + q) % r) & 1 for q in range(w_)) for t in range(r))
    ints = []
    if r - 1 >= 0 and (r - d) // (d - 1) >= d - 2:   # j >= d-2: all singletons
        pass
    else:
        fs = sorted(glob.glob(f'cert/hs_r{r}_d{d}.txt') + glob.glob(f'cert/hs_r{r}_d{d}_s*.txt'))
        assert fs, f"no HS certificate for r={r} d={d}"
        fn = fs[0]; step = int(fn.split('_s')[-1].split('.')[0]) if '_s' in fn else 0
        M = (1 << r) - 1
        rot = lambda x, t: ((x << t) | (x >> (r - t))) & M if t % r else x
        seen = set()
        for l in open(fn):
            F, G = (int(t, 16) for t in l.split())
            orb = [(F, G)]
            if step:
                a = step
                while a % r:
                    p = (rot(F, a % r), rot(G, a % r))
                    if p == (F, G): break
                    orb.append(p); a += step
            for p in orb:
                if p not in seen: seen.add(p); ints.append(p)
    cov = set()
    for F, G in ints:
        X = G & ~F; sub = X
        while True:
            cov.add(F | sub)
            if sub == 0: break
            sub = (sub - 1) & X
    for s in range(1 << r):
        if s not in cov and hits(s): ints.append((s, s))
    return ints
HS = {}
out = open(sys.argv[3], "w"); cnt = 0
for e in range(k + 1):
    j = k - e
    for wv in comps(n, e):
        G = good(wv); r = len(G); assert r == d + j * (d - 1)
        if j == 0:
            c = list(wv); top = [k if i in G else c[i] for i in range(n)]
            out.write("".join(map(str, c)) + " " + "".join(map(str, top)) + "\n"); cnt += 1
            continue
        for F, Gm in HS[r] if r in HS else HS.setdefault(r, hs_partition(r)):
            c = list(wv)
            for t in range(r):
                if F >> t & 1: c[G[t]] += 1
            R = [G[t] for t in range(r) if Gm >> t & 1]
            top = [k if i in R else c[i] for i in range(n)]
            assert max(c) <= k
            out.write("".join(map(str, c)) + " " + "".join(map(str, top)) + "\n"); cnt += 1
print(f"built k={k} d={d} n={n}: {cnt} intervals")
