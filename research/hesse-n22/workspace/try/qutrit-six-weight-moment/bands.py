"""Localize on an interval for B=(sum of squared weights)/9."""
import spherical,fit,pool,sdp,solver,quartic
from moment3 import *
import os,sys
def endpoints():
    return F(os.getenv('LO','9/4')),F(os.getenv('HI','3'))
def factors(d):
    # The two unnormalized slack functions are averaged over k outside i,j.
    lo,hi=endpoints()
    for sign,h in [(1,lo),(-1,hi)]:
        if sign==-1 and hi>=3 and not os.getenv('BOTH'):continue
        if sign==1 and lo<=F(9,N) and not os.getenv('BOTH'):continue
        for e in [ZERO,U,V,UV]:
            for a in range(d+1):
                for mode in ('s','y','n'):
                    b=d-a
                    if mode!='s' and b==0:continue
                    yield sign,h,e,a,b-int(mode!='s'),mode
def scalar(Fa):
    sign,h,e,a,b,md=Fa
    g=one
    for _ in range(a):g=g*xx
    for _ in range(b):g=g*(one-xx)
    op=I if md=='s' else Y if md=='y' else I*(one-xx)-Y
    f=op*(g*sign)
    return [(e,0,f*(-9*h)),(add(e,UU),0,f),(add(e,add(V,V)),0,f),(add(e,add(W,W)),0,f*(N-2))]
def residuals():
    lo,hi=endpoints()
    z=N-3
    if hi<3 and not os.getenv('NOJ'):
        p=[(ZERO,9*hi-F(81,z))]
        for t in (U,V,W):p.extend([(t,F(18,z)),(add(t,t),F(-z-1,z))])
        for t in (UV,add(U,W),add(V,W)):p.append((t,F(-2,z)))
        yield 'J',p
    if lo>F(9,N) and os.getenv('UPPER'):
        p=[(ZERO,27-9*lo)]
        for t in (U,V,W):p.extend([(t,-3),(add(t,t),1)])
        yield 'M',p
def more(alpha,c):
    for desc in factors(int(os.getenv('RAD','4'))):
        yield (desc,),1,[writefields(fields(scalar(desc)))]
    for md,p in residuals():
        for e,inds in [(ZERO,[0]),(U,[0,1]),(UV,[0,2])]:
            for i in inds:
                for bi,n,ops in sdp.wt.raw(6,True):
                    cols=[]
                    for H in ops:
                        cols.append(writefields(fields([(add(e,x),i,H*f) for x,f in p])))
                    yield (md,e,i,bi),n,cols
original=quartic.gram
def gram(D,inc,alpha,m,a,b,c,k=0):
    yield from original(D,inc,alpha,m,a,b,c,k)
    if os.getenv('ANG'):yield from spherical.gram()
    yield from more(alpha,c)
def init():
    os.environ.setdefault('UNIT','2')
    os.environ.setdefault('MINORS','1')
    os.environ.setdefault('Q','2')
    quartic.gram=gram
    return pool.setup()
if __name__=='__main__':
    v,d,a,b,c=sys.argv[1:]
    init().fit(int(d),0,float(v),.4,int(a),int(b),int(c))
