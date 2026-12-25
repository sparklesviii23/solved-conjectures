"""Rational controls for the word estimates in 399. Standard Python."""
from fractions import Fraction as Q
from math import comb, log
from itertools import product

for i in range(3500,5000):
    p=Q(i,10000)
    P=Q(i+1,10000)
    q=1-p
    M=Q(286 if i<3600 else 307 if i<3820 else 375,1000)
    # Independent upper endpoints for p and q over each mesh interval.
    U=[[P*P*q**n for n in range(3)],
       [P*P+P*q*q,P*q,P*q*q],
       [P*P+2*P*q*q,P*P*q+P*q*q*(1+q),P*q*q*(2-p)]]
    # The r=1,n=0 entry is increasing in p and reaches exactly 3/8.
    U[1][0]=P*P+P*(1-P)**2
    for r,n in product(range(3),range(3)):
        assert U[r][n]**2 <= M*M*Q(3,2)**(2*r-n-2),(i,r,n)
print("All 13500 rational pair bounds hold")
for M,lam in [(Q(286,1000),Q(13,7)),(Q(307,1000),Q(16,9)),(Q(375,1000),Q(1619,1000))]:
    assert lam*lam*M<1
print("All three geometric factors are below 1")

def counts(g):
    # Compare the word representation against directly constructed semigroups.
    total=[0]*(g+1)
    total[g]=1
    for F in range(1,2*g):
        for bits in product(range(2),repeat=F-1):
            w=(0,)+bits+(1,)
            s=sum(bits)
            m=g-s
            if m<1:continue
            A={i for i in range(F+1) if not w[i]}
            gaps={i for i in range(F+1) if w[i]}
            if any(m+x+y in gaps for x in A for y in A):continue
            D={y-x for x in A for y in gaps if y>x}
            t=g-len(D)
            H={0}|{m+i for i in A}
            V=set(range(m+F+1))-H
            assert len(V)==g and len([i for i in V if all(i+j not in V for j in H if j)])==t
            total[t]+=1
    return total[1:]

for g,number in enumerate([1,2,4,7,12,23,39,67,118,204],start=1):
    values=counts(g)
    assert sum(values)==number
    print(g,values)
