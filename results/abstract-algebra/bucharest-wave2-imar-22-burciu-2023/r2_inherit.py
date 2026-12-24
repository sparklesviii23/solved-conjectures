# Test of "RN dual is inherited by graded extensions": enumerate Z/m-graded commutative fusion rings of a given
# graded type (trivial component enumerated too), and count rings whose trivial component has an RN dual but
# the whole ring does not.   usage: python r2_inherit.py "dims0|dims1|..." [timeout-free]
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from math import sqrt
import r2_search as S
from r2_lib import adjoint_series, krein

comps = sys.argv[1].split('|')
d = []; deg = []
for g, c in enumerate(comps):
    for x in c.split(','):
        d.append(eval(x, {'sqrt': sqrt})); deg.append(g)
S.MOD = len(comps); S.DEG = deg
n = len(d); idx0 = [i for i in range(n) if deg[i] == 0]
seen = set(); stats = [0, 0, 0, 0]
for dual in S.involutions(d):
    for N in S.search(d, dual, 10**9, deg, S.MOD):
        c = S.canon(N, d)
        if c in seen: continue
        seen.add(c)
        N0 = [[[N[i][j][k] for k in idx0] for j in idx0] for i in idx0]
        P0 = krein(N0)[0]; P = krein(N)[0]
        rn0 = P0.real.min() > -1e-9 and abs(P0.imag).max() < 1e-9
        rn = P.real.min() > -1e-9 and abs(P.imag).max() < 1e-9
        nil = adjoint_series(N, dual)[1]
        stats[0] += 1; stats[1] += rn0; stats[2] += (rn0 and not rn); stats[3] += nil
        if rn0 and not rn:
            print('INHERIT-FAIL dual', dual, 'nil', nil, 'min %.4f' % P.real.min(), N, flush=True)
print('rings', stats[0], 'R0 RN', stats[1], 'R0 RN but R not', stats[2], 'nilpotent', stats[3])
