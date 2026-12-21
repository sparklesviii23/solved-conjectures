# (c) 2026 Vlad-Andrei Pomirleanu
"""Six matched parameter spaces. The bounded pair experiments use actual Metal heaps."""
from dataclasses import dataclass
import ctypes as C
import time,math
from pathlib import Path
import numpy as np
import mlx.core as mx
from theta4.core import *
from theta4.geometry import vec,ids,rms
from limits import CREDIT

DENSE='Dense Pairformer'
MIX='Pairmixer'
EQUI='EGNN'
VECTOR='EquivVec-Net'
GEO='GeoLinFormer'
THETA='Θ-Net v4'
FAMILIES=(DENSE,MIX,EQUI,VECTOR,GEO,THETA)
PAIRS=(DENSE,MIX)
BUDGET=(guards.STOP-1250000000)//16384*16384
def ceiling(name):
    if name not in PAIRS:return 1048576
    return (math.isqrt(BUDGET//(8*(16 if name==DENSE else 8)))//8)*8
def layouts(name):
    common={'stem':(128,256),**{f'cell{k}':(256,256) for k in range(10)},'end':(256,128)}
    radial=dict(left=(32,64),right=(32,64),radius=(16,64),link=(64,64),site=(32,64))
    if name==EQUI:
        parts=dict(**radial,gate=(64,64),output=(128,64),scalar=(64,1))
        width=41
    elif name==VECTOR:
        parts=dict(**radial,vec_a=(64,64),vec_b=(64,64),output=(128,64),scalar=(64,1))
        width=9
    elif name==GEO:
        parts=dict(query=(32,64),key=(32,64),value=(32,64),radius=(16,64),combine=(64,64),
                   local=(64,64),message=(64,64),output=(128,64),xyz=(64,3))
        width=8
    elif name in PAIRS:
        c=16 if name==DENSE else 8
        parts=dict(query=(32,64),key=(32,64),value=(32,64),a=(64,c),b=(64,c),
                   slope=(c,),bias=(64-c,),merge=(64,64),skip=(64,64),output=(128,64),xyz=(64,3),offset=(64,))
        width=31 if c==16 else 39
    elif name==THETA:
        return dict(trunk=(100,64,64),heads=(80,64,64),linear=(64,3),codes=(4096,3))
    else:raise ValueError("Family")
    layout=dict(**parts,**common,down=(64,width),up=(width,64))
    if sum(math.prod(v) for v in layout.values())!=NW:raise ArithmeticError('Capacity '+name)
    return layout
def unpack(name,w):
    d={};i=0
    for key,shape in layouts(name).items():
        j=i+math.prod(shape)
        d[key]=w[i:j].reshape(shape)
        i=j
    if i!=NW:raise ValueError("Capacity mismatch")
    return d
def initial(name,seed):
    if name==THETA:return init(seed)
    w=np.random.default_rng(seed).standard_normal(NW,dtype='f')
    for key,a in unpack(name,w).items():
        s=.9/np.sqrt(a.shape[0])
        if key in ['scalar','xyz']:s=.032
        if key in ['bias','offset']:s=.004
        if key=='slope':s=.14
        a*=s
    return w
def native_pair(name,n,fields=None):
    if name not in PAIRS or n>ceiling(name)+1:raise ValueError("Heap probe range")
    guards.reserve(min(BUDGET,(n+7)**2*(128 if name==DENSE else 64))+9000000)
    lib=library();lib.pair_error4.restype=C.c_char_p
    stats=np.zeros(7,'uint64')
    args=[None]*5 if fields is None else [vec(np.asarray(z)) for z in fields]
    if fields is not None:
        ch=16 if name==DENSE else 8
        for z,shape in zip(args,((n,3),(n,ch),(n,ch),(ch,),(n,64)),strict=True):require(z,shape,np.float32)
    y=None if fields is None else np.empty((n,64),'f')
    code=lib.pair4(n,int(name==DENSE),*[ptr(z) for z in (*args,y,stats)])
    if code==1:raise RuntimeError(lib.pair_error4().decode())
    if fields is not None and code:raise MemoryError('Heap exhausted')
    info=dict(zip(('capacity','panel','max_buffer','used','first','second','device_ns'),stats.tolist()))
    info.update(author=CREDIT,allocation_failed=code==2)
    return y,info
@dataclass
class View:
    u:np.ndarray
    x:np.ndarray
    near:np.ndarray|None
    unit:float
    def __len__(self):return len(self.x)
    def data(self,index=None):
        k=slice(None) if index is None else index
        if self.near is None:return (mx.array(self.u[k]),mx.array(self.x[k]))
        neigh=self.near[k]
        other=self.u[neigh]
        y=self.x[neigh]-self.x[k,None]
        mask=neigh>=0
        y[~mask]=0.
        d=np.linalg.norm(y,axis=2)
        direction=y/np.maximum(d[:,:,None],1.e-6)
        radial=vec(np.log1p(d/self.unit))
        return tuple(mx.array(v) for v in (self.u[k],other,radial,direction,mask.astype('f')))
def make_view(name,state):
    if name==THETA:return state.chart.frame
    x=state.base;unit=state.obs.unit
    u=state.chart.sites
    if name in PAIRS:
        return View(u,vec(x/max(.01,rms(x))),None,unit)
    if name==GEO:
        from scipy.spatial import cKDTree
        near=np.empty((len(x),4),'i')
        tree=cKDTree(x)
        for i in range(0,len(x),65536):
            h=x[i:i+65536]
            near[i:i+len(h)]=tree.query(h,k=5,workers=6)[1][:,1:5]
    else:
        near=state.chart.neighbours
        # The scalar branch never consumes components in a particular frame.
        u=u.copy()
        for h in (13,21,24,27):u[:,h:h+3]=0.
        for j in range(4):
            k=near[:,j];d=np.linalg.norm(x[k]-x,axis=1)
            u[:,24+j]=np.where(k>=0,np.log1p(d/unit),0.)
        u[:,13:16]=u[:,24:27]**2*.25
        u[:,21:24]=u[:,24:27]*u[:,25:28]*.25
        u[:,28]=u[:,24:28].mean(1)
        u[:,29]=u[:,24:28].std(1)
    return View(u,x,near,unit)
def body(p,z):
    h=mx.tanh(z@p['stem'])
    for k in range(10):
        h=h+.25*mx.tanh(h@p[f'cell{k}'])
    return mx.tanh(h@p['end'])
def adapter(p,z):
    return z+.42*(mx.tanh(z@p['down'])@p['up'])
def basis(d):
    return mx.exp(-2.*(d[:,:,None]-mx.arange(16,dtype=mx.float32)*.25)**2)
def linear_sum(p,u):
    k=1.+mx.tanh(u@p['key'])
    v=u@p['value']
    return k.T@v,k.sum(axis=0)
def scalar_vector(name,p,data,global_map=None):
    u,v,d,direction,mask=data
    if name==GEO:
        num,den=global_map if global_map is not None else linear_sum(p,u)
        q=1.+mx.tanh(u@p['query'])
        context=(q@num)/mx.maximum(q@den[:,None],1.e-5)
        score=mx.tanh(q[:,None,:]-(v@p['key'])+basis(d)@p['radius'])
        weight=mx.softmax(score,axis=1)
        local=(weight*(v@p['value']+score@p['message'])).sum(1)
        z=mx.concatenate((q+context@p['combine'],local@p['local']),axis=1)
        return adapter(p,mx.tanh(body(p,z)@p['output']))@p['xyz']
    edge=mx.tanh((u@p['left'])[:,None,:]+v@p['right']+basis(d)@p['radius'])
    edge=mx.tanh(edge@p['link'])*mask[:,:,None]
    summary=edge.mean(axis=1)
    if name==VECTOR:
        # A scalar gate modulates two degree-one vector fields. Channels rotate together.
        vector=mx.transpose(direction,(0,2,1))@edge
        a=vector@p['vec_a'];b=vector@p['vec_b']
        summary=summary+.125*mx.sqrt((a*a).sum(1)+1.e-6)+.125*(a*b).sum(1)
    z=body(p,mx.concatenate((u@p['site'],summary),axis=1))
    value=adapter(p,mx.tanh(z@p['output']))
    if name==EQUI:
        coef=mx.tanh((edge@p['gate'])*value[:,None,:])@p['scalar']
        return (coef*direction).sum(1)
    gated=a*value[:,None,:]+b*z[:,None,:64]*z[:,None,64:]
    return (gated@p['scalar'])[:,:,0]
def pair_fields(p,data):
    u,x=data
    q=mx.tanh(u@p['query']);k=mx.tanh(u@p['key'])
    c=p['slope'].shape[0]
    v=mx.tanh(u@p['value']+mx.concatenate((q[:,:c],q[:,c:]*p['bias']),1))
    return q,(x,q@p['a'],k@p['b'],p['slope'],v)
def pair_map(name,fields):
    x,a,b,r,v=fields
    d=((x[:,None,:]-x[None,:,:])**2).sum(2)
    phi=mx.tanh(a.T[:,:,None]+b.T[:,None,:]+r[:,None,None]*d[None,:,:])
    if name==DENSE:
        t=(phi@phi)*(len(x)**-.5)
    else:
        t=.5*mx.transpose(phi,(0,2,1))+phi.mean(2,keepdims=True)*phi.mean(1,keepdims=True)
    return mx.softmax(mx.tanh(phi+t).mean(0),axis=-1)@v
def pair_finish(p,q,context):
    z=body(p,mx.concatenate((q@p['skip'],context@p['merge']),1))
    return adapter(p,mx.tanh(z@p['output']+p['offset']))@p['xyz']
def apply(name,p,data):
    if name in PAIRS:
        q,fields=pair_fields(p,data)
        return pair_finish(p,q,pair_map(name,fields))
    return scalar_vector(name,p,data)
def objective(p,name,data,target):
    y=apply(name,p,data)
    return .5*mx.mean((y-target)**2),y
def gradient(name,view,w,target,index=None):
    mx.set_default_device(mx.gpu)
    start=time.perf_counter()
    if name in PAIRS and len(target)>1024:raise MemoryError('Pair gradient extent')
    data=view.data(index)
    p=unpack(name,mx.array(w))
    (_,y),grads=mx.value_and_grad(objective)(p,name,data,mx.array(target))
    g=mx.concatenate([grads[k].reshape(-1) for k in p])
    mx.eval(y,g)
    return Result(np.array(y),np.array(g),time.perf_counter()-start)
def infer(name,view,w,chunk=16384,native=True):
    if name==THETA:return metal(view,w)
    mx.set_default_device(mx.gpu)
    n=len(view)
    if n>ceiling(name):raise MemoryError("Bounded ceiling")
    t=time.perf_counter()
    p=unpack(name,mx.array(w))
    if name in PAIRS:
        if not native and n>1024:raise MemoryError("Witness order")
        q,fields=pair_fields(p,view.data())
        if native:
            mx.eval(q,*fields)
            a,info=native_pair(name,n,fields)
            context=mx.array(a)
        else:
            context=pair_map(name,fields)
        y=pair_finish(p,q,context);mx.eval(y)
        return Result(np.array(y),None,time.perf_counter()-t,active=info['used'] if native else 0)
    out=np.empty((n,3),'f')
    agg=None
    if name==GEO and n>chunk:
        for i in range(0,n,chunk):
            block=linear_sum(p,mx.array(view.u[i:i+chunk]))
            agg=block if agg is None else tuple(a+b for a,b in zip(agg,block))
            mx.eval(*agg)
    for i in range(0,n,chunk):
        y=scalar_vector(name,p,view.data(slice(i,i+chunk)),agg)
        mx.eval(y)
        out[i:i+len(y)]=np.asarray(y)
    if not np.isfinite(out).all():raise ArithmeticError("Invalid coordinates")
    return Result(out,None,time.perf_counter()-t)

def fits_linear(p,aggregate,name,data,target):
    y=scalar_vector(name,p,data,aggregate)
    return mx.mean((y-target)**2)*.5,y
def read_linear(p,u,adj):
    a,b=linear_sum(p,u)
    return (a*adj[0]).sum()+(b*adj[1]).sum()
def whole_gradient(name,view,w,target,chunk=8192):
    # The attention numerator and denominator are shared by all slabs. Their
    # adjoints must be reduced before differentiation of the key and value maps.
    if name not in (GEO,EQUI,VECTOR):raise ValueError('Linear family')
    mx.set_default_device(mx.gpu)
    start=time.perf_counter();n=len(view)
    p=unpack(name,mx.array(w))
    g=np.zeros(NW,'d');out=np.empty((n,3),'f')
    total=None;adj=None
    if name==GEO:
        for i in range(0,n,chunk):
            f=linear_sum(p,mx.array(view.u[i:i+chunk]))
            total=f if total is None else tuple(a+b for a,b in zip(total,f))
            mx.eval(*total)
    for i in range(0,n,chunk):
        take=slice(i,i+chunk)
        data=view.data(take)
        t=mx.array(target[take]);alpha=len(t)/n
        if name==GEO:
            (_,y),(dp,da)=mx.value_and_grad(fits_linear,argnums=(0,1))(p,total,name,data,t)
            adj=tuple(z*alpha for z in da) if adj is None else tuple(a+b*alpha for a,b in zip(adj,da))
            mx.eval(*adj)
        else:
            (_,y),dp=mx.value_and_grad(objective)(p,name,data,t)
        flat=mx.concatenate([dp[k].reshape(-1) for k in p])
        mx.eval(flat,y);g+=np.asarray(flat).astype('d')*alpha
        out[take]=np.asarray(y)
    if name==GEO:
        for i in range(0,n,chunk):
            dp=mx.grad(read_linear)(p,mx.array(view.u[i:i+chunk]),adj)
            flat=mx.concatenate([dp[k].reshape(-1) for k in p])
            mx.eval(flat);g+=np.asarray(flat)
    return Result(out,vec(g),time.perf_counter()-start,active=int(mx.get_peak_memory()))
