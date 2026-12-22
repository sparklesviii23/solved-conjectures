# (c) 2026 Vlad-Andrei Pomirleanu
"""Common inputs. The prediction function has no reference-coordinate argument."""
from dataclasses import dataclass
from time import perf_counter
import numpy as np
from scipy.spatial import cKDTree
from .runtime import fp,ix,array_id,lib,ptr
from . import guards
from seal import ensure,digest

WIDTH=64
NEAR=16
def seed_id(tag):return int(digest(tag)[:8],16)
@dataclass(frozen=True)
class Input:
    task:str
    name:str
    x:np.ndarray
    z:np.ndarray
    q:np.ndarray
    k:np.ndarray
    chain:np.ndarray
    index:np.ndarray
    def __len__(self):return self.x.shape[0]
    def fields(self):return self.x,self.z,self.q,self.k,self.chain,self.index
    def fingerprint(self):return digest([self.task,self.name,*map(array_id,self.fields())])

def screening(x):
    a=x[:,0]/11.+x[:,1]/17.
    b=x[:,1]/7.-x[:,2]/9.
    u=.025*np.cos(a);v=-.012*np.sin(b)
    return .08+.025*np.sin(a)+.012*np.cos(b),np.column_stack((u/11.,u/17.+v/7.,-v/9.))

def points(task,name,x,z,charges=None):
    ensure(task=='N2' and len(x)==len(z) and np.isfinite(x).all(),'Point fields')
    n=len(x);z=ix(z);x=fp(x)
    if charges is None:
        rng=np.random.default_rng(seed_id(['field',name]))
        q=.36*np.cos(z*1.35)+rng.uniform(-.57,.57,n)
        q-=q.mean()
    else:q=charges
    k=screening(x.astype('d'))[0]
    return Input(task,name,x,z,fp(q),fp(k),np.zeros(n,'i'),np.arange(n,dtype='i'))
