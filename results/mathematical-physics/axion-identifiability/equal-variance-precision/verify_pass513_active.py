"""Finite exact dyadic localization and alias derivative identities."""
from fractions import Fraction as F
from random import Random
rng=Random(513)
checks=0
for _ in range(160):
    m=rng.randrange(1,7)
    atoms=[F(rng.randrange(-128,129),128) for i in range(m)]
    keep=[(-F(1),F(1),0,m)]
    for depth in range(10):
        nxt=[]
        for a,b,lo,hi in keep:
            c=(a+b)/2
            mid=sum(p<=c for p in atoms)
            for x,y,L,U in [(a,c,lo,mid),(c,b,mid,hi)]:
                if U>L:nxt.append((x,y,L,U))
        assert len(nxt)<=m and sum(U-L for _,_,L,U in nxt)==m
        keep=nxt
        checks+=1
for n in range(1,120):
    a,b,w,v=F(n,210),F(n+1,210),F(2,7),F(1,8)
    cos1,cos2=1-a*a,1-b*b
    xy=(-w*a,-v*b)
    uv=(4*cos1*xy[0],4*cos2*xy[1])
    assert xy[0]*uv[1]-xy[1]*uv[0]==4*w*v*a*b*(cos2-cos1)!=0
    checks+=1
print(f"{checks} exact localization and determinant checks")
