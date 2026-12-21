# (c) 2026 Vlad-Andrei Pomirleanu
"""Observed graphs, restrained metric geometry and the signed local frame."""
from dataclasses import dataclass,field
import time,ctypes as C
import numpy as np
from theta4.core import Frame,library,require,ptr,digest
from theta4 import guards
from limits import CREDIT

def vec(x):return np.ascontiguousarray(x,dtype='f')
def ids(x):return np.ascontiguousarray(x,dtype='i')
def dist(x,a,b):
    require(x,(len(x),3),np.float32)
    a=ids(a);b=ids(b)
    if a.shape!=b.shape or a.ndim!=1:raise ValueError("Pairs")
    if len(a) and (min(a.min(),b.min())<0 or max(a.max(),b.max())>=len(x)):raise ValueError('Pair range')
    d=np.empty(len(a),'f')
    library().distance4(len(a),ptr(x),ptr(a),ptr(b),ptr(d))
    return d
def normals(x,f):
    require(x,(len(x),3),np.float32)
    require(f,(len(f),3),np.int32)
    if f.max()>=len(x) or f.min()<0:raise ValueError('Face range')
    out=np.empty_like(x)
    library().normals4(len(x),ptr(x),len(f),ptr(f),ptr(out))
    return out
@dataclass(frozen=True)
class Edges:
    a:np.ndarray
    b:np.ndarray
    d:np.ndarray
    w:np.ndarray
    def __len__(self):return len(self.d)
    def __post_init__(self):
        n=len(self)
        for t in (self.a,self.b):require(t,(n,),np.int32)
        for t in (self.d,self.w):
            require(t,(n,),np.float32)
            if not np.isfinite(t).all() or n and t.min()<0:raise ValueError('Invalid distance or mass')
    def check(self,n):
        if len(self) and (min(self.a.min(),self.b.min())<0 or max(self.a.max(),self.b.max())>=n):raise ValueError("Index bounds")
        return self
    def select(self,k):
        return edges(self.a[k],self.b[k],self.d[k],self.w[k])
    def scale(self,f):return Edges(self.a,self.b,self.d,vec(self.w*f))
    def args(self):return (len(self),ptr(self.a),ptr(self.b),ptr(self.d),ptr(self.w))
def edges(a=(),b=(),d=1.,w=1.):
    return Edges(ids(a),ids(b),np.full(len(a),d,'f') if np.isscalar(d) else vec(d),
                 np.full(len(a),w,'f') if np.isscalar(w) else vec(w))
def join(*packs):
    v=[p for p in packs if len(p)]
    if not v:return edges()
    if len(v)==1:return v[0]
    return Edges(*(np.concatenate([getattr(p,k) for p in v]) for k in ('a','b','d','w')))
@dataclass
class Observed:
    tag:str
    name:str
    info:np.ndarray
    chain:np.ndarray
    local:Edges
    far:Edges
    unit:float
    start:np.ndarray|None=None
    meta:dict=field(default_factory=dict)
    def __len__(self):return len(self.info)
    def __post_init__(self):
        n=len(self)
        require(self.info,(n,8),np.float32)
        require(self.chain,(n,),np.int32)
        if self.start is not None:require(self.start,(n,3),np.float32)
        if self.unit<=0 or not np.isfinite(self.info).all():raise ValueError("Site descriptors")
        self.local.check(n);self.far.check(n)
@dataclass
class Reference:
    x:np.ndarray|None
    meta:dict=field(default_factory=dict)
@dataclass
class Chart:
    sites:np.ndarray
    neighbours:np.ndarray
    pivots:np.ndarray
    frame:Frame
    stats:dict
    germs:np.ndarray|None=None
def relax(x,p,steps,rate=.8,keep=0.,bound=0.,robust=0.):
    y=vec(x).copy()
    require(y,(len(x),3),np.float32)
    if steps<1 or not len(p):return y
    p.check(len(x))
    guards.reserve(len(x)*80+len(p)*26)
    vals=[C.c_float(z) for z in (rate,keep,bound,robust)]
    if library().relax4(len(y),ptr(y),*p.args(),steps,*vals):raise MemoryError("Sparse relaxation")
    if not np.isfinite(y).all():raise ArithmeticError("Stress divergence")
    return y
def proper(y,x,reflect=False):
    """Align the first set to the second, retaining the orientation diagnostic."""
    my=np.mean(y,axis=0,dtype='d')
    mx=np.mean(x,axis=0,dtype='d')
    a=y-my;b=x-mx
    u,_,vh=np.linalg.svd(a.T@b)
    flip=bool(np.linalg.det(u@vh)<0.)
    if flip and not reflect:u[:,-1]*=-1
    return vec(a@(u@vh)+mx),flip
def rms(x):
    return float(np.sqrt(np.sum(x*x,dtype='d')/len(x)))
