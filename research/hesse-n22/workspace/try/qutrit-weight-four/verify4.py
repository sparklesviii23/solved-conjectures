"""Standard-library verifier of the quartic extension."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parent
sys.path[:0]=[str(ROOT),str(ROOT.parent/'qutrit-three-weights')]
import verify3
from verify3 import *
U4=(2,1,1);U3=(3,0,0);U2V2=(2,2,0);U3V=(3,1,0)
for e in (U4,U3,U3V,U2V2):
    if e not in E:E.append(e)
def generate4(D,inc):
    g=list(generate(D,inc))
    n=9*(D+1)+(2+inc)*(D+2)
    for e in [UU,(0,2,0),UUV,(1,2,0)]:
        for term in g[:n]:
            yield [(add(w,e),t,H) for w,t,H in term]
    for term in g[4*n:4*n+3+3*inc]:
        yield [(add(w,U),t,H) for w,t,H in term]
    yield from g
def more_specs(a,b,c,side):
    full=(0,0,0);ab=(0,0,1);bc=(0,1,1);asym=(0,1,2)
    mono=[ZERO]
    yield ab,[(1,UV)],[ZERO,W],side
    yield bc,[(3,UVW),(-1,U4)],mono,side
    yield ab,[(9,U),(-3,UU),(-3,UV),(1,UUV)],mono,c
    yield bc,[(3,U),(-1,UU)],[ZERO,V,W],c
    yield asym,[(1,UV)],[ZERO,U,V,W],c
    yield asym,[(1,U)],[ZERO,U,V,W],c
    yield asym,[(3,UUV),(-1,U3V)],mono,c
    yield asym,[(3,UU),(-1,U3)],mono,c
    yield ab,[(9,UV),(-3,UUV),(-3,(1,2,0)),(1,U2V2)],mono,c
    yield bc,[(1,UU)],[ZERO,V,W],c
def specs4(data):
    v,alpha,D,inc,a,b,c,k,m=params(data)
    side=data['side']
    assert type(side) is int and side in (6,8,10)
    yield from specs(data)
    for colors,co,poly,d in more_specs(a,b,c,side):
        shifts=[(md,i,j) for md in 'LH' for op,i,j in orbits(colors) if op=='S'] if inc else []
        for mode,i,j in list(orbits(colors))+shifts:
            yield mode,i,j,co,poly,d
    for e,inds in [(UU,[0,1]),(UUV,[0,1,2]),(UVW,[0])]:
        for i in inds+([3] if inc else []):
            yield 'P',i,0,[(1,e)],[ZERO],c
verify3.specs=specs4
verify3.generate=generate4
if __name__=='__main__':check3(load(sys.argv[1]))
