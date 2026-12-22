# (c) 2026 Vlad-Andrei Pomirleanu
"""Independent bit, derivative, topology and finite-rank witnesses."""

import gc, time, sys
from dataclasses import replace
import numpy as np
from omega.runtime import setup
from stream_check import changes, error, test_stack
from theta.model import forward, preprocess, initialize
from theta.config import Config
from theta.loss import loss
from theta.streaming import value_grad
from words import planted
from theta.partition import inside
from theta.ribbon import decompose
from theta.sparse_origami import exclusions


def graph(n):
    from extreme import make
    example = make(n)
    t = np.arange(n,dtype=float)
    y = np.column_stack((5*np.sin(.29*t),6*np.cos(.17*t),10*np.sin(.043*t)))
    return example,y.astype("f")


def chain(o,n=4160,seed=0,family="A",span=0):
    cfg = replace(Config(),tile_rows=0)
    if family=="A":
        example,target=graph(n)
    elif family=="R1":
        example=planted(n,42)
        t=np.arange(n,dtype=float)
        target=np.column_stack((17*np.sin(.29*t),19*np.cos(.17*t),44*np.sin(.043*t))).astype("f")
    else:
        raise ValueError("Invalid streaming family")
    b = preprocess(o,example,family,cfg)
    y = o.array(target)
    w = o.convert(initialize(seed))
    if o.is_torch:
        for v in w.values():
            v.requires_grad_(True)

    def evaluate(c,staged):
        def fn(z):
            out = forward(o,z,b,-4.,True,c)
            return loss(o,b,out,y,c.tile_rows),out
        if o.is_torch:
            value,out = fn(w)
            g = dict(zip(w,o.xp.autograd.grad(value,list(w.values())),strict=True))
        elif staged:
            value,g,out = value_grad(o,b,w,y,-4.,c,keep=True)
        else:
            (value,out),g = o.xp.value_and_grad(fn)(w)
        o.finite(value,out,g)
        def host(z):
            return {k:o.numpy(v).copy() for k,v in z.items()}
        return host(dict(out,loss=value)),host(g)

    # The reference processes the complete interval. On MLX CPU the
    # large ribbon also releases the trunk before the geometric pullback.
    staged_reference=family=="R1" and n>2048 and o.device=="cpu" and not o.is_torch
    staged_reference=staged_reference or (family=="A" and n>8193 and not o.is_torch)
    if span not in (0,32768) or (span and (family!="A" or n<=65536)):
        raise ValueError("Invalid reference width")
    reference,grads = evaluate(replace(cfg,tile_rows=span),staged_reference)
    table = []
    widths=(0,64,2048,4096) if (family=="R1" and n<=2048) or (family=="A" and n==8193) else (64,2048,4096)
    for tile in widths:
        actual,adj = evaluate(replace(cfg,tile_rows=tile),True)
        table.append(dict(tile_rows=tile,
                          bits={k:changes(u,actual[k]) for k,u in reference.items()},
                          relative={k:error(u,adj[k]) for k,u in grads.items()}))
        del actual,adj
        gc.collect()
    return dict(order=n,seed=seed,terms=sum(v.size for v in grads.values()),rows=table,
                staged_reference=staged_reference,reference_width=span)


def fused(o,n=257):
    from theta.streaming import grid, pack_state, terminal, decoded, reversible
    from theta.flow import taped, _vjp, forward_int
    w = o.convert(initialize(1))
    params = tuple(w[f"{key}{j}"] for j in (0,1) for key in ("a","b","w","c"))
    cfg = Config()
    rng = np.random.default_rng(42)
    def normal(k):
        return o.array(.4*rng.standard_normal((n,16,k)).astype("f"))
    x,d,seed = normal(64),normal(32),normal(64)
    e = grid(o,x,cfg)
    ref = terminal(o,x,d,params,cfg,e)
    original = pack_state(o,x,cfg)
    if o.device=="metal":
        from theta.metal_shear import launch,gains
        g = gains(params)
        a,word = launch("advance",x,d,e,params,g,cfg.bits)
        _,rev = launch("invert",word,d,e,params,g,cfg.bits)
    else:
        from theta.streaming import step_state
        a,word = decoded(o,ref,cfg),o.cat(ref[:2],2)
        out = step_state(o,ref,d,params,cfg,True)
        rev = o.cat(out[:2],2)
    values = (x,d,*params)
    fn = lambda x,d,*p:reversible(o,x,d,p,cfg,e)
    y,v = _vjp(o,fn,values,seed)
    t,u = _vjp(o,lambda x,d,*p:taped(o,x,d,p,cfg),values,seed)
    o.finite(y,v,t,u)
    return dict(order=n,terminal=changes(o.numpy(word),o.numpy(o.cat(forward_int(o,x,d,params,cfg,e)[:2],2))),
                reversed=changes(o.numpy(rev),o.numpy(o.cat(original[:2],2))),
                forward=changes(o.numpy(a),o.numpy(t))+changes(o.numpy(y),o.numpy(t)),
                errors=[error(o.numpy(j),o.numpy(k)) for j,k in zip(u,v,strict=True)])


