# Replay: python3 -I lp2.py d1 d2 d3 -- exact LP (fractional interval cover) lower bound for slength((x_B1,x_B2,x_B3)),
# with weights constant on types s=(|S cap B1|,|S cap B2|,|S cap B3|) (no loss by symmetry).
import sys
from fractions import Fraction as Fr
from math import comb, prod
from itertools import product
d=list(map(int,sys.argv[1:4])); n=sum(d)
types=[s for s in product(*[range(x+1) for x in d]) if any(s[i]==d[i] for i in range(3))]
idx={s:i for i,s in enumerate(types)}
Ncount=[prod(comb(d[i],s[i]) for i in range(3)) for s in types]
cons=[]
for f in types:
    for g in types:
        if all(f[i]<=g[i] for i in range(3)):
            row=[Fr(0)]*len(types)
            for s in types:
                if all(f[i]<=s[i]<=g[i] for i in range(3)):
                    row[idx[s]]=Fr(prod(comb(g[i]-f[i],s[i]-f[i]) for i in range(3)))
            cons.append(row)
K=len(types); m=len(cons); nv=2*K
A=[r+[-x for x in r] for r in cons]
c=[Fr(x) for x in Ncount]+[Fr(-x) for x in Ncount]
T=[A[i]+[Fr(1 if j==i else 0) for j in range(m)]+[Fr(1)] for i in range(m)]
z=[-x for x in c]+[Fr(0)]*m+[Fr(0)]
basis=[nv+i for i in range(m)]
it=0
while True:
    it+=1
    piv=next((j for j in range(nv+m) if z[j]<0),None)
    if piv is None: break
    best=None
    for i in range(m):
        if T[i][piv]>0:
            r=T[i][-1]/T[i][piv]
            if best is None or r<best[0] or (r==best[0] and basis[i]<basis[best[1]]): best=(r,i)
    _,i=best; p=T[i][piv]; T[i]=[x/p for x in T[i]]
    for k in range(m):
        if k!=i and T[k][piv]!=0:
            f=T[k][piv]; T[k]=[x-f*y for x,y in zip(T[k],T[i])]
    fz=z[piv]; z=[x-fz*y for x,y in zip(z,T[i])]; basis[i]=piv
opt=z[-1]; conj=min(d[0]+d[0]*d[1],n)+1
print('d=',d,'types',K,'constraints',m,'LP bound=',opt,'~',round(float(opt),4),'ceil vs conjectured:',-(-opt.numerator//opt.denominator),conj)
w=[Fr(0)]*nv
for i,bv in enumerate(basis):
    if bv<nv: w[bv]=T[i][-1]
wt=[w[i]-w[K+i] for i in range(K)]
# verify feasibility and objective exactly
assert all(sum(r[i]*wt[i] for i in range(K))<=1 for r in cons)
assert sum(Ncount[i]*wt[i] for i in range(K))==opt
print('certificate (type: weight), nonzero:',[(types[i],str(wt[i])) for i in range(K) if wt[i]!=0])
