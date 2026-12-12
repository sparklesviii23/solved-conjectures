"""Centered weighted global cost or weighted trace times the projector."""
from quartic import *
from mark import markgenerate
import sdp,quartic,solver
os.environ['Q']='2'
def build(terms):
    out={}
    for e,i,H in terms:
        for ep,r in mapto(e):
            V=H.perm(r)
            if i>=4:
                for (j,k),w in V.B.items():
                    for n,t in w.items():
                        key=(ep,0,2+i,1+3*j+k,n)
                        if t:out[key]=out.get(key,0)+t
            elif i==3:
                assert not V.B
                for n,t in V.c.items():
                    key=(ep,0,5,0,n)
                    if t:out[key]=out.get(key,0)+t
            else:
                h=r[i]
                for a,w in polynomials(V,h):
                    for n,t in w.items():
                        key=(ep,0,2+h,a,n)
                        if t:out[key]=out.get(key,0)+t
    return out
def trP(i,H):
    return H.c+sum((m*G[j,i]*G[i,k] for (k,j),m in H.B.items()),P())
def sl(i,H,k):
    return H if k==4 else I*trP(i,H)
def moment(D,k,level):
    # k=4 for K=average cost, k=5 for R=average of s P.
    # tr(K)=M, tr(R)=M. Track only the traceless component of either matrix.
    for terms in markgenerate(D):
        yield [(e,k,H) for e,H in terms]
    for e in [ZERO,U,V,UV]+([UU,(0,2,0),UUV,(1,2,0)] if level else []):
        r=one
        for ell in range(D+2):
            for H in (X*r,Y*r,herm(0,1)*r):
                yield [(add(e,W),2,sl(2,H,k)),(add(e,U),0,sl(0,H,k)*F(1,7)),(add(e,V),1,sl(1,H,k)*F(1,7)),(e,k,H*F(-9,7)),(e,3,I*(H.tr()*F(-3,7)))]
            r=r*(2*xx-1)
    for e in [ZERO,U,UU]:
        yield [(add(e,V),1,sl(1,X,k)),(add(e,U),0,sl(0,X,k)*F(1,8)),(e,k,X*F(-9,8)),(e,3,I*F(-3,8))]
def slack(H,e,k,m,top,mode):
    # A and B are omitted-label sums of u_i A_i and u_i s_i P_i
    def A(j,sg):
        yield e,j,H*(9*sg)
        yield e,3,I*(H.tr()*(3*sg))
        for i,E1 in enumerate((U,V,W)):yield add(e,E1),i,sl(i,H,j)*(-sg)
    def frame(sg):
        yield e,3,I*(H.tr()*(3*sg))
        for i,E1 in enumerate((U,V,W)):yield add(e,E1),3,I*(trP(i,H)*(-sg))
    def trace(sg):
        yield e,3,I*(H.tr()*(9*sg))
        for i,E1 in enumerate((U,V,W)):yield add(e,E1),i,I*(H.tr()*(-sg))
    if mode=='lower':
        yield from A(k,1)
        if k==5:yield from frame(-m)
    elif mode=='upper':
        yield from A(k,-1)
        if k==5:yield from frame(top)
        else:
            yield from trace(1)
            yield from frame(-m)
    elif mode=='joint':
        yield from trace(1)
        yield from A(4,-1)
        yield from A(5,-1)
    elif mode=='plane':
        yield from A(k,-1)
        yield from trace(1-m*0)
    elif mode=='plane2':
        yield from A(k,-1)
        yield from frame(m)
        yield from trace(1)
        # sum (s_i-mM) (I-P_i)
        yield e,3,I*(H.tr()*(-9*m))
        for i,E1 in enumerate((U,V,W)):yield add(e,E1),3,I*(H.tr()*m)
    else:raise ValueError
def search(D,inc,alpha,m,a,b,c,k=2):
    level=int(os.getenv("LEVEL",0))
    ks=list(map(int,os.getenv('MEAN','4')))
    top=(1/alpha-2)*float(os.getenv('TOP',1))
    for j in ks:
        for l,terms in enumerate(moment(int(os.getenv('D',1)),j,level)):
            yield ('center',j,l),0,[build(terms)]
    yield from quartic.gram(D,inc,alpha,m,a,b,c,k)
    for j in ks:
        sides=['lower','upper']+(['plane2'] if j==5 else [])+(['joint'] if j==5 and 4 in ks else [])
        for side in sides:
            for e in [ZERO,U,UV,UU,UVW,UUV]:
                for bi,n,ops in wt.raw(c,False):
                    yield ('slack',j,side,e,bi),n,[build(slack(H,e,j,m,top,side)) for H in ops]
def main(v,m,a,b,c):
    P=wt.info(search(2,1,(1-v)/3,m,a,b,c))
    solver.solve([P],int(os.getenv("IT",65)))
if __name__=='__main__':main(*map(float,sys.argv[1:3]),*map(int,sys.argv[3:]))
