# (c) 2026 Vlad-Andrei Pomirleanu
"""End-to-end verifier exercises with finite synthetic fields and no assignments."""
from pathlib import Path
import tempfile,json
import numpy as np
from omega.runtime import setup
from omega.data import fixture
from inputs import AUTHOR,SETS,read,serialize,save
from seal import ROOT,require,validate_list,inventory
from checks import parameters,PARAMS,scan,DEV
from tests.negative import corruptions

def registry():
    q=parameters()
    if not PARAMS.exists():save(PARAMS,q)
    require(q==read(PARAMS),"Parameter record changed")
    result=scan()
    validate_list(inventory(pre=True))
    return dict(author=AUTHOR,total=q["total"],scan=result)

def probes():
    from audit import check_scale,check_scale_mode,check_ribbon
    from scaling import scale,inference,ribbon
    from storage import load_weights
    from run_locked import schedule
    require(len(schedule())==len(set(schedule()))==40,"Scheduling")
    o=setup("metal")
    r=scale(o,256,False)
    check_scale(r,256,False)
    s=inference(o,4160,ane=True)
    check_scale_mode(s,4160,ane=True)
    require(s["coordinates"]==inference(o,4160,ane=True,replay=True),"Inference replay")
    with tempfile.TemporaryDirectory(dir=ROOT/".work/tmp") as tmp:
        f=Path(tmp)
        b=ribbon(o,512,f)
        check_ribbon(b,512,load_weights(f/"ribbon.npz"))
        require(b["digest"]==ribbon(o,512,replay=True),"Fold replay")
    return dict(author=AUTHOR,sites=256,sheets=4,step=r["training"]["step_ns"],
              lift=s["samples"][0]["telemetry"],jobs=len(schedule()),sample=b["digest"])

def observations():
    from trials import Unified,evaluate,rank_floor,replay
    from audit import evaluation
    from storage import save_weights
    o=setup("metal")
    rows={}
    for task in SETS:
        n={"A":64,"D":64,"R2":19}.get(task,48)
        e=fixture(n,43,"R1" if task=="Scratch" else task)
        e["feats"][:,13]=(np.arange(n)%5==0)
        if task=="R2":e["feats"][:,10:15]=0.
        e.update(segs=[(3,5),(21,26)],contacts=[(0,1)])
        e["X"]=np.random.default_rng(133).normal(size=(n,10 if task=="D" else 3)).astype("f")
        tr=Unified(o,task,0)
        data=[e,e]
        blocks=[tr.prepare(w) for w in data]
        state=tr.snapshot()
        o.sync(state)
        scores=json.loads(serialize(evaluate(tr,task,data,blocks,state,True)))
        evaluation(task,scores,data)
        if task=="D":require(rank_floor(scores["rows"],data)["below_floor"]==0,"Rank bound")
        trial=dict(seed=0,task=task,evaluation=scores,best=0,trace=[dict(validation=[r["scores"] for r in scores["rows"]])])
        with tempfile.TemporaryDirectory(dir=ROOT/".work/tmp") as tmp:
            f=Path(tmp)
            save_weights(f/"weights.npz",{k:o.numpy(v) for k,v in state.items()})
            rows[task]=replay(o,trial,f,{"test":data,"val":data})
    return dict(author=AUTHOR,synthetic=rows)

def proof():
    from summary import V2,V3,LINEAGE,PUBLIC,C
    from plates import render
    from artwork import check
    from funnel import STAGES
    # Pure layout fixtures. No measured histories or archived labels enter this function.
    g={}
    for i,k in enumerate(LINEAGE):
        g[k]={}
        for n in C["orders"]:
            if k!=V3 and n>32768:continue
            u=n/256
            z=(.16+i*.08)*(u**(1.75 if i<4 else 1.05))
            g[k][str(n)]=dict(ms=z,step_ms=z*4. if n<=1048576 else None,prep_ms=z*.04,peak_bytes=2.e7+u*1.e5,
                  step_peak_bytes=6.e7+u*2.e5 if n<=1048576 else None,combined_bytes=2.e7+u*1.6e5,gross_ms=z*1.04)
    ranking={t:{} for t in SETS}
    for t,keys in (("A",("rmsd",)),("D",("dist",)),("R1",("rmsd","reflected")),("Scratch",("rmsd","reflected")),("R2",("rmsd","bond"))):
        for k in keys:
            ranking[t][k]=dict(values={m:(.24 if k!="rmsd" else 4.)+(12-j)**2*.003 for j,m in enumerate(LINEAGE)},seed_sd=.003)
    xt=C["cadence"]["A"]
    rows=[dict(values=[[x,1.,4.1+.1*np.cos(x*.01+i),.2] for x in xt],best=3) for i in range(3)]
    y=np.linspace(0,35,1024)
    t=dict(forward_ms=1000.,gpu_seconds=.72,cpu_seconds=.058,concurrent_seconds=.012,
           lift_seconds=.23,lift_overlap_seconds=.08,triple_overlap_seconds=.003,preferred_neural=1,gross_ms=1544.)
    table={task:{a+"/"+b:dict(gradient=1.3e-6,output=2.2e-6) for a in ("metal","mlx","cpu")
              for b in ("metal","mlx","cpu") if a!=b} for task in SETS}
    d=dict(grid=g,ranking=ranking,convergence={"A":rows},summary={"A":[dict(readout_ms=.44)]},
       ribbon_path=np.stack([np.cos(y),np.sin(y),.1*y],1),ribbon={k:dict(first=18,last=15,ms=200.,peak_bytes=3.e8) for k in ("32768","131072")},
       contacts={k:dict(group=dict(hits=77,calls=4567,uniform_hits=39.8)) for k in ("R1","Scratch")},
       funnel={k:dict(entry={m:{stage:dict(hits=3214) for stage in STAGES} for m in (V2,V3)}) for k in ("R1","Scratch")},
       timings={n:dict(forward=dict(t,lift_seconds=0.,lift_overlap_seconds=0.,triple_overlap_seconds=0.)) for n in ("1048576","10485760","32768")},
       heterogeneous={k:t for k in ("1048576","10485760","32768")},parity={"initial":table,"fitted":table})
    with tempfile.TemporaryDirectory(dir=ROOT/".work/tmp") as tmp:
        metadata=render(d,tmp,proof=True)
        return check(tmp,metadata,True,True)
