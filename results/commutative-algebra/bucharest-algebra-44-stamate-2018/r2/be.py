"""be.py CHECKSCRIPT r2 r3 IRRED : Buchsbaum-Eisenbud data for an explicit complex
P <- P^b1 <- P^b2 <- P^b3 defined in CHECKSCRIPT (variables h, S, T3).
 * lists which variables x_k satisfy x_k*g_i in I_{r3}(phi3) (as exact minors) for every generator g_i;
 * searches two minors of size r2 of phi2, of the form +-x^m1*g_i*g_j and +-x^m2*g_k*g_l, with
   x^m1, x^m2 coprime and {i,j}, {k,l} disjoint subsets of IRRED (generators proved irreducible);
   then gcd = 1, so I_{r2}(phi2) has height >= 2."""
import itertools, sys, os, sympy as sp
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from minorlib import ident
from symres import minor
src, r2, r3 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); irred = set(sys.argv[4].split(','))
g = {'__file__': os.path.join(here, src)}; exec(open(os.path.join(here, src)).read(), g)
h, S, T3 = g['h'], g['S'], g['T3']
gens = {f'g{i+1}': h[0][i] for i in range(len(h[0]))}
nr3, nc3 = len(T3), len(T3[0]); assert nc3 == r3
mult = {}
for rows in itertools.combinations(range(nr3), r3):
    p = minor(T3, rows, tuple(range(r3)))
    if p.iszero(): continue
    r = ident(p, gens, 1)
    if r:
        m = r[1]; nz = [i for i, e in enumerate(m) if e != 0]
        if len(nz) == 1 and m[nz[0]] == 1: mult.setdefault(nz[0], set()).add(r[2][0])
        if not nz: mult.setdefault('unit', set()).add(r[2][0])
print('I_r3(phi3) contains exact generators:', sorted(mult.get('unit', [])))
for k in range(4):
    print(f'  x{k+1}*g_i in I_r3(phi3) for i in', sorted(mult.get(k, set()) | mult.get('unit', set())),
          '(all)' if len(mult.get(k, set()) | mult.get('unit', set())) == len(gens) else '')
found = []
nr2, nc2 = len(S), len(S[0])
for rows in itertools.combinations(range(nr2), r2):
    for cs in itertools.combinations(range(nc2), r2):
        p = minor(S, rows, cs)
        if p.iszero(): continue
        r = ident(p, gens, 2)
        if r and set(r[2]) <= irred: found.append((r, rows, cs))
ok = None
for (r1, a1, b1), (r2_, a2, b2) in itertools.combinations(found, 2):
    if set(r1[2]) & set(r2_[2]): continue
    if all(x == 0 or y == 0 for x, y in zip(r1[1], r2_[1])):
        ok = ((r1, a1, b1), (r2_, a2, b2)); break
if ok:
    for r, a, b in ok: print(f'  minor rows {a} cols {b} = {r[0]} * x^{r[1]} * {"*".join(r[2])}')
    print('coprime pair found: height I_r2(phi2) >= 2')
else: print('no coprime pair found')
