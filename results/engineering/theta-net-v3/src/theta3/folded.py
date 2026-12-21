# (c) 2026 Vlad-Andrei Pomirleanu
"""A graph-conditioned section on sixteen compact slots. No row history escapes an arena."""
import ctypes as ct
from functools import lru_cache
import math
from pathlib import Path
import numpy as np
from omega import guards
from omega.ops import rms
from .lattice import conditioning,hadamard
from .isometry import monarch,condition
from .training import flat

TERM=10048
SEED=0x9324ae013
NATIVE=Path(__file__).resolve().parents[2]/"native"

@lru_cache(None)
def metal():
    lib=ct.CDLL(str(NATIVE/"sweep.dylib"))
    p,i,u=ct.c_void_p,ct.c_int,ct.c_uint64
    for func,args,res in [
        ("open",[i]*6,p),("close",[p],None),("prepare",[p,u,p,p,p],i),
        ("apply",[p,p,p,p,p,p,i,p],i),("error",[],ct.c_char_p),("cost",[],u),
        ("lift",[p],i),("dump",[p,i,p,p,p,p],i),("descriptor",[p,p],i),("observations",[p,p,p],i),("basis",[p,p,p],i)]:
        f=getattr(lib,"section_"+func)
        f.argtypes=args
        f.restype=res
    guards.native_counter(lib.section_cost)
    return lib

def relative(a,b):
    a,b=np.array(a,dtype='d'),np.array(b,dtype='d')
    return float(np.linalg.norm(a-b)/max(1.e-30,np.linalg.norm(b)))

def transport(o,w,f,v):
    """Compile the two conditional transports on the measured 64-row cross.

    Every term has an ordinary reverse derivative. The constant section is
    shared across tiles, so its adjoint is applied once to the summed cotangent.
    """
    xp=o.xp
    h=o.array(hadamard()/8)
    node=xp.tanh(f@w["node"])
    node=rms(o,node+xp.tanh(node@w["residual"]))
    ends=node@w["ends"]
    links=o.cat((f[:,:24],f[:,28:44]))
    reverse=xp.flip(ends[:,64:],[0]) if o.is_torch else ends[::-1,64:]
    x=xp.tanh(links@w["input"]+ends[:,:64]+reverse)
    drives=[]
    for t in (0,1):
        bank=monarch(o,x,w,t)
        z=rms(o,x)
        z=z+.38*bank+.12*bank*z
        u=z@w[f"attend{t}"]
        left,right=xp.tanh(u[:,:16]),xp.tanh(u[:,16:32])
        q,k,val=u[:,32:96],u[:,96:160],u[:,160:]
        # Exact fixed-size contractions of the queried sections.
        cross=o.softmax((q@k.T)*.125,-1)@val
        tri=xp.tanh(left*(right.T@left).mean(0))
        bias=xp.tanh(z@w[f"mix{t}"]+o.cat((tri,cross))@w[f"context{t}"])
        a,b=x[:,:32],x[:,32:]
        for j in (2*t,2*t+1):
            u,vv=w[f"a{j}"],w[f"w{j}"]
            kick=xp.tanh(.5*a+bias@u+w[f"b{j}"])
            b=b+.45*kick
            drift=(xp.tanh(b@vv+w[f"c{j}"])@vv.T)*.0625
            a=a-drift
            for y in (kick,drift):
                drives.append((y[:,:16]+y[:,16:]).mean(0)*.25)
        x=o.cat((a,b))
        if not t:x=x+f[:,24:28]@w["inject"]
    shared=h@x
    data=.5*(w["input"][:,:32]+w["input"][:,32:])
    inj=.5*(w["inject"][:,:32]+w["inject"][:,32:])
    panel=o.cat((data[:24],inj,data[24:],.25*(w["context0"][:4]+w["context1"][:4])),0)
    panel=panel+.035*(shared[:48,:32]+shared[:48,32:])
    m,c=condition(o,w,v)
    a=xp.tanh(o.cat((node,x))@w["shape_in"])
    shape=(a+xp.tanh(a@w["shape_mid"]))@w["shape_out"]
    endpoint=w["metric_out"]@h[:8,:3]+.12*((h@shape)@h[:16,3:6])
    values=(panel,o.cat(drives,0),m+.021*shared,c+.019*shared.T,endpoint)
    return o.cat([v.reshape(-1) for v in values],0)

def supervision(n):
    if n>1048576: raise ValueError("Training range")
    z=np.empty((n,3),"f")
    for start in range(0,n,4096):
        sl=slice(start,min(n,start+4096))
        h=np.arange(sl.start,sl.stop,dtype=float)
        z[sl]=np.column_stack((5*np.sin(.29*h),6*np.cos(.17*h),10*np.sin(.043*h)))
    return z

