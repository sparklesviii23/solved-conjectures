"""Fifth-order probabilities coupled to pooled effects on four distinct labels."""
import spherical,fit,quint,quartic
from fit import *
import os,sys
def extra():
    for k in (4,):
        g=I
        for _ in range(k):g=g*xx
        e=[(1,1,0),(2,1,0),(1,2,0),(1,1,1)]
        yield ('mass4',k),0,[writefields(fields((p,0,g*d) for p,d in zip(e,[9,-1,-1,-7])))]
def setup():
    engine=spherical.setup()
    old=quartic.gram
    def high(D,inc,alpha,m,a,b,c,k=0):
        for e in quint.exponent_set(5):
            if e not in E:E.append(e)
        yield from extra()
        yield from quint.further(D,inc)
        yield from old(D,inc,alpha,m,a,b,c,k)
        level=int(os.getenv("QLEVEL",0))
        for name,color,G,poly,d in quint.q5spec(c,level):
            yield from quint.blocks1(name,color,G,poly,d,alpha,m,inc)
        for e,inds in [((4,0,0),[0,1]),((3,1,0),[0,1,2]),((2,2,0),[0,2]),((2,1,1),[0,1])]:
            for i in inds:yield from quint.capacity("higher",e,i,c,inc)
    quartic.gram=high
    return engine
if __name__=="__main__":
    setup().fit(4,0,float(sys.argv[1]),.4,12,10,6)
