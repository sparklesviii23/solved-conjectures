# (c) 2026 Vlad-Andrei Pomirleanu
"""Two-level interpolation, row order and fixed sparse corrections."""
from dataclasses import dataclass
from time import perf_counter
import numpy as np
from .runtime import fp,ix,lib,ptr,array_id
from .observations import seed_id,pair_task
from . import guards
from seal import ensure,digest

SIZES={8:(4,2,2),16:(8,4,4),32:(16,8,8)}
MODES={'SchurOp-8':(8,'Morton'),'SchurOp-16':(16,'Morton'),'SchurOp-32':(32,'Morton'),
       'Global-16':(16,'global'),'Standard-16':(16,'Morton'),'BF16-16':(16,'Morton'),'Fast-16':(16,'Morton'),
       'Random-8':(8,'random'),'Random-16':(16,'random'),'Random-32':(32,'random')}
def slots(name):
    budget,mode=MODES[name]
    return (12,0,4) if mode=='global' else SIZES[budget]

def morton(x):
    v=np.clip(np.floor((x-x.min(0))*1023./np.maximum(np.ptp(x,axis=0),.001)),0,1023).astype('uint32')
    def split(t):
        t=(t|(t<<16))&0x030000ff
        t=(t|(t<<8))&0x0300f00f
        t=(t|(t<<4))&0x030c30c3
        return (t|(t<<2))&0x09249249
    key=split(v[:,0])|(split(v[:,1])<<1)|(split(v[:,2])<<2)
    return ix(np.argsort(key,kind='stable'))

@dataclass
class Layout:
    n:int
    g:int
    b:int
    s:int
    allocations:list
    def allocate(self,tag,axes,counts,dt):
        ensure(len(axes)==len(counts) and all(t>0 for t in counts),'Axis declaration')
        ensure(axes.count('site')<2,'Two site axes')
        ensure(not any(u==v==self.n for u,v in zip(counts,counts[1:])),'Square spatial allocation')
        size=int(np.prod(counts))*np.dtype(dt).itemsize
        ensure(size<=self.n*1024+8192,'Linear workspace bound')
        self.allocations.append((tag,axes,counts,size))
        return np.zeros(counts,dtype=dt)

@dataclass
class Chart:
    name:str
    a:np.ndarray
    t:np.ndarray
    low:np.ndarray|None
    inverse:np.ndarray
    pivots:np.ndarray
    trace:tuple
    scratch:int
    layout:Layout
    seconds:float
    def stamp(self):
        return digest([array_id(y) for y in (self.a,self.t,self.low,self.inverse,self.pivots) if y is not None])
    def pair_signal(self,i,j):
        ensure(self.low is not None,'Pair factors')
        g,b,_=slots(self.name)
        u=self.low[i,:g+b]*self.low[j,:g+b]
        if b:u[:,g:]*=(self.inverse[i]//64==self.inverse[j]//64)[:,None]
        return fp(u.sum(1))
def build(batch,name,query=None,keep=False):
    begin=perf_counter();o=batch.obs;n=len(batch)
    g,b,s=slots(name);plan=Layout(n,g,b,s,[])
    ensure(n>=16 and g<=16 and b<=8 and s<=8,'Schur extent')
    guards.reserve(1600*n+65536)
    order=(ix(np.random.default_rng(seed_id([o.name,'random'])).permutation(n)) if MODES[name][1]=='random' else morton(o.x))
    inv=np.empty(n,'i');inv[order]=np.arange(n,dtype='i')
    # One physical padding row also separates feature extents from square spatial views.
    h=n+1 if n in (25,64) else n
    a=plan.allocate('first',('site','channel'),(h,64),'f')
    t=plan.allocate('triangle',('site','channel'),(h,64),'f')
    z=plan.allocate('coefficients',('site','basis'),(h,25),'f') if keep or pair_task(o.task) else None
    piv=plan.allocate('pivot_index',('basis',),(g+b*((n+63)//64),),'i')
    stats=np.empty(4,'d')
    if query is None:count=0;check=None
    else:
        query=ix(query);count=len(query)
        ensure(query.shape==(count,2) and count<=min(n*64,4096),'Bounded reference queries')
        check=plan.allocate('observed',('query','value'),(count,2),'f')
    code=lib().factor(n,g,b,s,*[ptr(v) for v in (batch.f,o.x,batch.near,order,inv,a,t,z,piv,stats)],count,ptr(query),ptr(check))
    ensure(code==0 and 0<=stats[2]<=stats[1]+1.e-4<=stats[0]+2.e-4,'Schur factorization')
    ensure(0<stats[3] <= (n*480+8192),'Native linear bound')
    chart=Chart(name,a,t,z,inv,piv,tuple(float(v/stats[0]) for v in stats[:3]),int(stats[3]),plan,perf_counter()-begin)
    return (chart,check) if count else chart
