"""Two-dimensional spectrum split for the separate triple/quartet program."""
import spherical, sdp, os, sys, quartic
from moment3 import *
from functools import lru_cache

CAP=F(os.environ.get("CAP",".60"))
assert F(1,2)<=CAP<=1
orig=quartic.gram
@lru_cache(None)
def real(q):
    # The adjoint of the cyclic overlap encoding.
    r=((q>>4)&0x0f0f0f)+((q&0x0f0f0f)<<4)
    return min(r,q)

@lru_cache(None)
def tracepair(k,p,i):
    if k==0:return [(real(p),2)]
    a,b=divmod(k-1,3)
    assert a!=i and b!=i
    return [(real(p+d),w) for d,w in (G[b,a]-G[b,i]*G[i,a]).items()]

def hterm(col):
    z={}
    for (e,r,tag,k,p),c in col.items():
        i=tag-2
        assert r==0 and 0<=i<=2
        for q,w in tracepair(k,p,i):
            key=e,1,i,0,q
            z[key]=z.get(key,0)+w*c
    return z

def split(col):
    return {**col,**{k:-v for k,v in hterm(col).items()}}

def factors(L):
    for k in range(L+1):
        for e in ([ZERO,U,UV] if L else [ZERO]):
            q=one
            for _ in range(k):q=q*xx
            for _ in range(L-k):q=q*(one-xx)
            ctr=writefields(fields((add(e,u),j,I*(q*(1 if j<2 else N-2))) for j,u in enumerate([U,V,W])))
            a={k:w*(CAP-1) for k,w in ctr.items()}
            a.update({k:w*F(1,2) for k,w in hterm(ctr).items()})
            yield ('average',k,e),1,[a]

def new(*args):
    free=[]
    alt=[]
    for key,n,cols in orig(*args):
        if not n:
            free.extend(cols)
            continue
        if free:
            print("free before duplication",len(free),flush=True)
            assert len(free)==290
            for i,z in enumerate(free[:-1]):yield ('hzero',i),0,[hterm(z)]
            for i,z in enumerate(free):yield ('orig',i),0,[z]
            free=[]
        if key[1]=='S':
            yield key,n,[split(x) for x in cols]
            alt.append((('iso',*key),n,[hterm(x) for x in cols]))
        else:
            yield key,n,cols
    yield from spherical.gram()
    yield from alt
    yield from factors(int(os.getenv("RAD",2)))

def setup():
    import pool
    os.environ.setdefault("MINORS","1")
    os.environ.setdefault("UNIT","2")
    eng=pool.setup()
    quartic.gram=new
    return eng
if __name__=="__main__":
    setup().fit(int(os.getenv('D4',4)),0,float(os.getenv("VIS",".79313")),.4,*map(int,sys.argv[1:4] or (10,8,6)))
