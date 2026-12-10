from fractions import Fraction as F
from itertools import permutations, product
from math import isqrt

def coord(p,j):
    return (p[0],p[1],-sum(p))[j]
def clip(P,j,k,sign):
    R=[]
    for a,b in zip(P,P[1:]+P[:1]):
        u,v=sign*(coord(a,j)-k),sign*(coord(b,j)-k)
        if u>=0 and (not R or R[-1]!=a): R.append(a)
        if u*v<0:
            t=F(u,u-v)
            R.append(tuple(x+t*(y-x) for x,y in zip(a,b)))
    if len(R)>1 and R[0]==R[-1]: R.pop()
    return R
def area(P):
    return abs(sum(x*v-y*u for (x,y),(u,v) in zip(P,P[1:]+P[:1])))
def canon(P):
    P=[b for a,b,c in zip(P[-1:]+P[:-1],P,P[1:]+P[:1])
       if (b[0]-a[0])*(c[1]-b[1])!=(b[1]-a[1])*(c[0]-b[0])]
    ans=[]
    for p,s in product(permutations(range(3)),(-1,1)):
        Q=sorted((s*coord(v,p[0]),s*coord(v,p[1])) for v in P)
        x,y=Q[0]
        ans.append(tuple((a-x,b-y) for a,b in Q))
    return min(ans)
def exact_straight(n):
    H=[(n,0),(n,-n),(0,-n),(-n,0),(-n,n),(0,n)]
    best=6*n*n
    for j,t,s in product(range(3),range(1-n,n),(-1,1)):
        A,R=clip(H,j,t,s),clip(H,j,t,-s)
        for k,w in product(range(3),range(1-n,n)):
            B,C=clip(R,k,w,1),clip(R,k,w,-1)
            a,b,c=map(area,(A,B,C))
            if min(a,b,c)==0 or a+b+c!=6*n*n: continue
            # Lattice cuts only: all corners integral.
            if any(F(z).denominator!=1 for P in (A,B,C) for V in P for z in V): continue
            d=max(a,b,c)-min(a,b,c)
            if d<best and len({canon(A),canon(B),canon(C)})==3: best=d
    return best
def formula(n):
    a=isqrt(3*n*n)
    opts=[a]+([a+1] if a+1<2*n else [])
    out=[]
    for x in opts:
        t=(x-n)%4
        g=(3*n-x)*min(t,4-t)
        out.append(max(g,F(3*abs(x*x-3*n*n)+g,2)))
    if len(opts)==2:
        e,f=(x*x-3*n*n for x in opts)
        out.append(max(e,f,-e-f)-min(e,f,-e-f))
    return min(out)
for n in range(2,21):
    x=exact_straight(n)
    assert x==formula(n),(n,x,formula(n))
assert formula(2)==6 and formula(3)==8
print("Exact straight-cut replay agrees for n=2..20; n=2,3 give 6,8.")
