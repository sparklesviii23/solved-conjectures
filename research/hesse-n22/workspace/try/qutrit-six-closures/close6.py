"""Positive scalar localizers, residual moments and low-degree block completion on six contacts."""
import os,sys,functools
import spherical,fit,pool,sdp,solver,quartic,moment3
from moment3 import *
import get
def orient():
    # Physical nonnegative polynomials on triples.
    y=G[1,2]*G[2,1]
    z=G[0,2]*G[2,0]
    yield one
    yield det
    yield 1-det
    for x in (xx,y,z):
        yield x
        yield 1-x
        yield 1-x-det
    for a,b in [(xx,y),(y,z),(z,xx)]:
        yield (1-a)*(1-b)-det
def completed(d):
    lev=int(os.getenv("LEVEL",1))
    seen=set()
    for k,gn,g,it in SB.blocks(d):
        if k not in ('nrm','vec','sca'):continue
        if gn!='1' and lev<2:continue
        it=[t for t in it if sum(abs(i) for i in SB.charge(t[-1]))<=2]
        if len(it)==0:continue
        if len(it)==1 and (gn!='1' or sum(it[0][-1])>1):continue
        if k=='sca' and len(it)==1:continue
        key=k,gn,tuple(it)
        if key in seen:continue
        seen.add(key)
        yield k,realpoly(g),it
def table(d,scalar):
    if scalar:return old_blocks(d,scalar)
    unique={}
    if os.getenv("ONLY","")!='1':
        for k,g,it in old_blocks(d,False):
            unique[(k,tuple(g.items()),tuple(it))]=k,g,it
    if os.getenv('LEVEL'):
        for k,g,it in completed(d):
            unique[(k,tuple(g.items()),tuple(it))]=k,g,it
    return list(unique.values())
def loc(d,inc,al,m,a,b,c,k=0):
    yield from original(d,inc,al,m,a,b,c,k)
    if os.getenv("NOLOC"):return
    modes=os.getenv("BLOCKS","S")
    for e in list(E):
        if sum(e)>int(os.getenv("POWER",4)):continue
        dos=['S','B','T','R'] if not sum(e) else modes
        for md,i,j in orbits(e):
            if md not in dos:continue
            for z,g in enumerate(orient()):
                yield ('det',e,md,i,j,z),1,[sdp.scatter(I*g,e,md,i,j,al,m,inc)]
original=quartic.gram
old_blocks=sdp.wt.blocks
if __name__=="__main__":
    import algebra
    algebra.blocks=sdp.wt.blocks=functools.lru_cache(None)(table)
    quartic.gram=loc
    get.run()
