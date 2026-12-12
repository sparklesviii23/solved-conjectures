"""Quartic weight multipliers and higher-degree conditional moments."""
from wide import *
import sdp,moment3,itertools
U4=add(U,UVW);U3=add(U,UU);U2V2=add(UV,UV);U3V=add(UU,UV)
def morecols(D,inc,kind):
    g=list(generate(D,inc))
    n=9*(D+1)+(2+inc)*(D+2)
    if kind>=2:
        for i,e in enumerate([UU,add(V,V),UUV,add(V,UV)]):
            for j,terms in enumerate(g[:n]):
                l=[(add(w,e),t,H) for w,t,H in terms]
                yield ('extra',i,j),0,[writefields(fields(l))]
        for j,terms in enumerate(g[4*n:4*n+(3+3*inc)]):
            yield ('row2',j),0,[writefields(fields([(add(w,U),t,H) for w,t,H in terms]))]
def newblocks(a,b,c,alpha,m,inc,kind):
    full=(0,0,0);ab=(0,0,1);bc=(0,1,1);asym=(0,1,2)
    one=[ZERO]
    def g(name,h,G,poly,d,types='TBSRLH'):
        yield from blocks1(name,h,G,poly,d,alpha,m,inc,types)
    n=int(os.getenv("SIDE",c))
    yield from g("uvw2",ab,[(1,UV)],[ZERO,W],n)
    yield from g("uvwr",bc,[(3,UVW),(-1,U4)],one,n)
    yield from g("uvw3",ab,[(9,U),(-3,UU),(-3,UV),(1,UUV)],one,c)
    yield from g("d",bc,[(3,U),(-1,UU)],[ZERO,V,W] if kind>=2 else [ZERO],c)
    if kind>=2:
        yield from g("xy3",asym,[(1,UV)],[ZERO,U,V,W],c)
        yield from g("x3",asym,[(1,U)],[ZERO,U,V,W],c)
        yield from g("x3y",asym,[(3,UUV),(-1,U3V)],one,c)
        yield from g("x2y",asym,[(3,UU),(-1,U3)],one,c)
        yield from g("xxyy",ab,[(9,UV),(-3,UUV),(-3,add(UV,V)),(1,U2V2)],one,c)
        yield from g("xx",bc,[(1,UU)],[ZERO,V,W],c)
        for e,inds in [(UU,[0,1]),(UUV,[0,1,2]),(UVW,[0])]:
            for i in inds+([3] if inc else []):yield from capacity("higher",e,i,c,inc)
def gram(D,inc,alpha,m,a,b,c,k=0):
    q=int(os.getenv("Q",1))
    if U4 not in E:E.append(U4)
    if q>=2:
        for t in (U3,U3V,U2V2):
            if t not in E:E.append(t)
    yield from morecols(D,inc,q)
    yield from original(D,inc,alpha,m,a,b,c,k)
    yield from newblocks(a,b,c,alpha,m,inc,q)
original=sdp.gram
sdp.gram=gram
if __name__=='__main__':run(*map(int,sys.argv[1:3]),*map(float,sys.argv[3:5]),*map(int,sys.argv[5:]))
