# (c) 2026 Vlad-Andrei Pomirleanu
import sys
import numpy as np
from omega.runtime import setup
from theta.config import Config
from pivot_sensitivity import evaluate
from pilots import begin,record

def run(name,extra):
    o=setup("metal")
    o.xp.set_cache_limit(250000000)
    cfg=Config()
    grid=[]
    for seed in (range(2003,2131) if extra else range(1009,1073)):
        q=evaluate(o,seed,0.,.002,cfg.refinement,cfg.local_refinement,cfg.detail_gate)
        grid.append(q)
    for k in ("same_mask","same_slots"):
        r=np.array([v[k]["ratio"] for v in grid])
        print(k,int((r>=2.5).sum()),np.quantile(r,[0.,.1,.25,.5,.75,.9,1.]),flush=True)
    record(name,dict(secondary_pivots=grid,confirmation=extra,refinement=cfg.refinement,local_refinement=cfg.local_refinement,
                    detail_gate=cfg.detail_gate,global_gate=cfg.global_gate,relief_radius=cfg.relief_radius,leaf_boost=cfg.leaf_boost,leaf_squares=cfg.leaf_squares))


if __name__=="__main__":
    begin()
    run(sys.argv[1],len(sys.argv)>2 and sys.argv[2]=="new")

