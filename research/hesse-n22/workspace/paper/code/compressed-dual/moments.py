"""Exact partial-trace / symmetric-extension composition on matrix units."""
from fractions import Fraction as F
from itertools import product
from math import comb


def exponents(d,k):
    return [p for p in product(range(k+1),repeat=d) if sum(p)==k]


def shift(p,i,step):
    return p[:i]+(p[i]+step,)+p[i+1:]


def extend(X):
    # Sum of creation_i X derivative_i, on unnormalized monomials.
    Y={}
    for (p,q),a in X.items():
        for i in range(len(p)):
            key=shift(p,i,1),shift(q,i,1)
            Y[key]=Y.get(key,0)+a*(1+q[i])
    return Y


def contract(X):
    Y={}
    for (p,q),a in X.items():
        for i in range(len(p)):
            if p[i] and q[i]:
                key=shift(p,i,-1),shift(q,i,-1)
                Y[key]=Y.get(key,0)+a*p[i]
    return Y


def check():
    for d in (3,4):
        for p,q in product(exponents(d,2),repeat=2):
            X={(p,q):1}
            Y=extend(contract(X))
            Y[p,q]=Y.get((p,q),0)+d+4
            assert Y==contract(extend(X))
        assert F(9,d+4)>1
        assert F(d,comb(d+2,3))-F(d,comb(d+1,2))+F(1,4)==F(1,20)
    # At y=0 and y=1-x these nonnegative factors are the excess
    # of (x+y)/4-xy over x(x-1/2)^2. The excess is affine in y.
    for x in map(F,range(4)):
        assert x/4-x*(x-F(1,2))**2==x*x*(1-x)
        assert F(1,4)-x*(1-x)-x*(x-F(1,2))**2==(1-x)*(x-F(1,2))**2
