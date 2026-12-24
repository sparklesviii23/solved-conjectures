import itertools, sys
def comps(n, s, cap):
    if n == 0:
        if s == 0: yield ()
        return
    for a in range(min(s, cap) + 1):
        for r in comps(n - 1, s - a, cap): yield (a,) + r
def good(w, n, d):
    c = [(d - 1) * x - 1 for x in w]; S = sum(c)
    G = []
    for s in range(n):
        ok = True; p = 0
        for m in range(n - 1):
            p += c[(s + m) % n]
            if p <= S: ok = False; break
        if ok: G.append(s)
    return G, S
def main():
  for k in range(1, 6):
    for d in range(2, 5):
        n = (k + 1) * (d - 1) + 1
        if n > 11: continue
        U = list(comps(n, k, k)); V = list(comps(n, k + 1, k))
        img = {}; bad = 0; kok = True
        for u in U:
            G, S = good(u, n, d)
            assert len(G) == d, (u, G)
            if any(u[i] == k and i not in G for i in range(n)): kok = False
            for i in G:
                if u[i] < k:
                    v = list(u); v[i] += 1; v = tuple(v)
                    img[v] = img.get(v, 0) + 1
        ok = all(img.get(v, 0) == 1 for v in V) and len(img) == len(V)
        print(k, d, n, "R contains k-coords:", kok, " level k+1 bijection:", ok, len(U), len(V))
