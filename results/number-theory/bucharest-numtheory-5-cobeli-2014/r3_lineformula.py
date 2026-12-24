# r3_lineformula.py QMAX : checks of round 3 (round3.md), all gaps with 3 <= Q <= QMAX.
# (1) Proposition L (line formula): g-1 = 1 + sum over lines j of #{t in run : gcd(t,j)=1}.
# (2) Lemma S: sum_j n_j = (k(Q+1)-2)/2 and n_j <= 1 + (n_1-1)/Phi(j).
# (3) two-sided estimate |g-1 - 1 - (Q/v)(F(m)+F(m'))| <= E(m)+E(m'), and the lower bound
#     g-1 >= 1 + (Q/v)(F(m)+F(m')) - Phi(m-1) - Phi(m'-1) used in Theorem 1 (iv).
import sys
from math import gcd, floor, ceil
from fractions import Fraction as Fr
QM = int(sys.argv[1])
NN = 2*QM+5
phi = list(range(NN))
for p in range(2, NN):
    if phi[p] == p:
        for k in range(p, NN, p): phi[k] -= phi[k]//p
Phi = [0]*NN
for n in range(1, NN): Phi[n] = Phi[n-1] + phi[n]
om2 = [1]*NN
for p in range(2, NN):
    if all(p % d for d in range(2, int(p**0.5)+1)):
        for k in range(p, NN, p): om2[k] *= 2
def F(n): return sum(Fr(n-j, n)*Fr(phi[j], j) for j in range(1, n))
def E(n): return sum(om2[j] for j in range(1, n))
Fc = {}
bad = {'line': 0, 'sum': 0, 'nj': 0, 'est': 0, 'gcdt': 0, 'phibound': 0}
ngaps = 0
for Q in range(3, QM+1):
    # F_Q by the next-term rule, as (num, den)
    fr = [(0, 1), (1, Q)]
    while fr[-1] != (1, 1):
        (a, b), (c, d) = fr[-2], fr[-1]
        k = (Q + b)//d
        fr.append((k*c - a, k*d - b))
    pos = [i for i, (x, y) in enumerate(fr) if y == Q]
    for s, e in zip(pos, pos[1:]):
        g = e - s
        if g < 3: continue
        ngaps += 1
        a, ap = fr[s][0], fr[e][0]
        kk = ap - a
        inner = fr[s+1:e]
        u, v = min(inner, key=lambda f: f[1])
        m, mp = u*Q - a*v, ap*v - u*Q
        assert m > 0 and mp > 0 and m + mp == kk*v
        # w* = (qs, bs) with v*bs - u*qs = 1
        qs = next(q for q in range(v) if (u*q + 1) % v == 0); bs = (u*qs + 1)//v
        cnt = 1
        for side, M in ((-1, m), (1, mp)):
            for jj in range(1, M):
                j = side*jj
                for q in range(1, Q):
                    if (u*q + j) % v: continue
                    if not (q*M > jj*Q): continue
                    b = (u*q + j)//v
                    t = (q - j*qs)//v
                    assert q == j*qs + t*v and b == j*bs + t*u
                    if (gcd(q, b) == 1) != (gcd(abs(j), abs(t)) == 1): bad['gcdt'] += 1
                    if gcd(abs(j), abs(t)) == 1: cnt += 1
        if cnt != g - 1: bad['line'] += 1
        # Lemma S
        dens = [y for (x, y) in inner]
        J0 = Q//v
        nj = [sum(1 for y in dens if y*j <= Q) for j in range(1, J0+1)]
        if sum(nj) * 2 != kk*(Q+1) - 2: bad['sum'] += 1
        for j in range(2, J0+1):
            if nj[j-1] > 1 + Fr(nj[0]-1, Phi[j]): bad['nj'] += 1
        for M in (m, mp):
            if M not in Fc: Fc[M] = F(M)
        main = 1 + Fr(Q, v)*(Fc[m] + Fc[mp])
        if abs((g - 1) - main) > E(m) + E(mp): bad['est'] += 1
        if (g - 1) < main - Phi[m-1] - Phi[mp-1]: bad['phibound'] += 1
print("QMAX=%d gaps(g>=3)=%d mismatches %s" % (QM, ngaps, bad))
