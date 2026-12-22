# (c) 2026 Vlad-Andrei Pomirleanu
"""Static and live allocation checks, with explicit semantic row dimensions."""
import ast,contextlib
from collections import Counter
import time,os
import numpy as np
import mlx.core as mx
from seal import ROOT,CREDIT,ensure,digest
from schur.execute import AdamW,active
from schur.models import variables
from schur.runtime import fp,array_id
from schur.observations import points
from schur import guards
from fitting import rate
from v2.geometry import prepare,WIDE,MAIN,VARIANTS,shape
from v2.weights import initialize
from v2.stream import streamed
from v2.operator import full
def static_check():
    counts=Counter()
    for path in sorted((ROOT/'src/v2').glob('*.py')):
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
                                ensure(all(labels.count(x)<=1 for x in ('n','rows','len(o)','layout.rows','nmax')),'Square table')
            if isinstance(node,ast.BinOp) and isinstance(node.op,ast.MatMult):
                counts['products']+=1
                ensure(not ast.unparse(node.right).endswith(('x.T','xyz.T','positions.T')),'Pair contraction')
    native=(ROOT/'native/geometry.cpp').read_text()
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
def storage():
    static=static_check();w=variables(initialize(13))
    compact=[]
    for n in (16,17,63,64,65,127,511,1031,2048):
        for name in VARIANTS:
            l=prepare(fixture(n),name)
            pred=full(l,w)
            ensure(np.isfinite(pred).all() and pred.shape==(n,4),'Small support')
            ensure(l.bytes()<=1350*l.rows+32768,'Small linear bound')
            compact.append([name,n,l.bytes()])
    n=1048576;o=fixture(n);times=[]
    with audit(n) as count:
        t=time.perf_counter()
        l=prepare(o,WIDE)
        ensure(l.bytes()<=1350*n+32768 and l.ug.shape==(16384,5,64,24),'Million compact layout')
        times.append(time.perf_counter()-t)
        t=time.perf_counter();p=streamed(l,w)
        ensure(p.shape==(n,4) and np.isfinite(p).all(),'Million finite')
        times.append(time.perf_counter()-t)
        opt=AdamW(w);t=time.perf_counter()
        value,g=streamed(l,w,np.zeros_like(p))
        norm=opt.step(g,rate(1,4000))
        mx.eval(opt.w,opt.m,opt.v,norm)
        times.append(time.perf_counter()-t)
        ensure(np.isfinite([value,float(norm)]).all() and float(norm)>0. and count['matmul']>=30,'Live million reverse')
    return dict(static=static,small=compact,n=n,model=WIDE,observed=dict(author=CREDIT,**count),bytes=l.bytes(),active=active(),
                seconds=times,prediction=array_id(p),objective=value,norm_squared=float(norm),phase='synthetic')
