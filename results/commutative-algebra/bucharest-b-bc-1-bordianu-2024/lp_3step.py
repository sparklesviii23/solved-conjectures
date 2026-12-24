# X_b = T_{3b+r}: X_{b+1} = sum_j h_j X_{b-j} + rho, h_j in C_{j+1}; modes y^2 - s y - d, s = w^2(1+2t), d = t^3 w^3.
import sys, numpy as np
from scipy.optimize import linprog
from forms import padd, pmul
N, D = map(int, sys.argv[1:3])
W = [1, -1]
def wp(k):
    p = [1]
    for _ in range(k): p = pmul(p, W)
    return p
s = pmul(wp(2), [1, 2]); d = pmul([0, 0, 0, 1], wp(3))
A = [[0], [1]]; B = [[1], [0]]
for k in range(2, N+1):
    a, b = A[k-1], B[k-1]; A.append(padd(pmul(a, s), b)); B.append(pmul(a, d))
e = [j+1 for j in range(N)]
nv = N*(D+1)
def lin(Ps, deg):
    M = np.zeros((deg+1, nv))
    for i in range(N):
        for j in range(D+1):
            for k, c in enumerate(Ps[i]):
                if k+j <= deg: M[k+j, i*(D+1)+j] += c
    return M
deg = D+3*N+6
Aeq = []; beq = []
for target, Ps in ((A[N], [A[N-1-i] for i in range(N)]), (B[N], [B[N-1-i] for i in range(N)])):
    M = lin(Ps, deg); tv = np.zeros(deg+1); tv[:len(target)] = target; Aeq.append(M); beq.append(tv)
Aeq = np.vstack(Aeq); beq = np.concatenate(beq)
Aub = []
for i in range(N):
    Hm = np.zeros((D+e[i]+40, nv))
    for j in range(D+1): Hm[j, i*(D+1)+j] = 1
    for _ in range(e[i]): Hm = np.cumsum(Hm, axis=0)
    Aub.append(-Hm)
Aub = np.vstack(Aub)
res = linprog(c=np.zeros(nv), A_ub=Aub, b_ub=np.zeros(Aub.shape[0]), A_eq=Aeq, b_eq=beq, bounds=[(None, None)]*nv, method='highs')
print('N', N, 'D', D, 'FEAS' if res.status == 0 else 'infeas')
if res.status == 0:
    h = res.x.reshape(N, D+1)
    for i in range(N): print(' h_%d' % i, np.round(h[i], 4))
