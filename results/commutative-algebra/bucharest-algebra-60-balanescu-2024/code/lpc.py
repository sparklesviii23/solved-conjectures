# Replay: python3 -I lpc.py n DMAX -- exact feasibility of {h real polynomial of degree <= n, h(0)=1, beta^d_k(h) >= 0 for 0<=k<=d}.
# Since beta^{d-1}_k = sum_{i<=k} beta^d_i, hdepth(h) >= d iff beta^d >= 0; so C(n) = max feasible d (if the set of feasible d is bounded).
import sys
from fractions import Fraction as Fr
from math import comb
def gamma(d,k,i): return sum((-1)**(k-j)*comb(d-j,k-j)*comb(j,i) for j in range(k+1))
def feasible(n,d):
    # variables delta_1..delta_n free: x = p - q >= 0 split. constraints: sum_i g_ki delta_i >= -g_k0
    rows=[]; rhs=[]
    for k in range(d+1):
        g=[gamma(d,k,i) for i in range(n+1)]
        # -sum g_i delta_i <= g_0   ->  standard form A x <= b with x=(p,q)
        rows.append([Fr(-x) for x in g[1:]]+[Fr(x) for x in g[1:]]); rhs.append(Fr(g[0]))
    m=len(rows); nv=2*n
    # phase 1: add slack s (A x + s = b); for rows with b<0 multiply by -1 and add artificial
    T=[];basis=[];art=[]
    ncol=nv+m+m
    for i in range(m):
        r=rows[i]+[Fr(1 if j==i else 0) for j in range(m)]+[Fr(0)]*m+[rhs[i]]
        if rhs[i]<0:
            r=[-x for x in r]; r[nv+m+i]=Fr(1); basis.append(nv+m+i); art.append(i)
        else: basis.append(nv+i)
        T.append(r)
    # objective: minimize sum of artificials -> z row = -(sum of rows with artificial)
    z=[Fr(0)]*(ncol+1)
    for i in art:
        z=[a-b for a,b in zip(z,T[i])]
    for i in art: z[nv+m+i]=Fr(0)
    while True:
        piv=next((j for j in range(ncol) if z[j]<0 and not (j>=nv+m)),None)
        if piv is None: break
        best=None
        for i in range(m):
            if T[i][piv]>0:
                r=T[i][-1]/T[i][piv]
                if best is None or r<best[0] or (r==best[0] and basis[i]<basis[best[1]]): best=(r,i)
        if best is None: break
        _,i=best; p=T[i][piv]; T[i]=[x/p for x in T[i]]
        for k in range(m):
            if k!=i and T[k][piv]!=0:
                f=T[k][piv]; T[k]=[x-f*y for x,y in zip(T[k],T[i])]
        fz=z[piv]; z=[x-fz*y for x,y in zip(z,T[i])]; basis[i]=piv
    return z[-1]==0   # optimal value of sum of artificials is -z[-1]
n=int(sys.argv[1]); DM=int(sys.argv[2]); last=None
for d in range(1,DM+1):
    f=feasible(n,d)
    print('n',n,'d',d,'feasible' if f else 'INFEASIBLE',flush=True)
    if not f: print('C(%d) = %d (exact, real coefficients)'%(n,d-1)); break
