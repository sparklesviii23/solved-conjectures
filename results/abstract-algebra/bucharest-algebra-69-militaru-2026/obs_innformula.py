"""Test of Proposition 2 (Aut(X) in terms of I = Inn(X)):
  |Aut(X)| = prod_tau |W_tau|^{m_tau} m_tau!  *  #{beta in Aut(I) preserving m},
W_tau = (N_I(K) cap C_I(c))/K, m_tau = number of I-orbits of type tau,
on all racks with n <= 5 points (one per isomorphism class).
Usage: python -I obs_innformula.py [nmax]"""
import sys, os, itertools
from math import factorial
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from obs_core import *
from obs_validate import racks, all_auts, canon

nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 5
for n in range(1, nmax + 1):
    seen = set(); bad = 0; cnt = 0
    for R in racks(n):
        op = [[R[y][x] for y in range(n)] for x in range(n)]
        c = canon(op)
        if c in seen: continue
        seen.add(c); cnt += 1
        # I = <r_y>
        gens = [tuple(R[y]) for y in range(n)]
        e = tuple(range(n)); els = [e]; idx = {e: 0}; k = 0
        while k < len(els):
            for g in gens:
                y = tuple(g[els[k][i]] for i in range(n))
                if y not in idx: idx[y] = len(els); els.append(y)
            k += 1
        T = [[idx[tuple(a[b[i]] for i in range(n))] for b in els] for a in els]
        I = Grp(T)
        rel = [idx[tuple(R[y])] for y in range(n)]
        stab = [frozenset(i for i, a in enumerate(els) if a[x] == x) for x in range(n)]
        orbits = sorted(set(frozenset(a[x] for a in els) for x in range(n)), key=min)
        def tclass(H, cc):
            return frozenset((I.conj_sub(g, H), I.conj(g, cc)) for g in range(I.n))
        mult = {}
        Wsize = {}
        for O in orbits:
            x = min(O)
            t = tclass(stab[x], rel[x])
            mult[t] = mult.get(t, 0) + 1
            H = stab[x]; cc = rel[x]
            NC = [g for g in I.normalizer(H) if I.m(g, cc) == I.m(cc, g)]
            Wsize[t] = len(NC) // len(H)
        ker = 1
        for t, m in mult.items():
            ker *= Wsize[t] ** m * factorial(m)
        nb = 0
        for phi in automorphisms(I):
            okb = True
            for t, m in mult.items():
                H, cc = next(iter(t))
                t2 = tclass(frozenset(phi[h] for h in H), phi[cc])
                if mult.get(t2, 0) != m: okb = False; break
            nb += okb
        A = len(all_auts(op))
        if A != ker * nb:
            bad += 1; print("MISMATCH", op, A, ker, nb)
    print("n=%d racks=%d formula mismatches=%d" % (n, cnt, bad), flush=True)
