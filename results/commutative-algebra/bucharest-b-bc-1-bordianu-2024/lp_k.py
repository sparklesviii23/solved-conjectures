# w^k T_{L+1} = sum_i h_i T_{L-i} + rho', h_i in C_{e_i+k}; e pattern given. Mode conditions only.
import sys, numpy as np
from scipy.optimize import linprog
from forms import padd, pmul
k = int(sys.argv[1]); D = int(sys.argv[2]); e = [int(c) for c in sys.argv[3].split(',')]; N = len(e)
W = [1, -1]; t = [0, 1]; tw = pmul(t, W)
wk = [1]
for _ in range(k): wk = pmul(wk, W)
A = [[0], [1]]; B = [[1], [0]]
for j in range(2, N+1):
    a, b = A[j-1], B[j-1]; A.append(padd(pmul(a, W), b)); B.append(pmul(a, tw))
nv = N*(D+1)
def lin(Ps, deg):
    M = np.zeros((deg+1, nv))
    for i in range(N):
        for j in range(D+1):
            for kk, c in enumerate(Ps[i]):
                if kk+j <= deg: M[kk+j, i*(D+1)+j] += c
    return M
deg = D+N+k+3
Aeq = []; beq = []
for target, Ps in ((pmul(wk, A[N]), [A[N-1-i] for i in range(N)]), (pmul(wk, B[N]), [B[N-1-i] for i in range(N)])):
    M = lin(Ps, deg); tv = np.zeros(deg+1); tv[:len(target)] = target; Aeq.append(M); beq.append(tv)
Aeq = np.vstack(Aeq); beq = np.concatenate(beq)
Aub = []
for i in range(N):
    Hm = np.zeros((D+e[i]+k+40, nv))
    for j in range(D+1): Hm[j, i*(D+1)+j] = 1
    for _ in range(e[i]+k): Hm = np.cumsum(Hm, axis=0)
    Aub.append(-Hm)
Aub = np.vstack(Aub)
res = linprog(c=np.zeros(nv), A_ub=Aub, b_ub=np.zeros(Aub.shape[0]), A_eq=Aeq, b_eq=beq, bounds=[(None, None)]*nv, method='highs')
print('k', k, 'D', D, 'e', e, 'FEAS' if res.status == 0 else 'infeas')
