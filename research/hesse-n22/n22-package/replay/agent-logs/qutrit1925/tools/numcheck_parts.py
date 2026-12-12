"""Floating-point checks (not part of any proof) of the transfer rule and of the conditional-square split.

Usage: python3 -ISB numcheck_parts.py <dir containing replay.py> <certificate.gz> <visibility>
On a random nine-slot configuration with sum u_k P_k = 3I and A_k P_k = 0:
(a) transfers: sum over ordered quartets of u0u1u2u3 * value * Re tr(A_0 m) equals minus the checker's triple-side
    insertion, evaluated over ordered triples; also equals the checker's canonical quartet array 0.
(b) conditional squares, one kernel block per (mode, e): L_pair computed directly from (5) equals the checker's
    triple diagonal part plus its quartet off-diagonal part, up to rounding measured against the size of the cancelling parts.
"""
import sys, random, math, gzip, json
from itertools import permutations
sys.path.insert(0, sys.argv[1])
import replay as rp
rnd = random.Random(7)
N = 9
data = json.load(gzip.open(sys.argv[2])); vis = sys.argv[3]
def tr(A): return A[0][0]+A[1][1]+A[2][2]
def mm(A, B): return [[sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
def dag(A): return [[A[j][i].conjugate() for j in range(3)] for i in range(3)]
def outer(a, b): return [[a[i]*b[j].conjugate() for j in range(3)] for i in range(3)]
I3 = [[1 if i == j else 0 for j in range(3)] for i in range(3)]
rows = []
for _ in range(3):
    r = [complex(rnd.gauss(0, 1), rnd.gauss(0, 1)) for _ in range(N)]
    for q in rows:
        ip = sum(q[k].conjugate()*r[k] for k in range(N)); r = [r[k]-ip*q[k] for k in range(N)]
    n = math.sqrt(sum(abs(t)**2 for t in r)); rows.append([t/n for t in r])
cols = [[math.sqrt(3)*rows[i][k] for i in range(3)] for k in range(N)]
us = [sum(abs(t)**2 for t in c) for c in cols]
vs = [[t/math.sqrt(u) for t in c] for c, u in zip(cols, us)]
As = []
for v in vs:
    Pp = [[I3[i][j]-v[i]*v[j].conjugate() for j in range(3)] for i in range(3)]
    B = [[complex(rnd.gauss(0, 1), rnd.gauss(0, 1)) for _ in range(3)] for _ in range(3)]
    C = mm(Pp, B); As.append(mm(C, dag(C)))
ss = [tr(A).real for A in As]
G = [[sum(vs[p][c].conjugate()*vs[q][c] for c in range(3)) for q in range(N)] for p in range(N)]
v = rp.Q(vis); alpha = (1-v)/3; Rr = 1/alpha-2
def mon_val(m, t, slot):  # tr(A_{t[slot]} m(t))
    a, b, xs = m; g = 1
    for ed in xs: g *= G[t[ed//4]][t[ed % 4]]
    A = As[t[slot]]
    if a == -1: return g*tr(A)
    return g*sum(A[c1][c2]*vs[t[b]][c1].conjugate()*vs[t[a]][c2] for c1 in range(3) for c2 in range(3))
T3 = list(permutations(range(N), 3)); T4 = list(permutations(range(N), 4))
def triple_total(p):
    tot = 0
    for e, arr in p.C.items():
        g = len(rp.sortings(e)[1])
        for slot in range(3):
            for m, c in arr[slot].items():
                for t in T3: tot += c*us[t[0]]**e[0]*us[t[1]]**e[1]*us[t[2]]**e[2]*mon_val(m, t, slot)/g
    return tot.real/p.mult
def four0_total(p):
    tot = 0
    for m, c in p.four[0].items():
        for t in T4: tot += c*us[t[0]]*us[t[1]]*us[t[2]]*us[t[3]]*mon_val(m, t, 0).real
    return tot/p.mult
# (a) transfers, a random sample of 25 entries checked one by one
sample = rnd.sample(range(len(data['transfer'])), 25)
worst = 0
for idx in sample:
    k, i, j, x, z, val = data['transfer'][idx]
    direct = sum(us[t[0]]*us[t[1]]*us[t[2]]*us[t[3]]*mon_val((i, j, tuple(x)), t, 0).real for t in T4)*val
    p = rp.Proof({'v': vis, 'scale': 1, 'transfer': [data['transfer'][idx]]}); p.transfers()
    tri = triple_total(p); qa = four0_total(p)
    worst = max(worst, abs(direct+tri)/(1+abs(direct)), abs(direct-qa)/(1+abs(direct)))
print('transfers: 25 sampled entries, max relative |quartet + triple| and |direct - array0| = %.3e' % worst)
assert worst < 1e-9
# (b) conditional squares
def gen_val(gen, loc):  # generator (columns, edges) on local slots -> vector in C^3 or scalar
    colz, xs = gen; g = 1
    for ed in xs: g *= G[loc[ed//4]][loc[ed % 4]]
    if not colz: return [g]
    if len(colz) == 1: return [g*t for t in vs[loc[colz[0]]]]
    a, b = vs[loc[colz[0]]], vs[loc[colz[1]]]
    cr = [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]
    return [g*t.conjugate() for t in cr]
def test_val(mode, H, i, j):
    if len(H) == 1: H = [[H[0][0] if r == c else 0 for c in range(3)] for r in range(3)]; scalar = True
    else: scalar = False
    if mode == 'S': return tr(mm(As[i], H)).real
    if mode == 'B': return (tr(mm(As[j], H))-tr(mm(As[i], H))).real+((1-2*float(alpha))*ss[i]-float(alpha)*ss[j])*tr(H).real
    if mode == 'R': assert scalar; return H[0][0].real*(ss[i]-ss[j]/float(Rr))
picked = {}
for b, (mode, e, gens, lower) in enumerate(data['kernels']):
    picked.setdefault((mode, e), b)
worst = 0
for (mode, e), b in sorted(picked.items()):
    blk = data['kernels'][b]; gens = blk[2]; n = len(gens)
    Bm = [[0]*n for _ in range(n)]
    for r, s, val in rp.gram(n, blk[3]): Bm[r][s] = val
    direct = 0; mag = 0
    for i, j in permutations(range(N), 2):
        K = [k for k in range(N) if k not in (i, j)]
        F = {k: [gen_val(g, (i, j, k)) for g in gens] for k in K}
        dim = len(F[K[0]][0])
        parts = []
        for piece in (0, 1):   # piece 0: u_k u_l c_e G^e (all k,l); piece 1: e*u_k on the diagonal
            H = [[0]*dim for _ in range(dim)]
            for k in K:
                for l in K:
                    cf = us[k]*us[l]*(1 if e == 0 else -G[k][l]/3) if piece == 0 else (us[k] if (e == 1 and k == l) else 0)
                    if cf == 0: continue
                    for r in range(n):
                        fr = F[k][r]
                        for s in range(n):
                            if Bm[r][s] == 0: continue
                            fs = F[l][s]; w = cf*Bm[r][s]
                            for c1 in range(dim):
                                for c2 in range(dim): H[c1][c2] += w*fr[c1]*fs[c2].conjugate()
            parts.append(us[i]*us[j]*test_val(mode, H, i, j))
        direct += parts[0] + parts[1]; mag += abs(parts[0]) + abs(parts[1])
    p = rp.Proof({'v': vis, 'scale': 1, 'kernels': [blk]}); p.kernels()
    split = triple_total(p) + four0_total(p)
    rel = abs(direct-split)/(1+mag); worst = max(worst, rel)
    print('kernel block %d (mode %s, e=%d, %d generators): direct L_pair = %.9g, L_diag + L_off = %.9g, |diff| / (sum of |parts|) = %.2e' % (b, mode, e, n, direct, split, rel))
assert worst < 1e-9
print('OK')
