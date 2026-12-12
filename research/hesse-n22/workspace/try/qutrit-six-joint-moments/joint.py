"""Condition on B and J, keeping the global cost mean as a separate scalar channel."""
import spherical,fit,pool,sdp,solver,quartic,moment3
from moment3 import *
import os,sys
def generate6(d,inc=1):
    g=list(generate(d,inc))
    if inc:
        for i in [-2,-3]:
            assert g[i][-1][0:2]==(ZERO,3)
            g[i][-1]=(ZERO,3,I*F(-9,N))
    yield from g
def variance(D,h,t):
    vv=add(V,V);ww=add(W,W)
    for e in [ZERO,U,V,UV]:
        r=one
        for ell in range(D+2):
            for i,M in [(0,I*r),(0,Y*r),(3,I*r)]:
                if h:yield [(add(e,ww),i,M),(e,i,M*(-9*h/(N-2))),(add(e,UU),i,M*F(1,N-2)),(add(e,vv),i,M*F(1,N-2))]
            if t:
                yield [(add(e,ww),2,I*r),(e,3,I*(r*(-9*t/(N-2)))),(add(e,UU),0,I*(r*F(1,N-2))),(add(e,vv),1,I*(r*F(1,N-2)))]
            r=r*(2*xx-1)
def upper(D,inc,alpha,m,a,b,c,k=0):
    h=F(os.getenv('H','1.8'));t=F(os.getenv('J','1.8'))
    for j,f in enumerate(variance(D,h,t)):yield ('moment',j),0,[writefields(fields(f))]
    yield from original(D,inc,alpha,m,a,b,c,k)
    if os.getenv('ANG'):yield from spherical.gram()
original=quartic.gram
if __name__=='__main__':
    os.environ.setdefault('UNIT','2')
    os.environ.setdefault('MINORS','1')
    os.environ.setdefault('Q','2')
    moment3.generate=quartic.generate=fit.extra.generate=generate6
    eng=pool.setup()
    quartic.gram=upper
    v,d,a,b,c=sys.argv[1:]
    eng.fit(int(d),1,float(v),float(os.getenv('M','.4')),int(a),int(b),int(c))
