"""Exact symmetric-square row constraints and a moment-sensitive polar-pair bound."""
from fractions import Fraction as F
from itertools import combinations
from math import isqrt


def root_upper(q):
    assert q >= 0
    grid = 10**16
    n = isqrt(q.numerator * grid**2 // q.denominator)
    return F(n + (n*n*q.denominator != q.numerator*grid**2), grid)


def projection(h, j):
    diag = [a*b for a,b in zip(h,j)]
    partial = list(diag)
    trace = sum(diag)
    norm = sum(y*y for y in diag)
    for a,b in combinations(range(3), 2):
        k = (h[a]*j[b]+h[b]*j[a])/2
        partial[a] += k/2
        partial[b] += k/2
        trace += k
        norm += k*k
    return trace, norm - F(4,5)*sum(y*y for y in partial) + trace**2/10


def determinant_interval(Q, excess):
    tau = root_upper(F(6,5)*excess)
    dh = 1-2*Q
    lo = max(F(0), (dh-tau)/(1-3*tau)) if tau < F(1,3) else F(0)
    hi = min(F(1,4), (dh+tau)/(1+3*tau))
    assert lo <= hi
    return lo,hi


def pair_rectangle(v,m,excess):
    # Upper constants for ell(1/4), ell'(1/4) and the directed Taylor remainder.
    a,b,k = F(669873,10**7), F(288676,10**6), F(83,1000)
    assert (2-4*a)**2 < 3 and 2-4*a > 0 and 12*b*b > 1
    r = F(173205,100000)
    assert r*r < 3 and 2*r*(1+r/2)**2*k > 1
    trace_ratio = 3/(1-v)-2
    return (2*(1-v)-v*m)/3-a-b*root_upper(F(7,40)*excess)-k*trace_ratio*m*excess/3


def verify():
    # The identities are polynomials of degree <=4 in the eigenvalue parameter.
    for e in (F(0),F(1,8),F(1,4),F(3,8),F(1,2)):
        g = (F(0),e,1-e)
        p = (F(1),F(0),F(0))
        h = (F(0),e-F(1,2),F(1,2)-e)
        d, anis = e*(1-e),1-2*e
        assert projection(g,g)==(1-d,F(3,10)*(1-3*d)**2)
        assert projection(h,h)==(anis**2/4,F(27,160)*anis**4)
        assert projection(p,g)==(F(1,2),F(7,40)-2*d/5)
        low,high=3*e/4,F(1,2)-e/4
        Q=(2*low**2+6*high**2)/3
        assert 1-2*Q==d and determinant_interval(Q,F(0))==(d,d)
    for m in map(F,('0.32','0.35','0.40','0.45','0.50')):
        v=F(143,200)
        lo,hi=0,100000
        while hi-lo>1:
            mid=(lo+hi)//2
            if pair_rectangle(v,m,F(mid,100000))>=0:
                lo=mid
            else:
                hi=mid
        assert lo>0 and pair_rectangle(v,m,F(lo,100000))>0
        print('Optimized-pair sufficient rectangle at',v,'m <=',m,'E <=',F(lo,100000))
    print('Verified fourth-degree symmetric-square norm and reciprocal-cost identities.')
