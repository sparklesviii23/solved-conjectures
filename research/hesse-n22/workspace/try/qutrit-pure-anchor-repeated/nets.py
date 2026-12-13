from fractions import Fraction as F
from pathlib import Path
from itertools import product
from math import floor
from functools import lru_cache
import sys,json
assert __debug__
base=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(base/'qutrit-pure-symmetric-cone'))
from roots import invert
from certify import score,T,profiles
Z=[F(c,10**10) for c in json.loads((base/'qutrit-pure-symmetric-cone'/'coeff.json').read_text())]
V=F(79313,100000)
A=(1-V)/3
O=2**52
degree=(10,1,3,3)
nodes=list(product(*[range(n+1) for n in degree]))
def coupling(x,R):
    h=T(2*x/F(637415,1000000)-1,5)
    L=[x-F(1,3),R,(1-x)/2]
    total=sum(2*u*l*Z[j*27+18+i] for j,u in enumerate(h) for i,l in enumerate(L))
    p=profiles([F(0),F(0),F(0),F(1),F(0),F(0),F(0),h[1]])
    for i,u in enumerate(p):
        total-=u*(Z[135+i]+2*Z[199+i]+2*Z[263+i])
    return total
@lru_cache(None)
def parts(u,t,p):
    w=4*u/3;W=1+w*w;x=w*w/W;R=w/W
    a=p/2;s=(1-t)/2;b=s-a
    return score(x,F(1),t,a,b,Z,R),coupling(x,R)
def values(u,q,t,p,target):
    w=4*u/3;W=1+w*w;x=w*w/W
    a=p/2;s=(1-t)/2;b=s-a
    c=q/16
    g=(V+A)*t-A*s;f=(V+A)*s-A*t
    d=g*(g+a-t)-a*t*x
    e=f*(f+t-a)-a*t*x
    r,k=parts(u,t,p)
    L=[F(637415,10**6)-x,b,a*b-c,g+b,f-b,d,e,g-t*x,f+t*x,
       (g+b)*d-(g-t*x)*c,(f-b)*e-(f+t*x)*c,
       (g+b)*(g+a-t*(1-x))-c,(f-b)*(f-a+t*(1-x))-c]
    return [(r+k*c-target)*W**5,*[-h*W for h in L]]
def net(delta):
    Y={p:values(*[F(i,j) for i,j in zip(p,degree)],delta)for p in nodes}
    for j,n in enumerate(degree):
        V=invert(n)
        def row(p):
            x=[Y[p[:j]+(i,)+p[j+1:]]for i in range(n+1)]
            return [sum(c*d for c,d in zip(V[p[j]],z)) for z in zip(*x)]
        Y={p:row(p) for p in nodes}
    return [[floor(O*z) for z in row] for row in zip(*[Y[p] for p in nodes])]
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