def features(obs,x):
    n=len(obs)
    require(x,(n,3),np.float32)
    e=np.empty((n,32),'f');e[:,:8]=obs.info
    for p,s in [(obs.local,8),(obs.far,16)]:
        library().summarize4(n,ptr(x),*p.args(),ptr(e),s,C.c_float(obs.unit))
    radius=max(rms(x),obs.unit*.01)
    e[:,24:27]=x/radius
    e[:,27:30]=e[:,24:27]**2
    e[:,30]=np.sqrt(e[:,27:30].sum(1))
    e[:,31]=np.log1p(np.bincount(obs.chain)[obs.chain])
    # Soft variance floor, followed by bounded variance stabilization.
    mu=np.mean(e,0,dtype='d')
    sd=np.sqrt(np.var(e,0,dtype='d')+.0001)
    e-=mu.astype('f')
    e/=sd.astype('f')
    np.clip(e,-6.,6.,out=e)
    np.arcsinh(e,out=e)
    e[:,31]+=.5
    if not np.isfinite(e).all():raise ValueError("Observable normalization")
    return e
def reciprocal(obs):
    near=np.full((len(obs),4),-1,'i')
    for p,cap in ((obs.local,2),(obs.far,4),(obs.local,4)):
        library().match4(len(p),ptr(p.a),ptr(p.b),cap,ptr(near))
    if library().complete4(len(obs),ptr(near))<0 or near.min()<0:raise ValueError("Completion of four ports")
    return near
def chart(e,near,capture=False):
    n=len(e);t=time.perf_counter()
    require(e,(n,32),np.float32);require(near,(n,4),np.int32)
    if near.min()<-1 or near.max()>=n:raise ValueError("Reciprocity")
    guards.reserve(n*(900+258*capture))
    x=np.empty((n,64),'f');m=np.empty_like(x)
    route=np.empty(((n+7)//8,10),'H');code=np.empty(n,'H')
    piv=np.full(((n+63)//64,16),-1,'i')
    q=np.empty((n,258),'B') if capture else None
    stats=np.empty(5,'d')
    if library().prepare4(n,*[ptr(a) for a in (e,near,x,m,route,code,piv,stats,q)]):raise ArithmeticError("Pivot frame")
    if not np.isfinite(m).all() or not np.isfinite(x).all() or stats[4] or np.any(np.diff(stats[:3])>1.e-6):
        raise ArithmeticError("Schur trace")
    angle=dict(author=CREDIT,residual=stats[:3].tolist(),negative_mass=float(stats[3]),
               leaves=len(piv),tiles=(n+4095)//4096,edges=int((near>=0).sum()//2),codes=int(np.count_nonzero(np.bincount(code))),
               pivot_sha256=digest(piv),seconds=time.perf_counter()-t)
    return Chart(e,near,piv,Frame(x,m,route,code),angle,q)
def reduced(frame,mode,context=None):
    x=frame.x.copy();m=frame.m.copy()
    if mode=='leaf':
        x[:,40:48]=0.
        m[:,:16]=0.
        if context is None:raise ValueError("Selected frame")
        library().global4(len(frame),ptr(context.sites),ptr(m),ptr(context.pivots))
    elif mode=='jump':m[:,:16]=0.
    else:raise ValueError("Ablation")
    return Frame(x,m,frame.route,frame.code)
def energy(x,p):
    if not len(p):return 0.
    r=dist(x,p.a,p.b)-p.d
    return float(np.sum(p.w*r*r,dtype='d')/np.sum(p.w,dtype='d'))
def centre(x):
    z=vec(x).copy();z-=z.mean(0,dtype='d').astype('f')
    return z
def distance_embedding(d):
    """Schoenberg positive sheet and negative trace from a complete metric cross."""
    v=-.5*np.square(d.astype('d'))
    v=v-v.mean(0)-v.mean(1)[:,None]+v.mean()
    w,Q=np.linalg.eigh((v+v.T)*.5)
    y=Q[:,-3:]*np.sqrt(np.maximum(0.,w[-3:]))
    for j in range(3):
        if y[np.argmax(np.abs(y[:,j])),j]<0:y[:,j]*=-1
    return vec(y),float(-np.minimum(0.,w).sum())
def extend(d,piv,mult=1.):
    """Least-squares extension from complete positive landmark measurements."""
    dd=d[piv].astype('d')
    z,negative=distance_embedding((dd+dd.T)*.5)
    z=z.astype('d')
    b=np.linalg.pinv(z).T
    t=(z*z).sum(1)
    x=np.empty((len(d),3),'f')
    for i in range(0,len(d),32768):
        y=d[i:i+32768].astype('d')
        x[i:i+len(y)]=-.5*mult*((y*y-t)@b)
    return centre(x),negative
