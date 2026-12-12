"""Extra conditional harmonic squares in the complement of the cost ray."""
import pool
from moment3 import *
import os,sys,quartic
from functools import lru_cache

def power(g,n):
    t=one
    for _ in range(n):t=t*g
    return t

@lru_cache(None)
def kernel(m,k,mode,j,l):
    # g = <Q_0 v_j,Q_0 v_l>.  Normal order of b and g maintains phase invariance.
    b=G[0,j]*G[l,0]
    g=G[j,l]-b.star()
    h=g*g.star()
    d=(1-G[0,j]*G[j,0])*(1-G[0,l]*G[l,0])-h
    a=m-k
    h0=(power(g,a) if a>=0 else power(g.star(),-a))
    y=abs(a)
    for _ in range(1):
        if min(m,k)==1:h0=h0*(h-(1+y)*d)
        if min(m,k)==2:h0=h0*(h*h-4*h*d+d*d)
    if mode=='s':
        z=h0*power(b,a)
        return I*((z+z.star())*F(1,2))
    z=h0*(power(b,a-1) if a>=1 else power(b.star(),1-a))
    T=(outer(j,l)*z+outer(l,j)*z.star())*F(1,2)
    if mode=='c':
        t=(g.star()*z+g*z.star())*F(1,2)
        T=I*t-T
    return T
def blocks2():
    level=int(os.getenv("LEVEL",2))
    for mode in 'svc':
        for m,k in [(0,0),(1,0),(1,1),(2,0),(2,1),(2,2),(0,1),(1,2),(0,2)]:
            if mode=='s' and m<k:continue
            for i in [0,1,2]:
                d=level if i<2 else level-1
                if m+k>=3:d=min(d,2 if i==0 else 1)
                row=[(e,p) for e in [0,1] for p in range(d+1)]
                yield (mode,m,k,i),row
def terms(key,p,q):
    mode,m,k,i=key
    for j in [1,2]:
        A=kernel(m,k,mode,1,j)
        f=power(2*xx-1,p[1])*power(2*G[0,j]*G[j,0]-1,q[1])
        if j==1:f=f*F(1,N-2)
        e=(i,p[0]+q[0],0) if j==1 else (i,p[0],q[0])
        yield e,0,A*f
def gram():
    for key,row in blocks2():
        cols=[]
        for i,p in enumerate(row):
            for j,q in enumerate(row[:i+1]):
                t=list(terms(key,p,q))
                if i!=j:t+=list(terms(key,q,p))
                cols.append(writefields(fields(t)))
        yield ('harm',key),len(row),cols
def setup():
    os.environ.setdefault('UNIT','2')
    os.environ.setdefault('MINORS','1')
    eng=pool.setup()
    old=quartic.gram
    def new(*args):
        yield from old(*args)
        yield from gram()
    quartic.gram=new
    return eng
if __name__=="__main__":
    setup().fit(4,0,float(sys.argv[1]),.4,*map(int,sys.argv[2:5] or (12,10,6)))
