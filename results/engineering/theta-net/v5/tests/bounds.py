# (c) 2026 Vlad-Andrei Pomirleanu
"""Bounded host and Metal allocations at small, partial and full slabs."""
import ast,contextlib,gc,time
from collections import Counter
import numpy as np
import mlx.core as mx
from seal import ROOT,CREDIT,ensure,digest
from schur.runtime import fp,array_id
from schur.observations import points
from schur import guards
from fitting import rate,AdamW,active,checksum
from v3.geometry import prepare,WIDE,DET,MAIN,VARIANTS,shape
from v3.network import initialize,variables
from v3.stream import streamed
from v3.operator import fields,mixed
def static_check():
    counts=Counter()
    for path in sorted((ROOT/'src/v3').glob('*.py')):
        for node in ast.walk(ast.parse(path.read_bytes())):
            if isinstance(node,ast.Call):
                if isinstance(node.func,ast.Attribute):
                    name=node.func.attr
                    ensure(name not in ('cdist','pdist','outer','kron','meshgrid','triu_indices','pairwise_distances'),'Pair constructor')
                    if name in ('empty','zeros','full','ones','reshape','broadcast_to','tile'):
                        counts['allocations']+=1
                        for arg in node.args:
                            if isinstance(arg,(ast.Tuple,ast.List)):
                                labels=[ast.unparse(i) for i in arg.elts]
                                ensure(all(labels.count(x)<=1 for x in ('n','rows','len(o)','l.n','layout.rows','s.n','nmax')),'Square table')
            if isinstance(node,ast.BinOp) and isinstance(node.op,ast.MatMult):
                counts['products']+=1
                ensure(not ast.unparse(node.right).endswith(('x.T','xyz.T','positions.T')),'Pair contraction')
    native=(ROOT/'native/edges.cpp').read_text()
    import re
    ensure(not re.search(r'\bn\s*\*\s*n\b|\[n\]\[n\]',native),'Native extents')
    ensure(counts['products']>20 and counts['allocations']>15,'Guard coverage')
    return dict(author=CREDIT,**counts)
def extent(dims,n):
    if isinstance(dims,(int,np.integer)):dims=(int(dims),)
    ensure(tuple(dims).count(n)<2 and tuple(dims).count((n+63)//64*64)<2,'Two spatial dimensions')
@contextlib.contextmanager
def audit(n):
    counts=Counter();calls=[]
    def wrap(module,key,fn):
        calls.append((module,key,getattr(module,key)))
        setattr(module,key,fn)
    def watch(fn,key):
        def checked(size,*args,**kwargs):
            if isinstance(size,(tuple,list,int,np.integer)):extent(size,n)
            counts[key]+=1
            return fn(size,*args,**kwargs)
        return checked
    def product(fn):
        def matmul(a,b):
            if getattr(a,'ndim',0)>=2 and getattr(b,'ndim',0)>=2:
                extent((a.shape[-2],b.shape[-1]),n)
            counts['matmul']+=1
            return fn(a,b)
        return matmul
    try:
        for lib in (mx,np):
            for key in ('empty','zeros','ones','full'):
                if hasattr(lib,key):wrap(lib,key,watch(getattr(lib,key),key))
        wrap(mx.array,'__matmul__',product(mx.array.__matmul__))
        yield counts
    finally:
        for lib,key,fn in reversed(calls):setattr(lib,key,fn)
def fixture(n):
    rng=np.random.default_rng(140)
    return points('N2','synthetic',rng.uniform(-180.,180.,(n,3)).astype('f'),np.full(n,14,'i'))

def lattice():
    n=2**20
    i=np.arange(n,dtype='i')
    rng=np.random.default_rng(69232)
    x=fp(np.stack([i%128,(i>>7)%128,i>>14],axis=1))
    x*=5.
    x+=.24*rng.standard_normal((n,3),dtype='f')
    z=np.where(rng.random(n)<.38,14,8)
    return points('N2','perturbed_lattice',x,z)
def smooth(o):
    x=o.x
    q=o.q
    m=np.array([.037,.033,.019],'f')
    return fp(np.c_[np.sum(np.cos(x*m),axis=1),q[:,None]*m*np.sin(x*m)])

def small():
    static=static_check()
    compact=[]
    for n in (16,17,63,64,65,127,511,1031,2048):
        for name in VARIANTS:
            l=prepare(fixture(n),name)
            w=variables(initialize(13,name))
            pred=fp(mixed(w,*fields(l),name))
            ensure(np.isfinite(pred).all() and pred.shape==(n,4),'Small support')
            ensure(l.bytes()<=1350*n+65536,'Small linear bound')
            ensure(l.near.shape==(n,16) and all(len(set(j))==16 for j in l.near),'Neighbor count')
            ensure(np.all((l.near==np.arange(n)[:,None]).sum(1)==int(n==16)),'Self padding')
            compact.append([name,n,l.bytes()])
    return dict(static=static,small=compact)

def million(name):
    ensure(name in (WIDE,DET,MAIN),'Full pressure model')
    n=2**20;o=lattice();times=[]
    w=variables(initialize(13,name));target=smooth(o)
    start=checksum(w)
    mx.clear_cache();gc.collect();guards.begin();mx.reset_peak_memory()
    with audit(n) as count:
        t=time.perf_counter();l=prepare(o,name)
        ensure(l.bytes()<=1350*n+65536 and len(l.levels)==4,'Million layout')
        times.append(time.perf_counter()-t)
        t=time.perf_counter();p=streamed(l,w)
        ensure(p.shape==(n,4) and np.isfinite(p).all(),'Million finite')
        times.append(time.perf_counter()-t)
        forward_peak=active()
        opt=AdamW(w);t=time.perf_counter()
        value,g=streamed(l,w,target)
        norm=opt.step(g,rate(1,4000))
        mx.eval(opt.w,opt.m,opt.v,value,norm)
        times.append(time.perf_counter()-t)
        ensure(np.isfinite([float(value),float(norm)]).all() and float(norm)>0. and count['matmul']>=30,'Live million reverse')
        ensure(sum(a.size for a in g.values())==750657 and checksum(opt.w)!=start,'All weights in update')
        peak=active();combined=guards.current()[1]
        ensure(peak<750000000 and combined<8000000000,f'Million memory {peak} {combined}')
    print('Million',name,peak,combined,'seconds',times,flush=True)
    return dict(n=n,model=name,observed=dict(author=CREDIT,**count),bytes=l.bytes(),active=peak,forward_active=forward_peak,
                combined=combined,seconds=times,prediction=array_id(p),objective=float(value),norm_squared=float(norm),
                initial=start,updated=checksum(opt.w),target=array_id(target),phase='synthetic')
