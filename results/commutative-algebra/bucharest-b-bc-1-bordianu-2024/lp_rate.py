# Feasibility of T_{L+1} = sum_i h_i T_{L-i} + rho with h_i in C_{e_i}, e_i = floor((i+1)*p/q + off) (no rho constraint).
import sys, numpy as np
from scipy.optimize import linprog
from forms import padd, pmul
from fractions import Fraction
p, q, N, D = map(int, sys.argv[1:5]); off = Fraction(sys.argv[5]) if len(sys.argv) > 5 else Fraction(0)
e = [int((Fraction(p, q)*(i+1)+off)//1) for i in range(N)]
W = [1, -1]; t = [0, 1]; tw = pmul(t, W)
A = [[0], [1]]; B = [[1], [0]]
for k in range(2, N+1):
    a, b = A[k-1], B[k-1]; A.append(padd(pmul(a, W), b)); B.append(pmul(a, tw))
nv = N*(D+1)
def lin(Ps, deg):
    M = np.zeros((deg+1, nv))
    for i in range(N):
        for j in range(D+1):
            for k, c in enumerate(Ps[i]):
                if k+j <= deg: M[k+j, i*(D+1)+j] += c
    return M
deg = D+N+3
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
print('rate %d/%d off %s N %d e %s -> %s' % (p, q, off, N, e, 'FEAS' if res.status == 0 else 'infeas'))
