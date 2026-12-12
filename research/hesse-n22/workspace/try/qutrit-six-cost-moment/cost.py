"""Condition on nonlinear moments of the trace-weighted label distribution."""
import spherical,fit,pool,sdp,solver,quartic
from moment3 import *
import os,sys
def factors(d):
    # J=sum u^2 s/sum u s, D=sum s/sum u s.
    for sign,key,bound in ((1,'LO','0'),(-1,'HI','3'),(1,'DL','0'),(-1,'DH','0')):
        q=os.getenv(key,bound)
        if q==bound:continue
        for e in [ZERO,U,V,UV]:
            for a in range(d+1):
                yield sign,F(q),e,a,d-a,int(key[0]=='D')
def ops(desc):
    sign,h,e,a,b,k=desc
    g=one
    for _ in range(a):g=g*xx
    for _ in range(b):g=g*(one-xx)
    if os.getenv('FIX'):g=one
    if os.getenv('FIX'):
        for _ in range(a):g=g*(2*xx-1)
    for j,f in enumerate((U,V,W)):
        H=I*(g*(sign*(N-2 if j==2 else 1)))
        yield (e if k else add(e,add(f,f))),j,H
        yield add(e,f),j,H*(-h)
def gram(D,inc,alpha,m,a,b,c,k=0):
    desc=list(factors(int(os.getenv('RAD','4'))))
    if os.getenv('FIX'):
        for j,g in enumerate(desc):yield ('fc',j),0,[writefields(fields(ops(g)))]
    yield from original(D,inc,alpha,m,a,b,c,k)
    if os.getenv('ANG'):yield from spherical.gram()
    if not os.getenv('FIX'):
        for j,g in enumerate(desc):yield ('sl',j),1,[writefields(fields(ops(g)))]
original=quartic.gram
def init():
    os.environ.setdefault('UNIT','2')
    os.environ.setdefault('MINORS','1')
    os.environ.setdefault('Q','2')
    quartic.gram=gram
    return pool.setup()
if __name__=='__main__':
    v,d,a,b,c=sys.argv[1:]
    init().fit(int(d),0,float(v),.4,int(a),int(b),int(c))
