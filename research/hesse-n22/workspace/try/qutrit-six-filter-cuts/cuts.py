"""Compress two filter inequalities into conditional cost tests on six slots."""
import window
from window import *
from quartic import U4,U3,U3V,U2V2
env=os.getenv
base=quartic.gram
l,h=F(env('LEFT','.3885')),F(env('RIGHT','3'))
r=F('.3868')
w=F('.796')
val=F(env('VIS','.79313'))
def drop(e,j,f):
    # e holds a multiplier outside the cost test, X is omitted.
    # (1+sqrt(1-u/3))^2 >= 4-u. Multiply the loss slack by (u/3)^2.
    v=[U,V,W][j]
    angle=G[0,j]*G[j,0]
    g=(w-val)/(3*w)
    c=add(e,v)
    yield add(c,UU),j,X*(f*angle*F(1,9))
    yield c,j,I*(f*(-4*g))
    yield add(c,U),j,I*(f*g*(7-4*angle)*F(1,3))
    yield add(c,UU),j,I*(f*g*(angle-1)*F(1,3))
def filters(rad):
    for k in range(rad+1):
        p=one
        for _ in range(k):p=p*xx
        for _ in range(rad-k):p=p*(1-xx)
        for e in [ZERO,U,V]:
            def dropall():
                yield from drop(e,1,p)
                yield from drop(e,2,p*(N-2))
            yield ('drop',k,e),1,[writefields(fields(dropall()))]
def multiplier():
    # r-limit on the norm of the omitted pair
    yield [(U,one),(V,one),(ZERO,one*(-3*r))]
    # ab x >= (r-a)(r-b)-c((a+b)/2-l/3)^2 with c=((1-r)/(1-l/3))^2
    c=((1-r)/(1-l/3))**2
    yield [(ZERO,one*(c*l*l/9-r*r)),(U,one*(r/3-c*l/9)),(V,one*(r/3-c*l/9)),
           (UV,(xx-1+c/2)*F(1,9)),(UU,one*(c/36)),(add(V,V),one*(c/36))]
    # complementary two-ray Gram minor
    yield [(ZERO,one),(U,one*F(-1,3)),(V,one*F(-1,3)),(UV,(1-xx)*F(1,9))]
def newblocks(alpha,d):
    for q,pol in enumerate(multiplier()):
        for mode,i,j in orbits((0,0,1)):
            for bi,n,ops in sdp.wt.raw(d,mode=='R'):
                cols=[]
                for A in ops:
                    col={}
                    for y,f in pol:
                        for k,z in sdp.scatter(A*f,y,mode,i,j,alpha,None,0).items():
                            col[k]=col.get(k,0)+z
                    cols.append(col)
                yield ('pairfilter',q,mode,i,j,bi),n,cols
def three(alpha,d):
    y=G[0,2]*G[2,0]
    z=G[1,2]*G[2,1]
    eps=(1-val)/3
    assert eps<=F(2,11)
    pol=xx+y+z-4*eps*(1-eps)
    for e,axes in [(ZERO,(0,0,0)),(U,(0,1,1)),(UV,(0,0,1)),(UVW,(0,0,0))]:
        for mode,i,j in orbits(axes):
            for bi,n,ops in sdp.wt.raw(d,mode=='R'):
                yield ('subset',mode,i,j,e,bi),n,[sdp.scatter(A*pol,e,mode,i,j,alpha,None,0) for A in ops]
def moments(deg):
    # Known necessary B <= 2.25 and J <= 1.65
    B=F(env("BM","2.25"));J=F(env("JM","1.65"))
    for j in range(deg+1):
        f=one
        for _ in range(j):f=f*xx
        for _ in range(deg-j):f=f*(1-xx)
        for e in [ZERO,U,V,UV]:
            c=[];b=[(e,0,I*(f*9*B))]
            for i,t in enumerate([U,V,W]):
                x=f*(N-2 if i==2 else 1)
                c.extend([(add(e,t),i,I*(x*J)),(add(e,add(t,t)),i,I*(-x))])
                b.append((add(e,add(t,t)),0,I*(-x)))
            yield ('B',j,e),1,[writefields(fields(b))]
            yield ('J',j,e),1,[writefields(fields(c))]
def wrapped(D,inc,alpha,m,a,b,c,k=0):
    yield from base(D,inc,alpha,m,a,b,c,k)
    if env('BOX'):
        for i,(p,c0) in enumerate(window.spec()):
            yield from sdp.blocks1(('box',i),c0,window.terms(p,l,h),[ZERO],int(env('BOX')),alpha,None,0)
    if env('EXTRA'):yield from newblocks(alpha,int(env('EXTRA')))
    if env('TRIO'):yield from three(alpha,int(env('TRIO')))
    yield from filters(int(env('FILT','3')))
    yield from moments(int(env('MOM','3')))
    if env('ANG'):yield from spherical.gram()
def launch():
    assert N==6 and val<=F('.79313') and l>=F('.3885') and h<=3
    for e in (U4,U3,U3V,U2V2):
        if e not in E:E.append(e)
    os.environ.setdefault('UNIT','2')
    os.environ.setdefault('MINORS','1')
    os.environ.setdefault('Q','2')
    quartic.gram=wrapped
    return pool.setup()
if __name__=='__main__':
    d,a,b,c=map(int,sys.argv[1:])
    launch().fit(d,0,float(val),.4,a,b,c)
