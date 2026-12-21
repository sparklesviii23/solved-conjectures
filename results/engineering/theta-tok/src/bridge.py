# (c) 2026 Vlad-Andrei Pomirleanu
"""Read coordinates and coefficients from immutable predecessor paths."""
import ctypes as C
from functools import lru_cache
import os
import sys
import time
import numpy as np
from common import ROOT, OUT, LOCK, BUILD, meter, digest, read, checksum, budget
from datasets import V4, require, SEEDS

V3=ROOT.parent/"theta-net-v3"
CASES=("7K00","4V88","dragon","R1","Scratch")
METHODS=("Θ-Net","EGNN","VQ-FSQ + Θ-Net","Θ-Tok × Θ-Net")
KEYS=("raw","egnn","fsq","theta")

@lru_cache(maxsize=1)
def enter():
    for folder in (V3/"src",V4/"scripts",V4/"src"):
        sys.path.append(str(folder))
    os.chdir(V4)
    from theta4 import core,guards
    from theta4 import pipeline as p
    from theta4 import metrics,geometry as geo
    import mlx.core as mx
    lib=C.CDLL(str(BUILD/"atlas.dylib"))
    lib.active4.restype=C.c_uint64
    lib.message4.restype=C.c_char_p
    lib.atlas4.argtypes=[C.c_int,C.c_int]+[C.c_void_p]*11
    core.library.lib=lib
    guards.LIMIT=6_500_000_000
    guards.STOP=5_850_000_000
    guards.CACHE=64*(1<<20)
    guards.native_counter(lib.active4)
    guards.install()
    mx.set_cache_limit(64*(1<<20))
    mx.set_memory_limit(1_200_000_000)
    return p,metrics,geo,guards

def sync():
    import mlx.core as mx
    mx.synchronize()
    guards=enter()[-1]
    guards.charge()
    meter("geometry",guards.active_peak)

def pin_inputs():
    from common import record
    selected={}
    for tag in ("M1-AllAtom","M4","R1"):
        for family in (2,5):
            for seed in SEEDS:
                base=V4/"results/fits"/tag/f"m{family}_s{seed}"
                for name in ("fit.json","weights.npz"):
                    f=base/name
                    selected[str(f.relative_to(V4.parent))]=digest(f)
    for task in ("R1","Scratch"):
        for seed in range(3):
            f=V3/"results/locked"/f"{task}_{seed}"/"weights.npz"
            selected[str(f.relative_to(V3.parent))]=digest(f)
    record(ROOT/"protocol/geometry_states.json",dict(files=selected))

def pinned(path):
    stamp=read(ROOT/"protocol/geometry_states.json")["files"][str(path.relative_to(ROOT.parent))]
    if digest(path)!=stamp:
        raise ValueError("Frozen weights changed")
    return stamp

def coefficients(tag,family,seed):
    require()
    from theta4.training import weights
    folder=V4/"results/fits"/tag/f"m{family}_s{seed}"
    pinned(folder/"fit.json")
    pinned(folder/"weights.npz")
    meta=read(folder/"fit.json")
    if meta["lock"]!=digest(V4/"results/theta_v4_code_lock/sha256_before_runs.txt"):
        raise ValueError("Unenrolled coefficients")
    return weights(folder/"weights.npz",meta["coefficients"])

def warmup(w,family):
    p,_,geo,_=enter()
    from theta4 import families
    from motifs import ring_ports
    rng=np.random.default_rng(116)
    x=rng.standard_normal((64,3),dtype="f")
    e=rng.standard_normal((64,32),dtype="f")
    near=ring_ports(64)
    if family==5:
        view=geo.chart(e,near).frame
        families.infer(families.THETA,view,w)
    else:
        view=families.View(e,x,near,1.)
        families.infer(families.EQUI,view,w)
    sync()

def observation(case):
    require()
    p,metrics,geo,guards=enter()
    from seal import require_test
    require_test()
    if case=="dragon":
        return p.surface.load("test",1048576)
    if case not in ("7K00","4V88"):
        raise ValueError(case)
    return p.assembly.load(case,True)
