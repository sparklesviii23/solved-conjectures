"""Centering with cubic and quartic probability factors."""
from quartic import *
import quartic,sdp
os.environ['Q']='2'
def exponent_set(n):
    return [(x,y,z) for x in range(n+1) for y in range(x+1) for z in range(y+1) if x+y+z<=n]
def further(D,inc):
    g=list(generate(D,inc));n=9*(D+1)+(2+inc)*(D+2)
    for e in [(3,0,0),(0,3,0),(3,1,0),(1,3,0),(2,2,0),(4,0,0),(0,4,0)]:
        for j,terms in enumerate(g[:n]):
            yield ('higher',e,j),0,[writefields(fields((add(w,e),t,H) for w,t,H in terms))]
    for j,terms in enumerate(g[4*n:4*n+(3+3*inc)]):
        for e in [UU,U3]:
            yield ('row',j,e),0,[writefields(fields((add(w,e),t,H) for w,t,H in terms))]
def q5spec(c,level):
    full=(0,0,0);ab=(0,0,1);bc=(0,1,1);asym=(0,1,2)
    m=[ZERO,U,V,W]
    yield 'uvw',full,[(1,UVW)],m,c
    yield 'uv3',ab,[(3,UV),(-1,UVW)],m,c
    yield 'uvw3',asym,[(3,UV),(-1,UUV)],m,c
    yield 'uuv',asym,[(1,UUV)],m,c
    yield 'uuu',bc,[(1,U3)],m,c
    yield 'u4',bc,[(3,U3),(-1,(4,0,0))],[ZERO],c
    yield 'u5',bc,[(3,(4,0,0)),(-1,(5,0,0))],[ZERO],c
    yield 'tail1',asym,[(3,(3,1,0)),(-1,(4,1,0))],[ZERO],c
    yield 'tail2',asym,[(3,(3,1,0)),(-1,(3,2,0))],[ZERO],c
    yield 'tail3',bc,[(3,(2,1,1)),(-1,(3,1,1))],[ZERO],c
    yield 'tail4',ab,[(3,(2,2,0)),(-1,(2,2,1))],[ZERO],c
    if level>=1:
        yield 'linked1',bc,[(1,U)],m+[UU,add(V,W)],c
        yield 'linked2',bc,[(1,U)],m+[UV,add(U,W)],c
        yield 'linked3',bc,[(3,ZERO),(-1,U)],m+[UV,add(U,W)],c
        yield 'linked4',bc,[(3,ZERO),(-1,U)],m+[UU,add(V,W)],c
    if level>=2:
        yield 'linked5',bc,[(1,U)],m+[add(V,V),add(W,W)],c
        yield 'linked6',bc,[(3,ZERO),(-1,U)],m+[add(V,V),add(W,W)],c
        yield 'linked7',bc,[(3,UU),(-1,U3)],m,c
        yield 'linked8',bc,[(9,U),(-3,add(U,V)),(-3,add(U,W)),(1,UVW)],m,c
def grams(D,inc,alpha,m,a,b,c,k=0):
    for e in exponent_set(5):
        if e not in E:E.append(e)
    yield from further(D,inc)
    yield from quartic.gram(D,inc,alpha,m,a,b,c,k)
    level=int(os.getenv("LEVEL",1))
    for name,color,G,poly,d in q5spec(c,level):yield from blocks1(name,color,G,poly,d,alpha,m,inc)
    for e,inds in [((4,0,0),[0,1]),((3,1,0),[0,1,2]),((2,2,0),[0,2]),((2,1,1),[0,1])]:
        for i in inds+([3] if inc else []):yield from capacity("higher",e,i,c,inc)
sdp.gram=grams
if __name__=='__main__':run(*map(int,sys.argv[1:3]),*map(float,sys.argv[3:5]),*map(int,sys.argv[5:]))
