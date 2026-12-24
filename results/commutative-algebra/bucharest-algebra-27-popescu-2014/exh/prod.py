# Product (tensor) construction from the base counterexample (n=8, d=2, i=1, depth 4).
# M = I1/J1 (variables x1..x8), M' = the same module in variables x9..x16.
# M (x)_K M' = I/J with I = I1*I2, J = J1*I2 + I1*J2 over K[x1..x16], d = 4.
# Checks the hypotheses of Question 1 for i = 1, 2, 3 directly on the squarefree poset
# P = P1 x P2, and writes a Singular script computing depth_S I/J.
# usage: python -I prod.py out.sing
import sys, itertools
n1 = 8
G1 = [3, 6, 9, 12, 17, 18, 24, 33, 34, 36, 66, 129]
T1 = [15, 39, 71, 27, 139, 51, 45, 169, 177, 30, 86, 114]
pc = lambda x: bin(x).count('1')
inI1 = [any(f & s == f for f in G1) for s in range(1 << n1)]
P1 = [s for s in range(1 << n1) if inI1[s] and any(s & t == s for t in T1)]
J1sq = [s for s in range(1 << n1) if inI1[s] and s not in P1]
J1 = [s for s in J1sq if not any(u != s and u & s == u for u in J1sq)]
n = 2 * n1; d = 4
G = [a | (b << n1) for a in G1 for b in G1]
P = set(a | (b << n1) for a in P1 for b in P1)
# sanity: P is exactly the squarefree part of I \ J
inI = lambda s: inI1[s & 255] and inI1[s >> n1]
inJ = lambda s: (inI1[s & 255] and inI1[s >> n1]) and ((s & 255) not in P1 or (s >> n1) not in P1)
assert all((inI(s) and not inJ(s)) == (s in P) for s in range(1 << n))
print('r =', len(G), ' |P| by degree:', {k: sum(1 for s in P if pc(s) == k) for k in range(4, 9)})
for i in (1, 2, 3):
    lev = [s for s in P if pc(s) == d + i]
    bad = 0
    for s in lev:
        below = [f for f in G if f & s == f]
        # greedy search for i+1 generators with lcm s (exact search is too large; greedy then exact fallback)
        found = False
        for c in itertools.combinations(below, i + 1):
            u = 0
            for f in c: u |= f
            if u == s: found = True; break
        if not found: bad += 1
    print(f'i={i}: {len(lev)} squarefree monomials of degree d+i={d+i} in I\\J; not an lcm of i+1 generators: {bad}')
mon = lambda m: '*'.join(f'x({v+1})' for v in range(n) if m >> v & 1)
Jgens = [a | (b << n1) for a in J1 for b in G1] + [a | (b << n1) for a in G1 for b in J1]
scr = ['LIB "homolog.lib";']
for ch in (0, 2):
    scr.append(f'ring r{ch}=({ch}),(x(1..{n})),dp; ideal I={",".join(mon(f) for f in G)}; '
               f'ideal J={",".join(mon(m) for m in Jgens)}; J=interred(J); module M=modulo(I,J); '
               f'print("char {ch}: depth_S I/J = "+string(depth(M))); kill r{ch};')
scr.append('quit;')
open(sys.argv[1], 'w').write('\n'.join(scr) + '\n')
