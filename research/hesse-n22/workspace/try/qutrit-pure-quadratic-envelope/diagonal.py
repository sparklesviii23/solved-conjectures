"""Exact failure on the diagonal of the rounded adaptive quadratic test."""
from fractions import Fraction as F
import json
from itertools import product
from pathlib import Path
V=F(79313,100000)
alpha=(1-V)/3
s,a,b,c=(F(i,1000) for i in [246,265,112,150])
x=F(1,2)
assert s+2*(a+b)==1
def check():
    # Coordinates are (q,h,eta).  The pure axis is (q+h)/sqrt(2).
    A=[[F(0),F(0),F(0)],[F(0),a,c],[F(0),c,b]]
    Z=[[s/2,s/2,F(0)],[s/2,s/2,F(0)],[F(0),F(0),F(0)]]
    assert a>0 and a*b-c*c>0
    for U,W,p,r in [(A,Z,a+b,s),(Z,A,s,a+b)]:
        M=[[U[i][j]-W[i][j]+((V+alpha)*r-alpha*p)*(i==j) for j in range(3)] for i in range(3)]
        piv=[]
        for i in range(3):
            assert M[i][i]>0
            piv.append(M[i][i])
            for j,k in product(range(i+1,3),repeat=2):M[j][k]-=M[j][i]*M[i][k]/M[i][i]
        print('binary',p,'pivots',*piv)
def basis(n):
    w=2*x/F(637415,1000000)-1
    t=[F(1),w]
    while len(t)<n:t.append(2*w*t[-1]-t[-2])
    return t[:n]
def gram(U):
    sq=lambda v:sum(h*h for h in v)
    for v in U:yield -sq(v)
    for i in range(len(U)):
        for j in range(i):
            for e in [-1,1]:yield -sq([u+e*v for u,v in zip(U[i],U[j])])
def values():
    for t in basis(5):
        for h in [s*s,s*a,s*b,a*a,a*b,b*b,c*c]:
            for f in [x-F(1,3),F(1,2),F(1,4)]:yield 2*t*h*f
        for _ in range(6):yield F(0)
    # w=(1,0) and eta=(0,1) in the two horizontal coordinates.
    for W in [[[p,0] for p in (s,a,b)]+[[0,c]],
              [[p/2,0,0,-p/2] for p in (s,a,b)]+[[0,c,c,0]],
              [[p,0,0,0] for p in (s,a,b)]+[[0,c,c,0]]]:
        yield from gram([[t*h for h in v] for t in basis(2) for v in W])
    # At inner product 1, every normalized scalar zonal polynomial equals 1.
    for k in range(3,7):
        for j in range(k//2+1):yield from gram([[s],[a],[b]])
if __name__=="__main__":
    check()
    z=json.loads(Path("diagonal.json").read_text())
    phi=list(values())
    assert len(z)==len(phi)==435
    result=sum(F(v,10**10)*p for v,p in zip(z,phi))
    print("exact score",result,"less than -97/10000")
    assert result<F(-97,10000)
