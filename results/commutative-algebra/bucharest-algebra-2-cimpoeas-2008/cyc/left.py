import itertools, sys
n, k, d = map(int, sys.argv[1:4])
def good(w, thr=None):
    c = [(d - 1) * x - 1 for x in w]; S = sum(c); T = S if thr is None else thr; G = []
    for s in range(n):
        p = 0; ok = True
        for m in range(n - 1):
            p += c[(s + m) % n]
            if p <= T: ok = False; break
        if ok: G.append(s)
    return G
rho = lambda a: sum(1 for x in a if x == k)
P = [a for a in itertools.product(range(k + 1), repeat=n) if sum(a) >= k]
C = set()
for u in P:
    if sum(u) != k: continue
    G = good(u); e = tuple(k if i in G else u[i] for i in range(n))
    for a in itertools.product(*[range(u[i], e[i] + 1) for i in range(n)]): C.add(a)
L = sorted([a for a in P if rho(a) < d and a not in C], key=lambda a: (sum(a), a))
for a in L[:int(sys.argv[4]) if len(sys.argv) > 4 else 60]:
    c = [(d - 1) * x - 1 for x in a]
    print(sum(a), a, "rho", rho(a), "S", sum(c))
