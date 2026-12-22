# (c) 2026 Vlad-Andrei Pomirleanu
"""Common prediction path and the three-direction displacement calculation."""
import numpy as np
from seal import CREDIT,ensure
from schur.runtime import fp
from schur.metrics import energy
from schur.observations import points,seed_id
from v3.geometry import prepare
from v3.operator import fields,compiled
from v3.stream import streamed

def geometry(name,o):
    z=prepare(o,name)
    return z,fields(z) if len(o)<=2048 else None
def forward(name,d,w):
    z,c=d
    if c is None:return streamed(z,w)
    return z.restore(fp(compiled(name,z.n,'pred')(w,c)))

def conservation(name,o,values,weights):
    rng=np.random.default_rng(seed_id(['conservation',o.name]))
    eps=1./128
    d=[];f=[]
    for _ in range(3):
        direction=rng.normal(size=o.x.shape)
        direction/=np.linalg.norm(direction,axis=1)[:,None]
        coords=[fp(o.x+eps*sign*direction) for sign in (-1,1)]
        energies=[]
        for z in coords:
            displaced=points('N2',o.name,z,o.z,o.q)
            sub=geometry(name,displaced)
            energies.append([energy(displaced,forward(name,sub,w)) for w in weights])
            del sub,displaced
        d.append((np.asarray(energies[1])-energies[0])/(2*eps))
        f.append([float(np.sum((coords[1].astype('d')-coords[0])*(x[:,1:].astype('d')/(2*eps)))) for x in values])
    result=[]
    for a,b in zip(np.array(d).T,np.array(f).T):
        value=np.linalg.norm(a+b)/(np.linalg.norm(a)+np.linalg.norm(b)+1.e-15)
        result.append(dict(author=CREDIT,energy=a.tolist(),force=b.tolist(),residual=float(value)))
    return result
