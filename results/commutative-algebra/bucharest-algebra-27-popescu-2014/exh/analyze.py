# Witness analysis of instances printed by "hdepth search ... " (CEX0 lines, PRINTALL=1).
# For each instance (generators, T) computes, with ranks mod a large prime:
#   depth, the witness types (|F|, j, kind) realising the depth, and star data
#   (a set is a star when all generators inside it share a vertex).
# usage: python -I analyze.py n d i < file
import sys, itertools
import numpy as np
n, d, i = map(int, sys.argv[1:4]); D = d + i + 1
P0 = 2147483647
def rank(M):
    M = [row[:] for row in M]
    if not M or not M[0]: return 0
    rows, cols = len(M), len(M[0]); r = 0
    for c in range(cols):
        piv = next((a for a in range(r, rows) if M[a][c] % P0), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        inv = pow(M[r][c], P0 - 2, P0)
        for a in range(r + 1, rows):
            f = M[a][c] * inv % P0
            if f:
                M[a] = [(x - f * y) % P0 for x, y in zip(M[a], M[r])]
        r += 1
        if r == rows: break
    return r
pc = lambda x: bin(x).count('1')
def analyse(gens, T):
    full = (1 << n) - 1
    inI = [any(g & s == g for g in gens) for s in range(1 << n)]
    inP = [inI[s] and any(t & s == s for t in T) for s in range(1 << n)]
    wit = {}
    for F in range(1 << n):
        comp = full & ~F
        B = {}
        G = comp
        while True:
            if inP[F | G]: B.setdefault(pc(G), []).append(G)
            if G == 0: break
            G = (G - 1) & comp
        if not B: continue
        idx = {k: {g: a for a, g in enumerate(v)} for k, v in B.items()}
        rk = {}
        for k in B:
            if k - 1 not in B: rk[k] = 0; continue
            M = [[0] * len(B[k]) for _ in B[k - 1]]
            for c, g in enumerate(B[k]):
                s = 0
                for v in range(n):
                    if g >> v & 1:
                        h = g & ~(1 << v)
                        if h in idx[k - 1]: M[idx[k - 1][h]][c] = (-1) ** s
                        s += 1
            rk[k] = rank(M)
        for k in B:
            h = len(B[k]) - rk.get(k, 0) - rk.get(k + 1, 0)
            if h > 0:
                j = k - 1
                kind = 'P' if inP[F] else ('notI' if not inI[F] else 'J')
                wit.setdefault(pc(F) + j + 1, set()).add((pc(F), j, kind))
    dep = min(wit) if wit else 99
    def star(s):
        core = full
        for g in gens:
            if g & s == g: core &= g
        return core != 0
    Pdi = [s for s in range(1 << n) if inP[s] and pc(s) == d + i]
    return dep, sorted(wit.get(dep, [])), sum(star(s) for s in Pdi), len(Pdi), sum(star(t) for t in T), len(T)
from collections import Counter
cnt = Counter()
for line in sys.stdin:
    if not line.startswith('CEX'): continue
    a = line.split(); g = a.index('gens:'); t = a.index('T:')
    gens = [int(x) for x in a[g + 1:t]]; T = [int(x) for x in a[t + 1:] if x.isdigit()]
    dep, w, sP, nP, sT, nT = analyse(gens, T)
    cnt[(dep, tuple(w), 'starsP>0' if sP else 'nostarP', 'starT>0' if sT else 'nostarT')] += 1
for k, v in sorted(cnt.items(), key=lambda kv: -kv[1]): print(v, k)
