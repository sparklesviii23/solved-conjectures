from fractions import Fraction as Q
from math import prod
from itertools import product
n=0
for k in range(1,61):
    r=Q(1,k+3);z=(1-r*r)/(1+r*r);v=2*r/(1+r*r)
    u=(1-z)/2
    c=1-2*u
    T0,T1=Q(1),c
    U0,U1=Q(0),Q(1)
    re,im=Q(1),Q(0)
    for j in range(1,21):
        re,im=re*c-im*v,re*v+im*c
        assert T1==re and v*U1==im
        T0,T1=T1,2*c*T1-T0
        U0,U1=U1,2*c*U1-U0
        n+=1
# Exact independent product variance identity with bounded factors.
for k in range(1,9):
    mu=[Q(i+1,i+3) for i in range(k)]
    sig=[Q(1,i+4) for i in range(k)]
    xs=[prod(a+b*s for a,b,s in zip(mu,sig,v)) for v in product([-1,1],repeat=k)]
    mean=prod(mu)
    assert sum(xs)/len(xs)==mean
    assert sum((x-mean)**2 for x in xs)/len(xs)==prod(a*a+b*b for a,b in zip(mu,sig))-mean*mean
    n+=1
print(f'PASS {n} exact dephasing identities and product-moment checks')