class Section:
    def __init__(self,n,tile=4096,train=True,rank=64,reference=False,ribbon=False):
        if not (256<=n<=10485760 and 64<=tile<=4096 and tile%64==0):
            raise ValueError("Chart bounds")
        if reference and n>8255: raise ValueError("No large materialized reference")
        if rank not in (16,64) or (train and (rank!=64 or n>1048576)) or (n>1048576 and rank!=16):
            raise ValueError("Precision envelope")
        self.lib=metal()
        self.n,self.tile,self.train,self.rank,self.reference=n,tile,train,rank,reference
        self.tiles=(n+tile-1)//tile
        guards.reserve(n*(912 if rank==64 else 434)+tile*10000+2**24)
        self.ptr=self.lib.section_open(n,rank,tile,train,reference,ribbon)
        if not self.ptr:self.fail()
        self.ane=False
        self.f=np.empty((64,48),'f')
        self.stats=np.zeros(18,'d')
        self.out=np.empty((n,3),'f')
        self.bar=np.empty(TERM,'f')
        self.value=np.empty(1,'d')
        self.goal=supervision(n) if train else None
        self.current=None
    def fail(self):
        raise RuntimeError(self.lib.section_error().decode())
    def __enter__(self):return self
    def __exit__(self,*args):self.close()
    def close(self):
        if self.ptr:
            self.lib.section_close(self.ptr)
            self.ptr=None
    def pointwise(self):
        if self.train or self.reference or self.tile!=4096:raise ValueError("Inference only")
        if self.lib.section_lift(self.ptr):self.fail()
        self.ane=True
    def prepare(self,seed=SEED,word=None):
        params=[None,None,None]
        if word is not None:
            x,s,m=[np.ascontiguousarray(v,dtype=t) for v,t in zip(word,("f","u1","i"),strict=True)]
            if (x.shape!=(self.n,3) or s.shape!=(self.n,) or m.shape!=(self.n,) or
                s.max()>3 or m.min() < -1 or m.max()>=self.n or not np.isfinite(x).all()):
                raise ValueError("Word fields")
            params=[v.ctypes.data for v in (x,s,m)]
        if self.lib.section_prepare(self.ptr,seed,*params):self.fail()
        if self.lib.section_descriptor(self.ptr,self.f.ctypes.data):self.fail()
        self.v=conditioning(self.f,None)
        self.current=None
        return self
    def execute(self,w,ane=False):
        a=np.ascontiguousarray(w,"f")
        if a.shape!=(TERM,) or not np.isfinite(a).all():raise ValueError("Conditional coefficients")
        if ane and not self.ane:raise ValueError("Inference configuration")
        from .isometry import bf_distance
        import mlx.core as mx
        # The auxiliary 8 by 8 Gram tiles do not enter the coordinate derivative.
        z=mx.array(self.f.reshape(48,8,8))
        wide=float(mx.max(bf_distance(z)).item())
        if not math.isfinite(wide) or wide<0:raise ArithmeticError("Auxiliary BF16 distance")
        if self.lib.section_apply(self.ptr,a.ctypes.data,None if self.goal is None else self.goal.ctypes.data,
                  self.out.ctypes.data,self.bar.ctypes.data,self.value.ctypes.data,int(ane),self.stats.ctypes.data):
            self.fail()
        if not np.isfinite(self.out).all():raise ArithmeticError("Coordinate range")
        if self.train and not (np.isfinite(self.bar).all() and np.isfinite(self.value[0])):
            raise ArithmeticError("Adjoint range")
        keys="seconds gpu_seconds cpu_seconds concurrent_seconds lift_seconds lift_overlap_seconds prep_seconds device_bytes allocated_bytes arena_bytes tile_visits preferred_neural tile_allocations planned_bytes triple_overlap_seconds spectral_samples relative_trace_tail negative_spectral_part".split()
        self.report=dict(zip(keys,map(float,self.stats),strict=True),bf16_distance_max=wide)
        if self.report["tile_allocations"] or self.report["tile_visits"]!=2*self.tiles:
            raise ArithmeticError("Arena lifetime")
        guards.charge()
        return self.out
    def weights(self,o,w):
        return transport(o,w,o.array(self.f),o.array(self.v))
    def forward(self,solver,ane=False):
        o=solver.o
        wt=self.weights(o,solver.unravel(solver.w))
        o.sync(wt)
        return self.execute(o.numpy(wt),ane)
    def gradients(self,solver):
        if not self.train:raise ValueError("Inference section")
        o=solver.o
        xp=o.xp
        arg=solver.w
        def cond(phi):return self.weights(o,solver.unravel(phi))
        wt=cond(arg)
        o.sync(wt)
        self.execute(o.numpy(wt))
        if o.is_torch:
            vec=arg.detach().requires_grad_(True)
            g=xp.autograd.grad(cond(vec),vec,o.array(self.bar.copy()))[0]
        else:
            g=xp.vjp(cond,[arg],[o.array(self.bar)])[1][0]
        o.sync(g)
        return g
    def update(self,solver,lr=.0001):
        g=self.gradients(solver)
        return solver.optimize(g,solver.o.array(float(self.value[0])),lr,None,"A")
    def slab(self,t):
        if not self.reference or not 0<=t<self.tiles:raise ValueError("Reference extent")
        n=min(self.tile,self.n-self.tile*t)
        arrays=(np.empty((n,16,46),'f'),np.empty((n,64),'u1'),
                np.empty((n,4,self.rank),'b'),np.empty(24,'i'))
        if self.lib.section_dump(self.ptr,t,*(a.ctypes.data for a in arrays)):self.fail()
        return arrays
