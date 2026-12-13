"""Numerical spot check of the homogeneous third-slot substitutions."""
import sys,os,importlib,numpy as np
from pathlib import Path
assert __debug__
os.environ.update(VIS=".79313",S="2.5",LO="2.48",XI=".637415",LOC="6",HS="6",MD="min2",A=".68",B=".72",MIN=".4",MAX=".52")
sys.path.insert(0,str(Path.cwd()))
m=importlib.import_module(sys.argv[1])
rng=np.random.default_rng(515193)
def rays(n):
    v=rng.normal(size=(n,3))+1j*rng.normal(size=(n,3))
    return v/np.linalg.norm(v,axis=1)[:,None]
def at(V):
    G=V.conj()@V.T
    z=[G[i,j] for i,j in m.edges]
    from functools import lru_cache
    @lru_cache(None)
    def term(n):
        return np.prod([q**((n>>(4*k))&15) for k,q in enumerate(z)])
    def val(g):return sum(float(a)*term(n) for n,a in g.items())
    I=np.eye(3,dtype=complex)
    O={(i,j):np.outer(V[i],V[j].conj()) for i in range(3) for j in range(3)}
    def ev(W):return I*val(W.c)+sum(O[i,j]*val(g) for (i,j),g in W.B.items())
    return ev
def audit(d):
    x,y,z=rays(3)
    X,Y,Z=[np.outer(t,t.conj()) for t in (x,y,z)]
    def f(t):return at(np.array([x,y,t]))
    tests=[f(t) for t in np.eye(3)]
    p,q,r=map(f,[x,y,z])
    worst=0;n=0
    for k,g,t in m.blocks(d,False):
        outside=g not in [m.one,1-m.xx]
        for nu in [(0,0),(1,0),(0,1)]:
            if outside and sum(nu):continue
            if not (outside or sum(nu)>0):continue
            items=[z for z in t if m.count(k,z)==nu]
            for i,l in enumerate(items):
                for j,o in enumerate(items[:i+1]):
                    W=m.atom(k,g,l,o)
                    if i!=j:W=W+m.atom(k,g,o,l)
                    for h,T in [(0,p(W)),(1,q(W)),(3,sum(u(W) for u in tests))]:
                        err=np.max(abs(r(m.substitute(W,h))-T))
                        n+=1;worst=max(worst,err)
                        assert err<1.e-10,(k,g,nu,W.B,h,err)
    print(sys.argv[1],"degree",d,"substitutions",n,"max error",worst)
audit(int(sys.argv[2]))
