"""Finite exact checks for paired score matching and the hiding game."""
from fractions import Fraction as F
from collections import defaultdict
n=0
for k in range(1,70):
    q=F(1,(k+1)**3);u=F(3,10)*q;v=F(2,7)*q;r,s=F(7,2),F(5,2)
    det=u*v*(r-s)
    for y,x in [(F(3,5)*q,q),(q*q*(k+1)**2,F(0))]:
        a=(v*(x-s*y))/det
        b=(u*(r*y-x))/det
        assert u*a+v*b==y and r*u*a+s*v*b==x
        n+=1
# Exact toy adaptive algorithm: at each query it reads a bit whose index depends on previous signs.
for K in range(1,6):
    L=2*K+2;groups=defaultdict(list)
    for bits in range(1<<L):
        signs=[1 if bits>>j&1 else -1 for j in range(L)]
        revealed=[];idx=0
        for j in range(K):
            while any(i==idx for i,_ in revealed):idx=(idx+1)%L
            v=signs[idx]
            revealed.append((idx,v))
            idx=(idx*3+2+v)%L
        groups[tuple(revealed)].append(sum(signs))
    for k,sums in groups.items():
        avg=F(sum(sums),len(sums))
        var=sum((x-avg)**2 for x in sums)/len(sums)
        assert avg==sum(v for _,v in k) and var==L-K
        assert F(4*K+4-K,4*K+4)>F(3,4)
        n+=1
print(f"{n} exact matching and adaptive conditional-variance checks")
