"""Third-contact centering and single-contact centering with all three local weights."""
from forms import *
import os
N=int(os.getenv("CONTACTS","5"))
assert 4<=N<=9
ZERO=(0,0,0);U=(1,0,0);V=(0,1,0);W=(0,0,1)
UU=(2,0,0);UV=(1,1,0);UVW=(1,1,1);UUV=(2,1,0)
E=[ZERO,U,UU,UV,UUV,UVW]
def add(x,y):return tuple(a+b for a,b in zip(x,y))
@functools.lru_cache(None)
def mapto(e):
    return [(e0,r) for r in perms if (e0:=tuple(e[r.index(j)] for j in base))==tuple(sorted(e,reverse=True))]
def generate(D,inc=1):
    m=list(potentials(D,0))
    zero=list(directs(D,F(0),F(0)))
    du=list(directs(D,F(1,9),F(0)));dv=list(directs(D,F(0),F(1,9)))
    for e in [ZERO,U,V,UV]:
        for (_,t),c,f,g in zip(m,zero,du,dv):
            yield [(add(e,W),0,t),(e,0,c*F(-9,N-2)),(add(e,U),0,(c-f)*F(9,N-2)),(add(e,V),0,(c-g)*F(9,N-2))]
        if inc:
            b=one
            for _ in range(D+2):
                yield [(add(e,W),2,I*b),(e,3,I*(b*F(-9,N-2))),(add(e,U),0,I*(b*F(1,N-2))),(add(e,V),1,I*(b*F(1,N-2)))]
                b=b*(2*xx-1)
    for e in [U,ZERO]:
        for i in [0,3] if inc else [0]:
            yield [(add(e,V),i,I),(e,i,I*F(-9,N-1)),(add(e,U),i,I*F(1,N-1))]
            yield [(add(e,V),i,I*xx),(e,i,I*F(-3,N-1)),(add(e,U),i,I*F(1,N-1))]
        yield [(add(e,V),0,Y),(e,0,I*F(-3,N-1))]
        if inc:
            yield [(add(e,V),1,I),(e,3,I*F(-9,N-1)),(add(e,U),0,I*F(1,N-1))]
    if inc:
        yield [(U,3,I),(ZERO,3,I*(-1))]
        yield [(U,0,I),(ZERO,3,I*(-1))]
    yield [(U,0,I*F(1,6))]
def box():return [blank(),P()]
def parts(T):
    a,b=T
    yield from expand(a)
    for k,v in b.items():yield (5,0,k),v
def fields(terms):
    out={e:box() for e in E}
    for e,i,f in terms:
        for u,r in mapto(e):
            Q=out[u]
            if i==3:
                assert not f.B
                Q[1]=Q[1]+f.c.perm(r)
            else:
                Y=Q[0][1];Y[r[i]]=Y[r[i]]+f.perm(r)
    return out
def writefields(out):
    return {(e,0,*key):v for e,B in out.items() for key,v in parts(B) if v}
def columns(D,inc):
    for k,terms in enumerate(generate(D,inc)):
        yield ('weight',k),0,[writefields(fields(terms))]
