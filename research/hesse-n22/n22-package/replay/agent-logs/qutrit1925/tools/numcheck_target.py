"""Floating-point check that the paper's description of the 290 target terms matches replay.targets().

Not part of any proof. Usage: python3 -ISB numcheck_target.py <dir containing replay.py>
1. On a generic configuration (no frame condition), the sum over ordered triples of each paper term
   equals the sum over ordered triples of the checker's canonical cost polynomial for that coefficient.
2. On a configuration with sum u_k P_k = 3I and A_k P_k = 0, each term except the last sums to zero
   and the last sums to 84 M.
"""
import sys, random, cmath, math
from itertools import permutations
sys.path.insert(0, sys.argv[1])
import replay as rp
from fractions import Fraction as Q

rnd = random.Random(20261212)
N = 9

def cvec():
    v = [complex(rnd.gauss(0, 1), rnd.gauss(0, 1)) for _ in range(3)]
    n = math.sqrt(sum(abs(t)**2 for t in v)); return [t/n for t in v]
def outer(a, b): return [[a[i]*b[j].conjugate() for j in range(3)] for i in range(3)]
def mm(A, B): return [[sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
def madd(A, B, a=1, b=1): return [[a*A[i][j]+b*B[i][j] for j in range(3)] for i in range(3)]
def tr(A): return A[0][0]+A[1][1]+A[2][2]
def dag(A): return [[A[j][i].conjugate() for j in range(3)] for i in range(3)]
I3 = [[1 if i == j else 0 for j in range(3)] for i in range(3)]

def cost_for(v):
    Pp = madd(I3, outer(v, v), 1, -1)       # projector onto v-perp
    B = [[complex(rnd.gauss(0, 1), rnd.gauss(0, 1)) for _ in range(3)] for _ in range(3)]
    C = mm(Pp, B); return mm(C, dag(C))     # PSD, A v = 0

def generic():
    vs = [cvec() for _ in range(N)]; us = [rnd.uniform(0, 3) for _ in range(N)]
    return vs, us, [cost_for(v) for v in vs]

def frame():
    # rows of a 3x9 isometry W; columns sqrt(3) W[:,k] give sum c c^* = 3I
    rows = []
    for _ in range(3):
        r = [complex(rnd.gauss(0, 1), rnd.gauss(0, 1)) for _ in range(N)]
        for q in rows:
            ip = sum(q[k].conjugate()*r[k] for k in range(N)); r = [r[k]-ip*q[k] for k in range(N)]
        n = math.sqrt(sum(abs(t)**2 for t in r)); rows.append([t/n for t in r])
    cols = [[math.sqrt(3)*rows[i][k] for i in range(3)] for k in range(N)]
    us = [sum(abs(t)**2 for t in c) for c in cols]
    vs = [[t/math.sqrt(u) for t in c] for c, u in zip(cols, us)]
    return vs, us, [cost_for(v) for v in vs]

def paper_terms(vs, us, As, t):
    i, j, k = t
    X, Y, Z = (outer(vs[a], vs[a]) for a in t)
    u, v, w = us[i], us[j], us[k]; A = As[i]; s = tr(A).real
    x = tr(mm(X, Y)).real; r = 2*x-1
    L = madd(madd(Z, I3, w, -w/3), madd(madd(X, I3, u, -u/3), madd(Y, I3, v, -v/3)), 1, 1/7)
    d = w-(9-u-v)/7
    ell = [tr(mm(X, L)).real, tr(mm(Y, L)).real, tr(mm(mm(X, Y), L)).real]
    trAY = tr(mm(A, Y)).real
    base = [s*ell[0], s*ell[1], s*ell[2], trAY*ell[0], trAY*ell[1], trAY*ell[2],
            tr(mm(A, L)).real, tr(mm(A, mm(Y, L))).real, tr(mm(A, mm(Y, mm(X, L)))).real]
    def conditional(f):
        out = []
        for h in range(3): out += [f*r**h*b for b in base]
        for h in range(4): out += [f*r**h*d*s, f*r**h*d*trAY]
        return out
    def row(f): return [f*s*(v-(9-u)/8), f*s*(v*x-(3-u)/8), f*(v*trAY-3*s/8)]
    out = []
    for f in (u*u, v*v, u*u*v, u*v*v): out += conditional(f)
    out += row(u*u)
    for f in (1, u, v, u*v): out += conditional(f)
    out += row(u) + row(1) + [u*s/6]
    assert len(out) == 290
    return out

def checker_sums(vs, us, As):
    G = [[sum(vs[p][c].conjugate()*vs[q][c] for c in range(3)) for q in range(N)] for p in range(N)]
    triples = list(permutations(range(N), 3)); cache = {}
    def value(e, slot, m):
        key = (e, slot, m)
        if key not in cache:
            a, b, xs = m; tot = 0
            for t in triples:
                g = 1
                for ed in xs: g *= G[t[ed//4]][t[ed % 4]]
                A = As[t[slot]]
                if a == -1: val = g*tr(A)
                else: val = g*sum(A[c1][c2]*vs[t[b]][c1].conjugate()*vs[t[a]][c2] for c1 in range(3) for c2 in range(3))
                wgt = us[t[0]]**e[0]*us[t[1]]**e[1]*us[t[2]]**e[2]
                tot += wgt*val
            cache[key] = tot
        return cache[key]
    def run(z):
        p = rp.Proof({'v': '19/25', 'scale': 1, 'z': z})
        p.targets(); tot = 0
        for e, arr in p.C.items():
            g = len(rp.sortings(e)[1])
            for slot in range(3):
                for m, c in arr[slot].items(): tot += c*value(e, slot, m)/g
        return tot/p.mult
    last = [0]*289 + [1]; base = run(last); out = []
    for kk in range(289):
        z = [0]*290; z[kk] = 1; z[-1] = 1
        out.append(run(z)-base)
    out.append(base)
    return out

vs, us, As = generic()
pap = [0]*290
for t in permutations(range(N), 3):
    for q, val in enumerate(paper_terms(vs, us, As, t)): pap[q] += val
chk = checker_sums(vs, us, As)
worst = max(abs(a-b)/(1+abs(a)) for a, b in zip(pap, chk))
print('generic configuration: max relative difference paper vs checker over 290 terms = %.3e' % worst)
print('  sample (index, paper, checker):', [(q, round(pap[q], 6), round(chk[q].real, 6)) for q in (0, 9, 27, 34, 140, 141, 142, 143, 285, 286, 287, 288, 289)])
assert worst < 1e-8
vs, us, As = frame()
M = sum(u*tr(A).real for u, A in zip(us, As))/9
fr = [0]*290
for t in permutations(range(N), 3):
    for q, val in enumerate(paper_terms(vs, us, As, t)): fr[q] += val
print('frame configuration: sum u =', round(sum(us), 12), 'max u =', round(max(us), 6), 'M =', M)
print('  max |sum| over the first 289 terms = %.3e; last term sum / (84 M) = %.15f' % (max(abs(a) for a in fr[:289]), fr[289]/(84*M)))
assert max(abs(a) for a in fr[:289]) < 1e-8 and abs(fr[289]/(84*M)-1) < 1e-12
print('OK')
