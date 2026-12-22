# (c) 2026 Vlad-Andrei Pomirleanu
"""Only new synthetic observations are eligible for the binary64 diagnostic."""
from pathlib import Path
import subprocess,ctypes as ct,os,math
from functools import lru_cache
import numpy as np
from scipy.spatial import cKDTree
from schur.datasets import points,atom_input
from schur.observations import screening
from schur.runtime import ptr,fp
from schur import guards
from seal import ROOT,BENCH,CREDIT,ensure,pinned,sha
from limits import space

def surface():
    rng=np.random.default_rng(35857)
    u,v=np.indices((64,32)).reshape(2,-1)
    a=.132*u+.008*rng.normal(size=len(u))
    b=.128*v+.008*rng.normal(size=len(v))
    a[0]=a[1]+.045;b[0]=b[1]
    c=.17*np.sin(.8*a)*np.cos(.9*b)+.002*rng.normal(size=len(u))
    x=np.stack([a,b,c],axis=1)
    return points('N2','surface2048',x,rng.choice([6,8,14],size=len(u)))
def crystal():
    return atom_input('N2','silica',32768)
def spacing(o):
    r=cKDTree(o.x).query(o.x,17)[0][:,1:]
    return dict(author=CREDIT,minimum=float(r[:,0].min()),maximum=float(r[:,0].max()),median=float(np.median(r[:,0])),
                nearest_below=float(np.mean(r[:,0]<.4)),edges_below=float(np.mean(r<.4)))
@lru_cache(None)
def law():
    src=BENCH/'native/reference.cpp'
    key=pinned(src)
    path=ROOT/'.work'/('binary64-'+key[:16]+'.dylib')
    if not path.exists():
        space(8000000)
        subprocess.run(['clang++','-O3','-mcpu=apple-m4','-fno-math-errno','-ffp-contract=off',
             '-std=c++20','-framework','Accelerate','-dynamiclib',str(src),'-o',str(path)],check=True)
    return ct.CDLL(str(path)).green_labels
def truth(o):
    ensure((o.name,len(o)) in {('surface2048',2048),('silica_32768_0',32768)},'External targets excluded')
    ensure(not (BENCH/'results/targets/N2'/(o.name+'.npz')).exists(),'Existing target')
    x,q,k=[np.ascontiguousarray(t,'d') for t in (o.x,o.q,o.k)]
    dk=np.ascontiguousarray(screening(x)[1],'d')
    target=np.empty((len(x),4),'d')
    ensure(law()(len(x),*map(ptr,(x,q,k,dk,target)),8)==0 and np.isfinite(target).all(),'Binary64 witness')
    return target
