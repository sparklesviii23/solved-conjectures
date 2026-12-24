# leftover of m^k (full polynomial ring, degrees <= D) after the cycle-lemma generator cones u K[x_G(u)]
import itertools, sys
from math import comb
n, k, d, D = map(int, sys.argv[1:5])
def comps(n, s):
    if n == 0:
        if s == 0: yield ()
        return
    for a in range(s + 1):
        for r in comps(n - 1, s - a): yield (a,) + r
def good(w):
    c = [(d - 1) * x - 1 for x in w]; S = sum(c); G = []
    for s in range(n):
        p = 0; ok = True
        for m in range(n - 1):
            p += c[(s + m) % n]
            if p <= S: ok = False; break
        if ok: G.append(s)
    return G
gens = [(u, good(u)) for u in comps(n, k)]
def incone(a):
    cnt = 0
    for u, G in gens:
        if all(a[i] >= u[i] for i in range(n)) and all(a[i] == u[i] for i in range(n) if i not in G): cnt += 1
    return cnt
left = {}
for s in range(k, D + 1):
    for a in comps(n, s):
        c = incone(a)
        assert c <= 1
        if c == 0: left[a] = 1
byd = {}
for a in left: byd[sum(a)] = byd.get(sum(a), 0) + 1
print("leftover by degree:", sorted(byd.items()))
closed = all(tuple(a[j] + (j == i) for j in range(n)) in left for a in left if sum(a) < D for i in range(n))
print("closed under multiplication:", closed)
mins = sorted([a for a in left if not any(a[i] > 0 and tuple(a[j] - (j == i) for j in range(n)) in left for i in range(n))], key=lambda a: (sum(a), a))
print("minimal elements:", len(mins), mins[:40])
