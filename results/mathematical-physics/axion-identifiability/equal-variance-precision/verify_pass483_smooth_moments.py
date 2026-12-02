"""Exact Laurent check of moment cancellation in the smooth lower witness."""
from math import comb
from fractions import Fraction as Q
def coefficient(a,b,k):
    return sum(v*b.get(k-i,0) for i,v in a.items())
def mul(a,b):
    return {i:coefficient(a,b,i) for i in range(min(a)+min(b),max(a)+max(b)+1)}
n=0
for r in range(1,6):
    sin={2*j-2*r:Q((-1)**(r+j)*comb(2*r,j),2**(2*r)) for j in range(2*r+1)}
    for m in range(2*r+1,2*r+24):
        osc={-m:Q(1,2),m:Q(1,2)}
        density=mul(sin,osc)
        for d in range(m-2*r):
            mon={2*j-d:Q(comb(d,j),2**d) for j in range(d+1)}
            assert coefficient(density,mon,0)==0
            n+=1
        d=m-2*r
        mon={2*j-d:Q(comb(d,j),2**d) for j in range(d+1)}
        assert coefficient(density,mon,0)!=0
print(f'PASS {n} rational vanishing moments and 115 first nonzero moments')
