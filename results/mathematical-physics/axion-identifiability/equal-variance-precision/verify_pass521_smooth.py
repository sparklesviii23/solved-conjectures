"""Exact rational reproduction checks; the derivative estimates are analytical."""
from fractions import Fraction as F
from math import comb
from functools import cache

@cache
def arc(n):
    return F(comb(n,n//2),2**n) if n%2==0 else F(0)
@cache
def w(n):
    return arc(n)+arc(n+1)
def mul(a,b):
    v=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            v[i+j]+=x*y
    return v
p,prev=[[1],[-1,2]],None
for i in range(1,38):
    q=[0]+[2*x for x in p[i]]
    for j,x in enumerate(p[i-1]):
        q[j]-=x
    p.append(q)
checks=0
for L in range(1,9):
    cutoff=[F(comb(L,j),2**L) for j in range(L+1)]
    for m in range(0,25):
        kernel=[sum(q[i] for q in p[:m+L+1] if i<len(q)) for i in range(m+L+1)]
        q=mul(kernel,cutoff)
        for j in range(m+1):
            assert sum(x*w(i+j) for i,x in enumerate(q))==1
            checks+=1
print(f"{checks} exact weighted reproduction checks")
