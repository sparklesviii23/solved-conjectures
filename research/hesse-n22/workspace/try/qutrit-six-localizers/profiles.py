"""Condition on the quadratic moment of the contact weights."""
import window
from window import *
from quartic import U4,U3,U3V,U2V2
from itertools import product
def variance(D,h):
    vv=add(V,V);ww=add(W,W)
    for e in [ZERO,U,V,UV]:
        r=one
        for ell in range(D+2):
            for i,M in [(0,I*r),(0,Y*r)]:
                yield [(add(e,ww),i,M),(e,i,M*(-9*h/(N-2))),(add(e,UU),i,M*F(1,N-2)),(add(e,vv),i,M*F(1,N-2))]
            r=r*(2*xx-1)
def upper(D,inc,alpha,m,a,b,c,k=0):
    for e in (U4,U3,U3V,U2V2):
        if e not in E:E.append(e)
    h=F(os.getenv('H','1.6'))
    for j,f in enumerate(variance(D,h)):yield ('moment',j),0,[writefields(fields(f))]
    yield from original(D,inc,alpha,m,a,b,c,k)
    if os.getenv('ANG'):yield from spherical.gram()
    if os.getenv('SLACK'):
        # Jensen over the remaining slots
        z=N-3
        for e,inds in [(ZERO,[0]),(U,[0,1]),(UV,[0,2])]:
            for i in inds:
                for bi,n,ops in sdp.wt.raw(6,True):
                    cols=[]
                    for H in ops:
                        t=[(e,i,H*(9*h-F(81,z)))]
                        for x in [U,V,W]:
                            t.extend([(add(e,x),i,H*F(18,z)),(add(e,add(x,x)),i,H*F(-z-1,z))])
                        for x in [UV,add(U,W),add(V,W)]:
                            t.append((add(e,x),i,H*F(-2,z)))
                        cols.append(writefields(fields(t)))
                    yield ('sq',e,i,bi),n,cols
original=quartic.gram
if __name__=='__main__':
    os.environ.setdefault('UNIT','2')
    os.environ.setdefault('MINORS','1')
    os.environ.setdefault('Q','2')
    eng=pool.setup()
    quartic.gram=upper
    v,d,a,b,c=sys.argv[1:]
    eng.fit(int(d),0,float(v),.4,int(a),int(b),int(c))
