# (c) 2026 Vlad-Andrei Pomirleanu
"""Measure resident and active bytes before each independent adjoint calculation."""
import sys,gc,resource,time
import numpy as np
from dataclasses import replace
from pilots import begin,record
from omega.runtime import setup
from omega import guards
from theta.model import preprocess,initialize,forward
from theta.config import Config
from theta.loss import loss
from theta.streaming import value_grad
from words import planted
from certify_v2 import graph


def collect(key,platform,family,n,kind):
    o=setup(platform)
    xp=o.xp
    cfg=replace(Config(),tile_rows=0)
    if not o.is_torch:
        xp.set_cache_limit(10000000)
        xp.set_memory_limit(3000000000)
    peak=[]
    def note(part):
        val=dict(operation=part,rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                 sampled=guards.high_water)
        if not o.is_torch:
            xp.synchronize()
            val.update(active=xp.get_active_memory(),cache=xp.get_cache_memory(),
                       peak=xp.get_peak_memory())
            xp.reset_peak_memory()
        print(platform,n,part,[round(x/1.e6,1) for x in list(val.values())[1:]],flush=True)
        peak.append(val)
    note("start")
    if family=="A":
        example,target=graph(n)
    else:
        example=planted(n,42)
        t=np.arange(n,dtype=float)
        target=np.column_stack((17*np.sin(.29*t),19*np.cos(.17*t),44*np.sin(.043*t))).astype("f")
    b=preprocess(o,example,family,cfg)
    y=o.array(target)
    w=o.convert(initialize(1))
    if o.is_torch:
        for v in w.values():v.requires_grad_(True)
    note("prepare")
    def evaluate(tile,staged):
        c=replace(cfg,tile_rows=tile)
        def fn(z):
            out=forward(o,z,b,-4.,True,c)
            return loss(o,b,out,y,c.tile_rows),out
        if o.is_torch:
            value,out=fn(w)
            note("forward")
            g=dict(zip(w,xp.autograd.grad(value,list(w.values())),strict=True))
        elif staged:
            value,g=value_grad(o,b,w,y,-4.,c)
            note("staged_adjoint")
            out=forward(o,w,b,-4.,True,c)
        else:
            (value,out),g=xp.value_and_grad(fn)(w)
            note("traced")
        o.finite(value,out,g)
        note("t"+str(tile))
        if not o.is_torch:
            xp.clear_cache()
    if kind in ("compared","reference"):
        evaluate(0,False)
        gc.collect()
        note("post_reference")
    if kind!="reference":
        for tile in (0,64,2048,4096):
            evaluate(tile,True)
            gc.collect()
            note("released")
    record(key,dict(platform=platform,task=family,order=n,allocation_series=peak,kind=kind))


if __name__=="__main__":
    begin()
    collect(*sys.argv[1:4],int(sys.argv[4]),sys.argv[5])

