import itertools, sys
from collections import Counter
n, k, d, D = map(int, sys.argv[1:5])
exec(open('fullleft.py').read().split('left = {}')[0].split('n, k, d, D = map')[0])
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
    for u, G in gens:
        if all(a[i] >= u[i] for i in range(n)) and all(a[i] == u[i] for i in range(n) if i not in G): return True
    return False
def stat(a):
    c = [(d - 1) * x - 1 for x in a]
    # global min of the walk over a full period, counted: minimal proper-prefix sums from each start
    res = []
    for s in range(n):
        p = 0; mn = 10**9
        for m in range(n):
            p += c[(s + m) % n]; mn = min(mn, p)
        res.append(mn)
    return res
tab = Counter()
for s in range(k, D + 1):
    for a in comps(n, s):
        inJ = not incone(a)
        st = stat(a)
        key = (s, min(st), sum(1 for x in st if x == min(st)))
        tab[(key, inJ)] += 1
for (key, inJ), v in sorted(tab.items()): print(key, "J" if inJ else "cone", v)
