"""Nonnegative conditional sums of matrix and scalar kernels."""
from quartic import *
import sdp,quartic
os.environ['Q']='2'
def plus(e,f,g):return add(add(e,f),g)
def wpow(x,p):
    z=one
    for _ in range(p):z=z*x
    return z
def obs(t,i):
    # operator word for pivot X and second slot i
    return [(),(i,),(i,0)][t]
def word2(a,b,j,k):
    t=obs(a,j)+obs(b,k)[::-1]
    return w(*t) if t else I
def arg(r,i=1):
    return wpow(2*G[0,i]*G[i,0]-1,r)
def kernel(i,t,r,A0,kind,j,k):
    # rows t=(weight exponent, overlap exponent, observable kind)
    u,v,l=t
    y,z,h=r
    e0=add((i,0,0),tuple(u*int(m==j)+y*int(m==k) for m in base))
    m=arg(v,j)*arg(z,k)
    if kind=='matrix':
        op=word2(l,h,j,k)
        if A0:
            op=I*(op.tr()-(word2(l,h,j,k).c+sum((M*G[b,0]*G[0,a] for (a,b),M in op.B.items()),P())))-op
    elif kind=='cov':
        op=word2(1,1,j,k)*F(-1,3)
    else:
        f=G[j,k]*G[k,j]
        g=G[0,j]*G[j,k]*G[k,0]
        u0=G[0,j]*G[j,0];v0=G[0,k]*G[k,0]
        if kind=='welch':f=f-F(1,3)
        if kind=='cos':f=g-u0*v0
        if kind=='comp':f=f-g-g.star()+u0*v0-(one-u0)*(one-v0)*F(1,2)
        op=I*f
    return e0,0,op*m
def terms(i,t,r,A0,kind):
    yield kernel(i,t,r,A0,kind,1,2)
    a,l,H=kernel(i,t,r,A0,kind,1,1)
    yield a,l,H*F(1,7)
    if kind=='cov':
        # sum v h^2 Y - 1/3 sum v w h h' Y Z from frame contraction
        assert t[0]==r[0]==1
        yield (i,1,0),0,Y*(arg(t[1]+r[1])*F(1,7))
def families(level):
    for i in [0,1,2]:
        fx=[(e,p,j) for e in [0,1] for p in range(level+1) for j in [0,1,2]]
        for neg in [False,True]:yield i,fx,neg,'matrix'
        for kind in ['welch','cos','comp']:
            yield i,[t for t in fx if t[-1]==0],False,kind
        yield i,[(1,g,0) for g in range(level+1)],False,'cov'
def gram(D,inc,alpha,m,a,b,c,k=0):
    yield from quartic.gram(D,inc,alpha,m,a,b,c,k)
    for i,fx,dual,kind in families(int(os.getenv('H',1))):
        cols=[]
        for j,t in enumerate(fx):
            for l,r in enumerate(fx[:j+1]):
                f=list(terms(i,t,r,dual,kind))
                if l!=j:f+=list(terms(i,r,t,dual,kind))
                cols.append(writefields(fields(f)))
        yield ('cond',i,dual,kind),len(fx),cols
sdp.gram=gram
if __name__=='__main__':run(*map(int,sys.argv[1:3]),*map(float,sys.argv[3:5]),*map(int,sys.argv[5:]))
