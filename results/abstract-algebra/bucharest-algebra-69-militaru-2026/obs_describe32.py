"""Presentations for the failing groups 32_33, 32_40, 32_45, 32_46 of the library:
search for a metacyclic presentation <a,b | a^m, b^k = a^s, b a b^-1 = a^r>
(order m*k), else a semidirect product N:K with N = <x> x <y> abelian of rank <= 2.
Usage: python -I obs_describe32.py"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from obs_core import *
from obs_groups import library
def metacyclic(G):
    n = G.n
    best = None
    for a in range(n):
        A = G.closure([a]); m = len(A)
        if not all(G.conj(g, a) in A for g in range(n)): continue
        for b in range(n):
            if len(G.closure([a, b])) != n: continue
            # smallest k with b^k in A
            k, x = 1, b
            while x not in A: x = G.m(x, b); k += 1
            if m * k != n: continue
            s = next(t for t in range(m) if G.closure([a]) and pow_(G, a, t) == x)
            c = G.conj(b, a)
            r = next(t for t in range(m) if pow_(G, a, t) == c)
            cand = (m, k, s, r)
            if best is None or cand < best: best = cand
    return best
def pow_(G, a, t):
    x = G.e
    for _ in range(t): x = G.m(x, a)
    return x
for (n, k, G) in library(32):
    if n == 32 and k in (33, 40, 45, 46):
        print("32_%d" % k, "metacyclic (m,k,s,r):", metacyclic(G))

# split decompositions N:K (signature = element-order counts) and action kernel size
from collections import Counter
def sig(G, H):
    return tuple(sorted(Counter(G.order(a) for a in H).items()))
for (n, k, G) in library(32):
    if n == 32 and k in (33, 45, 46):
        subs = G.subgroups()
        norm = [N for N in subs if all(G.conj(g, x) in N for g in range(n) for x in N)]
        found = set()
        for N in norm:
            if len(N) in (1, 32): continue
            for K in subs:
                if len(N) * len(K) == 32 and len(N & K) == 1:
                    ker = [x for x in K if all(G.conj(x, y) == y for y in N)]
                    found.add((sig(G, N), sig(G, K), len(ker)))
        print("32_%d split decompositions (sig N, sig K, |kernel of action|):" % k, sorted(found) if found else "none")
# non-abelian groups of order 32 with |Z| = 2 and exponent 8
for (n, k, G) in library(32):
    if n == 32 and not G.is_abelian() and len(G.center()) == 2 and max(G.order(a) for a in range(n)) == 8:
        print("32_%d |Z|=2 exponent 8 involutions:" % k, sum(1 for a in range(n) if G.order(a) == 2))
