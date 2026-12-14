"""Couple both output spinors through the same symmetric tensor."""
import sys
sys.path.insert(0,'../qutrit-conditional-harmonics')
from spherical import *
import spherical
from math import comb
@lru_cache(None)
def kernel2(m,n,t,l,j,k):
    if t and not l:return kernel2(m,n,l,t,k,j)
    x=G[0,j]*G[j,0];y=G[0,k]*G[k,0]
    b=G[0,j]*G[k,0];g=G[j,k]-b.star()
    D=(1-x)*(1-y)-g*g.star()
    a=m-n-1
    phase=power(b if a>=0 else b.star(),abs(a))
    if t==l:
        r=m-t;s=n+t
        w=sum(power(g,r-i)*power(g.star(),s-i)*power(D*(-1),i)*(comb(r,i)*comb(s,i)) for i in range(min(r,s)+1))
        w=w*phase*comb(m+n,r)
        H=outer(j,k)*w+outer(k,j)*w.star()
        if t:H=I*(g*w+g.star()*w.star())-outer(k,j)*w-outer(j,k)*w.star()
    else:
        w=sum(power(g,m-i)*power(g.star(),n+1-i)*power(D*(-1),i-1)*(comb(m,i)*comb(n,i-1)) for i in range(1,min(m,n+1)+1))
        w=w*phase*comb(m+n,m)
        H=outer(j,j)*((1-y)*(w+w.star()))-outer(j,k)*(g*w)-outer(k,j)*(g*w).star()
    return H*F(1,2)
def specs():
    for m,n in [(1,0),(2,0),(1,1),(2,1)]:
        for i in range(3):
            yield (m,n,i),[(t,e,p) for t in (0,1) for e in (0,1) for p in range(3 if i==0 else 2)]
def terms2(key,a,b):
    m,n,i=key
    for j in [1,2]:
        A=kernel2(m,n,a[0],b[0],1,j)
        f=power(2*xx-1,a[2])*power(2*G[0,j]*G[j,0]-1,b[2])
        if j==1:f=f*F(1,7)
        e=(i,a[1]+b[1],0) if j==1 else (i,a[1],b[1])
        yield e,0,A*f
def squares():
    for key,row in specs():
        cols=[]
        for i,p in enumerate(row):
            for j,q in enumerate(row[:i+1]):
                t=list(terms2(key,p,q))
                if i!=j:t+=list(terms2(key,q,p))
                cols.append(writefields(fields(t)))
        yield ('spin',key),len(row),cols
def spin_setup():
    engine=spherical.setup()
    old=quartic.gram
    def new(*args):
        yield from old(*args)
        yield from squares()
    quartic.gram=new
    return engine
if __name__=='__main__':spin_setup().fit(4,0,float(sys.argv[1]),.4,12,10,6)
