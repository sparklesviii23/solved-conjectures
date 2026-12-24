# LP search: T_{L+r} = sum_i g_i w^{e_i} T_{L+r-1-i} + rho, L = 3b, g_i >= 0 polys, rho in C_K.
import sys, numpy as np
from scipy.optimize import linprog
from forms import padd, pmul, psc
r = int(sys.argv[1]); N = int(sys.argv[2]); D = int(sys.argv[3]); K = int(sys.argv[4])
mu = lambda L: L//3+1
L0 = 30
e = [mu(L0+r)-mu(L0+r-1-i) for i in range(N)]
W = [1, -1]; t = [0, 1]
def wpow(k):
    p = [1]
    for _ in range(k): p = pmul(p, W)
    return p
# x^k = A_k x + B_k mod x^2 - w x - t w
A = [[0], [1]]; B = [[1], [0]]
tw = pmul(t, W)
for k in range(2, N+1):
    # x^k = x * (A x + B) = A x^2 + B x = A (w x + t w) + B x
    A.append(padd(pmul(A[-1], W), B[-1])); B.append(pmul(A[-2+1] if False else A[-2], tw))
# recompute B properly
A = [[0], [1]]; B = [[1], [0]]
for k in range(2, N+1):
    a, b = A[k-1], B[k-1]
    A.append(padd(pmul(a, W), b)); B.append(pmul(a, tw))
nv = N*(D+1)
def var(i, j): return i*(D+1)+j
# build linear map: coefficient vector of sum_i h_i * P_i where h_i = g_i w^{e_i}
def lin(Ps, deg):
    M = np.zeros((deg+1, nv))
    for i in range(N):
        base = pmul(wpow(e[i]), Ps[i])
        for j in range(D+1):
            for k, c in enumerate(base):
                if k+j <= deg: M[k+j, var(i, j)] += c
    return M
deg = D+N+5
Aeq = []; beq = []
for target, Ps in ((A[N], [A[N-1-i] for i in range(N)]), (B[N], [B[N-1-i] for i in range(N)])):
    M = lin(Ps, deg)
    tv = np.zeros(deg+1); tv[:len(target)] = target
    Aeq.append(M); beq.append(tv)
# rho*t^2 = 1 - sum h_i ; require coefficients 0,1 vanish; rho/w^K >= 0 up to degree deg+K+20
S = lin([[1]]*N, deg)
one = np.zeros(deg+1); one[0] = 1
Aeq.append(S[:2]); beq.append(one[:2])
Aeq = np.vstack(Aeq); beq = np.concatenate(beq)
# rho coefficients: (one - S g)[2:] ; divide by w^K: cumulative sums K times
R = -S[2:]; rr = one[2:].copy()
G = deg+K+30
Rm = np.zeros((G, nv)); rv = np.zeros(G)
Rm[:R.shape[0]] = R; rv[:len(rr)] = rr
for _ in range(K):
    Rm = np.cumsum(Rm, axis=0); rv = np.cumsum(rv)
# constraint Rm g + rv >= 0  ->  -Rm g <= rv
res = linprog(c=np.ones(nv), A_ub=(None if len(sys.argv)>5 else -Rm), b_ub=(None if len(sys.argv)>5 else rv), A_eq=Aeq, b_eq=beq, bounds=[(0, None)]*nv, method='highs')
print('r', r, 'N', N, 'D', D, 'K', K, 'e', e, res.status, res.message[:60])
if res.status == 0:
    g = res.x.reshape(N, D+1)
    for i in range(N):
        if np.abs(g[i]).max() > 1e-9: print(' g_%d' % i, np.round(g[i], 6))