def corridor(n=10000,seed=42):
    z = planted(n,seed)["feats"].argmax(1)
    times = []
    for i in range(4):
        t = time.perf_counter_ns()
        part = inside(z)
        times.append((time.perf_counter_ns()-t)*1.e-6)
    q = decompose(part.mates)
    idx = np.arange(18)
    hits = int((part.mates[:18]==n-55-idx).sum())
    return dict(order=n,seed=seed,span=int(part.mates[0]),genus=int(q.genus),rungs=hits,
                milliseconds=times,median=float(np.median(times[1:])),statistics=part.statistics)


def large_ribbon(o,n=32768,seed=42):
    word = planted(n,seed)
    w = o.convert(initialize(0))
    from allocation_audit import Shapes
    with Shapes(o,n) as audit:
        b = preprocess(o,word,"R1")
        out = forward(o,w,b,-5.30)
        o.finite(out)
    sheets = o.numpy(out["sheets"])
    d = np.linalg.norm(sheets[:,0]-sheets[:,-1],axis=1)
    stats = exclusions(sheets)[2]
    shapes = {}
    def inspect(name,v):
        if isinstance(v,dict):
            for k,t in v.items():
                inspect(name+"."+k,t)
        elif isinstance(v,tuple):
            for i,t in enumerate(v):
                inspect(name+str(i),t)
        elif hasattr(v,"shape"):
            if sum(int(k)>=n for k in v.shape)>1:
                raise ArithmeticError("Dense pair object")
            shapes[name] = list(v.shape)
    inspect("input",b)
    inspect("output",out)
    return dict(order=n,seed=seed,shapes=shapes,trace=audit.result(),
                clashes=stats.tolist(),seam=d.tolist(),
                sheet=int(o.numpy(out["E"]).argmin()),slots=b["layout"].slots)


def witness(o):
    from two_scale import evaluate, rank, graph_rank
    from pivot_sensitivity import equal_budget
    from hierarchy_check import hidden_entry
    if not o.is_torch:
        o.xp.clear_cache()
    ribbon_stream=chain(o,n=4097,seed=1,family="R1")
    if not o.is_torch:
        o.xp.clear_cache()
    return dict(stack=test_stack(o),fused=fused(o),stream=chain(o),corridor=corridor(),
                ribbon_stream=ribbon_stream,
                ribbon=large_ribbon(o),hierarchy=[evaluate(o,s,certificate=True) for s in (13,29,79)],
                matched=[equal_budget(o,k) for k in (103,107,109,113,127)],
                rank=dict(rank(o),graph=graph_rank(o),
                          additional=[graph_rank(o,seed=k) for k in (1,2)]),unseen=hidden_entry())


if __name__=="__main__":
    from pilots import begin
    begin()
    o = setup(sys.argv[1])
    if not o.is_torch:
        o.xp.set_cache_limit(250000000)
    for probe in sys.argv[2:]:
        data = {"ribbon":large_ribbon,"chain":chain,"shear":fused,
                "corridor":lambda _:corridor()}[probe](o)
        if "rows" in data:
            print(probe,[(q["tile_rows"],q["bits"],sorted(q["relative"].items(),key=lambda z:-z[1])[:5]) for q in data["rows"]],flush=True)
        else:
            print(probe,{k:v for k,v in data.items() if k!="shapes"},flush=True)

