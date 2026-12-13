"""Rational controls for the symmetric diagonal-cost face."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from math import floor
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'qutrit-pure-symmetric-cone'))
from roots import root,degree,nodes,invert
assert __debug__
V=F(79313,100000)
A=(1-V)/3
O=2**52
def tests(u,v,t,p):
    w=(4*u/3)**2
    W=1+w
    x=w/W
    a=p/2;s=(1-t)/2;b=s-a
    e=x*(1-x)
    d2=4*e*(1-v)
    h=a-A;H=h*h-a*a*d2
    g=(V+A)*t-A*s;f=(V+A)*s-A*t
    m=b-a*x;l=t+b-a*(1-x)
    D=l*m-a*a*e*v-a*a*d2/4
    B=1-2*a-A
    L=[F(637415,10**6)-x,b,h,H,(V*s)**2-a*a*d2,g+b,f-b,g*(g+a-t)-a*t*x,f*(f+t-a)-a*t*x,l+h,m+h]
    for r in [F(i,1000)for i in [10,15,20,25,30,35,40,45,50,55,60,65,70,75,80,85,90,95,100,110,120,130,140,150,165,180,200,225,250,275,300,350,400,500,630,750,1000,1500,2500,4000]]:
        L.append(4*D+2*B*h+B*B*r+H/r)
        if r in [F(i,100)for i in (1,4,10,20,35)]:L.extend([4*l+2*h+r+H/r,4*m+2*h+r+H/r])
    return [-z*W*W for z in L]
def controles():
    deg=(4,1,2,2)
    nn=list(product(*[range(n+1)for n in deg]))
    Y={p:tests(*[F(i,j) for i,j in zip(p,deg)])for p in nn}
    for j,n in enumerate(deg):
        V=invert(n)
        def row(p):
            x=[Y[p[:j]+(i,)+p[j+1:]]for i in range(n+1)]
            return [sum(c*d for c,d in zip(V[p[j]],z)) for z in zip(*x)]
        Y={p:row(p) for p in nn}
    # Repeated one-degree elevation.
    for j in [0,1]:
        while deg[j]<degree[j]:
            n=deg[j]+1
            deg=deg[:j]+(n,)+deg[j+1:]
            nn=list(product(*[range(m+1) for m in deg]))
            def row(p):
                i=p[j]
                q=p[:j]+(i-1,)+p[j+1:]
                if i==0:return Y[p]
                if i==n:return Y[q]
                return [(i*a+(n-i)*b)/n for a,b in zip(Y[q],Y[p])]
            Y={p:row(p) for p in nn}
    return Y
def net(delta):
    R=root(delta);Y=controles()
    return [[floor(O*z) for z in row] for row in zip(*[[R[p],*Y[p]]for p in nodes])]
def splitlines(j):
    d=degree[j]
    return [[nodes.index(p[:j]+(i,)+p[j+1:]) for i in range(d+1)] for p in nodes if p[j]==0]
lines=[splitlines(j) for j in range(4)]
def split(g,j):
    a=[0]*len(g);b=a.copy()
    for ix in lines[j]:
        x=[g[p] for p in ix]
        for r,q in zip(ix,reversed(ix)):
            a[r]=x[0];b[q]=x[-1]
            x=[(u+v)//2 for u,v in zip(x,x[1:])]
    return a,b
if __name__=="__main__":
    D=net(F(sys.argv[1]))
    print(len(D),len(D[0]),max(max(map(abs,k)) for k in D))
    for j in range(4):
        for k in D:
            x,y=split(k,j)
            assert all(min(k)<=v<=max(k) for v in x+y)
