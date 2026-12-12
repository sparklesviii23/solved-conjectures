"""Condition on one fixed weight and retain the other two local variables."""
import spherical,fit,pool,sdp,solver,quartic,moment3
from moment3 import *
import os,sys,functools,itertools
vw=(0,1,1);vv=(0,2,0)
@functools.lru_cache(None)
def anchored(e):
    assert e[0]==0
    v,w=e[1:]
    return ([(e,(0,1,2))] if v>=w else [])+([((0,w,v),(0,2,1))] if v<=w else [])
def setup():
    moment3.mapto=sdp.mapto=anchored
    E[:]=[(0,i,j) for i in range(6) for j in range(i+1)]
def sym(M):
    return M
def marked(d,r):
    # Multiply the centered Z by words in X,Y before tracing against either marked cost.
    # The multiplication is carried out in the original slot order.
    center=[(W,Z),(ZERO,(X*r-I*3)*F(1,N-2)),(V,Y*F(1,N-2))]
    den=[(W,1),(ZERO,(r-9)*F(1,N-2)),(V,F(1,N-2))]
    for mark in range(2):
        X0,Y0=([X,Y] if not mark else [Y,X])
        def cc(s):
            for e,h in center:
                if s<6:
                    j=s%3
                    m=(X0,Y0,herm(0,1)*F(1,2))[j]
                    q=prodop(m,h).tr()
                    yield e,(I if s<3 else Y0)*q
                else:
                    l=(I,Y0,prodop(Y0,X0))[s-6]
                    yield e,(prodop(l,h)+prodop(h,reverseop(l)))*F(1,2)
        for t in [ZERO,V,vv]:
            p=one
            for power in range(d+1):
                for h in range(9):yield [(add(e,t),mark,f*p) for e,f in cc(h)]
                for Q in (I,Y0):yield [(add(e,t),mark,Q*(p*k)) for e,k in den]
                p=p*(2*xx-1)
            for Q in (I,Y0):yield [(add(e,t),mark,Q*(p*k)) for e,k in den]
    for m,h in [(I,9-r),(I*xx,3-r),(Y,3)]:
        yield [(V,0,m),(ZERO,0,I*(-h*F(1,N-1)))]
    yield [(ZERO,0,I)]
def prodop(a,b):
    C=a*b.c+A(B={k:t*a.c for k,t in b.B.items()})
    for (i,j),s in a.B.items():
        for (u,v),f in b.B.items():C=C+outer(i,v)*(s*G[j,u]*f)
    return C
def reverseop(a):
    return A(a.c.star(),{(j,i):x.star() for (i,j),x in a.B.items()})
def cap(r,e,ix,d):
    for bi,n,ops in sdp.wt.raw(d,False):
        vals=[]
        for H in ops:
            terms=[(e,ix,I*(H.tr()*3))]
            for i,t in enumerate([ZERO,V,W]):
                v=H.c+sum((m*G[j,i]*G[i,k] for (k,j),m in H.B.items()),P())
                terms.append((add(e,t),ix,I*(v*(-r if i==0 else -1))))
            vals.append(writefields(fields(terms)))
        yield ('cap',e,ix,bi),n,vals
def gram(r,l,h,a,b,c,al):
    for j,g in enumerate(marked(int(os.getenv('HPOW',2)),r)):yield j,0,[writefields(fields(g))]
    full=(0,1,1);asym=(0,1,2)
    def g(name,t,co,poly,D):
        yield from sdp.blocks1(name,t,co,poly,D,al,None,0)
    yield from g("vw",full,[(1,vw)],[ZERO],a)
    yield from g("v",asym,[(1,V)],[ZERO,V,W],b)
    yield from g("vv",asym,[(1,vv)],[ZERO,W],c)
    yield from g("1",full,[(1,ZERO)],[ZERO,V,W],b)
    yield from g("h-v",asym,[(h,ZERO),(-1,V)],[ZERO,V,W],c)
    yield from g("hvw",asym,[(h,vw),(-1,add(vw,V))],[ZERO],c)
    yield from g("vh-vv",asym,[(h,V),(-1,vv)],[ZERO,W],c)
    yield from g("vwide",full,[(1,vw)],[ZERO,V,W],c)
    if l:
        yield from g("v-l",asym,[(1,V),(-l,ZERO)],[ZERO,V,W],c)
        yield from g("vl",full,[(1,vw),(-l,V),(-l,W),(l*l,ZERO)],[ZERO],b)
    if os.getenv("BERN"):
        for i,j in itertools.product(range(3),range(2)):
            co={ZERO:1}
            for var,t,d in [(V,i,2),(W,j,1)]:
                for k in range(d):
                    u={}
                    for key,v in co.items():
                        k1=add(key,var)
                        u[key]=u.get(key,0)+v*(-l if k<t else h)
                        u[k1]=u.get(k1,0)+v*(1 if k<t else -1)
                    co=u
            yield from g(("b",i,j),asym,[(v,k) for k,v in co.items() if v],[ZERO],c)
    for e,inds in [(ZERO,[0,1]),(V,[0,1,2]),(vw,[0,1])]:
        for i in inds:yield from cap(r,e,i,b)
if __name__=='__main__':
    setup()
    r=F(sys.argv[1]);l=F(os.getenv('LO',0));h=F(os.getenv('HI',r))
    P=sdp.wt.info(gram(r,l,h,*map(int,sys.argv[2:5]),(1-.79313)/3))
    solver.solve([P],int(os.getenv("IT",50)),float(os.getenv("TOL",2e-8)))
