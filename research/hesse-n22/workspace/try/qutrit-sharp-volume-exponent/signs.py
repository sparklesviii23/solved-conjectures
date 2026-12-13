"""Rational checks for the sharp exponent of volume-weighted polar assignments."""
from fractions import Fraction as F
from math import comb
from collections import defaultdict
if not __debug__:raise RuntimeError('Assertions required')
def poly(*terms):
    out=defaultdict(F)
    for x in terms:
        for i,k in x.items():out[i]+=k
    return dict((i,k) for i,k in out.items() if k)
def mul(*factors):
    out={(0,0):F(1)}
    for f in factors:
        if isinstance(f,(int,F)):f={(0,0):F(f)}
        d=defaultdict(F)
        for (i,j),u in out.items():
            for (s,t),v in f.items():d[i+s,j+t]+=u*v
        out=poly(d)
    return out
def dr(f):return {(i-1,j):i*v for (i,j),v in f.items() if i}
def derivative(a):
    w={(1,0):2,(0,0):1}
    z={(2,0):2,(1,0):1,(0,0):-1}
    t={(0,0):a-F(4,9),(1,0):F(4,9)}
    for k in range(6):
        exponent={(0,1):1,(0,0):-k}
        t=poly(mul(3,exponent,w,w,t),mul(z,w,dr(t)),mul(-4*k,z,t))
    assert max(i for i,j in t)==13 and max(j for i,j in t)==6
    return t
def bern(f,lo,hi):
    # r=(1+s)/2 and exponent=lo+(hi-lo)*t
    out=defaultdict(F)
    for (i,j),v in f.items():
        for k in range(i+1):
            for m in range(j+1):out[k,m]+=v*F(comb(i,k),2**i)*comb(j,m)*lo**(j-m)*(hi-lo)**m
    for i in range(14):
        for j in range(7):
            z=sum(v*F(comb(i,k),comb(13,k))*F(comb(j,m),comb(6,m)) for (k,m),v in out.items() if k<=i and m<=j)
            yield (i,j),z
def sixth():
    for a in [F(68957,10**6),F(68958,10**6)]:
        T=derivative(a)
        for lo,hi in [(F(1318,1000),F(3,2)),(F(3,2),F(2))]:
            terms=dict(bern(T,lo,hi))
            print("alpha",a,"exponents",lo,hi,"coefficients",len(terms),"zero",sum(t==0 for t in terms.values()))
            for (i,j),x in terms.items():
                assert (x==0 if hi==2 and (i,j)==(0,6) else x<0),(i,j,x)
if __name__=="__main__":sixth()
