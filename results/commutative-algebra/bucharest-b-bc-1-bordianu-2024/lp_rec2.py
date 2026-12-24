# LP search: T_{L+r} = sum_i h_i T_{L+r-1-i} + rho, L = 3b, h_i in C_{e_i} (h_i/(1-t)^{e_i} >= 0), rho in C_K.
import sys, numpy as np
from scipy.optimize import linprog
from forms import padd, pmul
r = int(sys.argv[1]); N = int(sys.argv[2]); D = int(sys.argv[3]); K = int(sys.argv[4]); res0 = int(sys.argv[5]) if len(sys.argv) > 5 else 0
mu = lambda L: L//3+1
L0 = 30+res0
e = [mu(L0+r)-mu(L0+r-1-i) for i in range(N)]
W = [1, -1]; t = [0, 1]; tw = pmul(t, W)
A = [[0], [1]]; B = [[1], [0]]
for k in range(2, N+1):
    a, b = A[k-1], B[k-1]
    A.append(padd(pmul(a, W), b)); B.append(pmul(a, tw))
nv = N*(D+1)
def var(i, j): return i*(D+1)+j
def lin(Ps, deg):
    M = np.zeros((deg+1, nv))
    for i in range(N):
        for j in range(D+1):
            for k, c in enumerate(Ps[i]):
                if k+j <= deg: M[k+j, var(i, j)] += c
    return M
deg = D+N+3
Aeq = []; beq = []
for target, Ps in ((A[N], [A[N-1-i] for i in range(N)]), (B[N], [B[N-1-i] for i in range(N)])):
    M = lin(Ps, deg); tv = np.zeros(deg+1); tv[:len(target)] = target
    Aeq.append(M); beq.append(tv)
S = lin([[1]]*N, deg); one = np.zeros(deg+1); one[0] = 1
Aeq.append(S[:2]); beq.append(one[:2])
Aeq = np.vstack(Aeq); beq = np.concatenate(beq)
G = deg+K+40
Rm = np.zeros((G, nv)); rv = np.zeros(G)
Rm[:deg-1] = -S[2:]; rv[:deg-1] = one[2:]
for _ in range(K): Rm = np.cumsum(Rm, axis=0); rv = np.cumsum(rv)
Aub = [-Rm] if len(sys.argv)<=7 else []; bub = [rv] if len(sys.argv)<=7 else []
for i in range(N):
    Hm = np.zeros((D+e[i]+40, nv))
    for j in range(D+1): Hm[j, var(i, j)] = 1
    for _ in range(e[i]): Hm = np.cumsum(Hm, axis=0)
    Aub.append(-Hm); bub.append(np.zeros(Hm.shape[0]))
Aub = np.vstack(Aub); bub = np.concatenate(bub)
res = linprog(c=np.zeros(nv), A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=beq, bounds=[(None, None)]*nv, method='highs')
print('res0', res0, 'r', r, 'N', N, 'D', D, 'K', K, 'e', e, res.status, res.message[:40])
if res.status == 0 and len(sys.argv) > 6:
    h = res.x.reshape(N, D+1)
    for i in range(N): print(' h_%d' % i, np.round(h[i], 5))
