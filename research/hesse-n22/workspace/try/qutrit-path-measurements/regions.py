from fractions import Fraction as Q
from itertools import combinations
def roots(seq):
    return [Q(t,10000) for t in seq]
def breaks(seq):
    z=roots(seq)
    assert 0<z[0] and all(x<y for x,y in zip(z,z[1:]))
    return [x*y for x,y in zip(z,z[1:])]
def bound(x,y,seq):
    return min((x*k+y/k)/2 for k in roots(seq))
def vertices(case,seq):
    # r,s,t over the rationals encode r*x+s*y=t.
    a=breaks(seq)
    b=[z for z in a if z<1]
    wall=[(1,0,0),(0,1,0)]
    if case=='end':
        wall.extend([(1,0,1),(0,1,1)])
        wall.extend((z,-1,0) for z in a)
        wall.extend((0,1,1-z) for z in b)
    else:
        assert case=='mid'
        wall.extend([(1,1,1),(1,-1,0)])
        wall.extend((1,0,z) for z in b)
        wall.extend((0,1,z) for z in b)
    seen=set()
    for (r,s,t),(h,k,l) in combinations(wall,2):
        D=r*k-h*s
        if not D:continue
        x=Q(t*k-l*s,D)
        y=Q(l*r-h*t,D)
        if not (0<=x<=1 and 0<=y<=1):continue
        if case=='mid' and not (x<=y and x+y<=1):continue
        seen.add((x,y))
    return sorted(seen)
def envelope(case,seq,x,y):
    if case=='end':B,T,U,D=x,y,1-y,Q(1)
    else:B,T,U,D=Q(1),x,y,Q(1)
    return B,T,U,D,bound(B,T,seq),bound(D,U,seq)
