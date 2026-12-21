# (c) 2026 Vlad-Andrei Pomirleanu
"""Seed means for shape, count pooling for contacts, and paired input-cluster sampling."""
import math
from statistics import median,mean,stdev
from pathlib import Path
import numpy as np
from seal import ROOT,verify,require,RUNS
from inputs import AUTHOR,SETS,read
from custody import digest
from checks import DEV
from funnel import STAGES,ALL
from trials import CRITERIA
from storage import load_weights
C=read(CRITERIA)
LINEAGE=C["lineage"]
V2,V3=LINEAGE[-2:]
PUBLIC=[x for x in LINEAGE if x in ("Dense","Pairmixer","Omega-Net","Sigma-Net","Theta-Net",V2,V3)]
SCORES={"A":["rmsd","agreement"],"D":["dist"],"R1":["rmsd","reflected","f1"],
        "Scratch":["rmsd","reflected","f1"],"R2":["rmsd","bond"]}
REPORT=ROOT/"results/theta_v3_measurements.json"

def historical():
    verify()
    p=ROOT.parent/"theta-net-v2"
    source="results/theta_v2_measurements.json"
    h=read(ROOT/"protocol/custody.json")["manifests"]["theta-net-v2"]["sha256"]
    require(h==digest(p/"RELEASE.sha256"),"Historical registration")
    match=[r[:64] for r in (p/"RELEASE.sha256").read_text().splitlines() if Path(r[66:]).as_posix()==source]
    require(match==[digest(p/source)],"Historical scores")
    x=read(p/source)
    require(set(x["grid"])==set(LINEAGE[:-1]),"Lineage roster")
    return x,match[0]

def pool(rows):
    a={k:sum(r[k] for r in rows) for k in ("hits","pairs","calls","fp","eligible","cases","with_hits")}
    h,p,q=[a[k] for k in ("hits","pairs","calls")]
    u=math.fsum(r["uniform_hits"] for r in rows)
    a.update(author=AUTHOR,uniform_hits=u,excess=h-u,f1=2*h/(p+q) if p+q else None,
             precision=h/q if q else None,recall=h/p if p else None,
             uniform_f1=2*u/(p+q) if p+q else None)
    return a

def cluster(results):
    groups=[r["evaluation"]["groups"] for r in results]
    names=[[z["source"] for z in g] for g in groups]
    require(names[0]==names[1]==names[2],"Contact clusters")
    x=np.array([[[r[k] for k in ("hits","pairs","calls","uniform_hits")] for r in g] for g in groups],float)
    settings=C["contacts"]
    keys=np.random.default_rng(settings["cluster_seed"]).integers(0,x.shape[1],(settings["cluster_replicates"],x.shape[1]))
    h,t,c,u=x.sum(0)[keys].sum(1).T
    ci=lambda q:np.quantile(q,[.025,.5,.975]).tolist()
    denom=np.maximum(1,t+c)
    return dict(author=AUTHOR,unique=x.shape[1],replicates=len(h),seed=settings["cluster_seed"],
                micro_f1=ci(2*h/denom),excess_f1=ci(2*(h-u)/denom),excess_hits=ci(h-u),positive=float(np.mean(h>u)))

def row(k):
    return read(RUNS/k/"result.json")

def compact(z):
    samples=z["samples"]
    keys=("gpu_seconds","cpu_seconds","concurrent_seconds","lift_seconds","lift_overlap_seconds","triple_overlap_seconds",
          "spectral_samples","bf16_distance_max","relative_trace_tail","negative_spectral_part",
          "allocated_bytes","device_bytes","tile_visits","tile_allocations","preferred_neural")
    return dict(author=AUTHOR,**{k:median(r["telemetry"][k] for r in samples) for k in keys},
                combined_bytes=z["memory"]["combined_peak"],peak_bytes=z["active_bytes"],
                gross_ms=z["gross_ns"]/1.e6,prep_ms=z["prep_ns"]/1.e6,
                **{k[:-3]+"_ms":z[k]/1.e6 for k in ("optimizer_ns","step_ns","readout_ns","forward_ns") if k in z})

def derive():
    lock=verify()
    old,previous=historical()
    phase=read(ROOT/"results/theta_v3_code_lock/precheck.json")
    out=dict(author=AUTHOR,lock=lock,historical_sha256=previous,qualification=phase["certificates"],
             negatives=phase["negative"],development=phase["development"],checks={},grid={},ribbon={},
             summary={},ranking={},contacts={},funnel={},convergence={},heterogeneous={},timings={},accuracy={})
    out["grid"]={k:{n:dict(author=AUTHOR,**{m:a.get(m) for m in
                    ("ms","step_ms","step_peak_bytes","peak_bytes","prep_ms")}) for n,a in v.items()} for k,v in old["grid"].items()}
    g=out["grid"][V3]={}
    for size in C["orders"]:
        n=str(size)
        r=row("scale_"+n)
        f=compact(r["forward"])
        g[n]=dict(author=AUTHOR,ms=f["forward_ms"],prep_ms=f["prep_ms"],gross_ms=f["gross_ms"],
                  peak_bytes=f["peak_bytes"],combined_bytes=f["combined_bytes"],
                  process_peak=r["process"]["combined_peak"],rank=r["forward"]["rank"])
        out["timings"][n]={"author":AUTHOR,"forward":f}
        if "training" in r:
            t=compact(r["training"])
            g[n].update(step_ms=t["step_ms"],step_peak_bytes=t["peak_bytes"],step_gross_ms=t["gross_ms"],
                        train_combined=t["combined_bytes"],readout_ms=t["readout_ms"])
            out["timings"][n]["training"]=t
        if "heterogeneous" in r:
            out["heterogeneous"][n]=compact(r["heterogeneous"])
    for n in C["ribbons"]:
        r=row("ribbon_"+str(n))
        out["ribbon"][str(n)]=dict(author=AUTHOR,ms=r["fold_ns"]/1.e6,peak_bytes=r["active_bytes"],
             combined_bytes=r["process"]["combined_peak"],boundary=r["recovered"],first=r["first"],last=r["last"],
             energy=r["energy"],selected=r["chosen"])
    path=load_weights(RUNS/"ribbon_131072/ribbon.npz")["X"]
    ix=np.rint(np.linspace(0,len(path)-1,2304)).astype(int)
    out["ribbon_path"]=path[ix].tolist()
    for task in SETS:
        results=[row(f"{task}_{seed}") for seed in C["seeds"]]
        table=out["summary"][task]=[]
        for z in results:
            e=z["evaluation"]
            val=dict(e["mean"],author=AUTHOR,seed=z["seed"],entries=len(e["rows"]),updates=z["updates"],
                     seconds=z["training_ns"]/1.e9,selected=z["best_step"],peak=z["process"]["combined_peak"],
                     readout_ms=median(s["readout_ns"] for s in z["trace"])/1.e6)
            if task=="D":val["certificate"]=z["rank_certificate"]
            if "grouped" in e:
                val["f1"]=e["grouped"]["f1"]
                val["sheets"]=[sum(a["aux"]["sheet"]==s for a in e["rows"]) for s in range(4)]
            table.append(val)
        out["convergence"][task]=[dict(author=AUTHOR,seed=z["seed"],best=z["best"],
             values=[[p["train_ns"]/1.e9,p["metric"],p["validation_rmsd"],p["loss"]] for p in z["trace"]]) for z in results]
        models=LINEAGE if task in ("A","D") else PUBLIC
        scores=out["ranking"][task]={}
        if task in ("R1","Scratch"):
            out["contacts"][task]=dict(author=AUTHOR,entry=pool([z["evaluation"]["contacts"] for z in results]),
              group=pool([z["evaluation"]["grouped"] for z in results]),cluster=cluster(results))
            ff=out["funnel"][task]={}
            for mode in ("entry","group"):
                ff[mode]={V2:{k:dict(old["funnels"][task][mode][k],author=AUTHOR) for k in ALL},
                          V3:{k:pool([z["evaluation"]["funnel"][mode][k] for z in results]) for k in ALL}}
        for field in SCORES[task]:
            values={}
            for model in models[:-1]:
                if field=="f1":v=old["contacts"][task+"_grouped"][model]["f1"]
                elif field in old.get("rankings",{}).get(task,{}):
                    v=old["rankings"][task][field][model]["mean"]
                else:v=mean(q[field] for q in old["groups"]["M4_"+task][model].values())
                values[model]=v
            if field=="f1":values[V3]=out["contacts"][task]["group"]["f1"]
            else:values[V3]=mean(z[field] for z in table)
            sign=1 if field in ("agreement","f1") else -1
            base=values[V3]
            rank=1+sum(v is not None and sign*v>sign*base for v in values.values())
            scores[field]=dict(author=AUTHOR,values=values,rank=rank,models=len(values),
                seed_sd=stdev(z[field] for z in table) if all(z[field] is not None for z in table) else None)
    a=DEV/phase["attempt"]
    out["parity"]={}
    for mode in ("initial","fitted"):
        p=read(a/(mode+".json"))
        matrix=out["parity"][mode]={}
        for z in p["cases"]:
            _,s,b,c=z["label"].split("/")
            family=s.split("-")[0]
            key=b+"/"+c
            rec=matrix.setdefault(family,{}).setdefault(key,dict(author=AUTHOR,output=0.,gradient=0.,cases=0))
            rec.update(output=max(rec["output"],z["max_output"]),gradient=max(rec["gradient"],z["max_gradient"]),cases=rec["cases"]+1)
    out["checks"]=gates(out)
    return out

def gates(out):
    import operator
    d={}
    def test(name,x,op,limit):
        require(name not in d,"Repeated criterion")
        accepted={"<":operator.lt,">":operator.gt,"<=":operator.le,">=":operator.ge,"=":operator.eq}[op](x,limit)
        d[name]=dict(author=AUTHOR,value=x,relation=op,threshold=limit,passed=bool(accepted))
    for task,field,op,limit in [
        ("A","rmsd","<",4.205),("A","agreement",">=",.492),("D","dist","<",.2303),
        ("R1","rmsd","<=",14.95),("R1","reflected","<=",.18),("Scratch","f1",">",.0125),
        ("Scratch","reflected","<",.24),("R2","rmsd","<=",1.152),("R2","bond","<=",.0116)]:
        test(task+"."+field,out["ranking"][task][field]["values"][V3],op,limit)
    for task,field in [("A","rmsd"),("D","dist"),("R1","rmsd"),("Scratch","rmsd"),("Scratch","f1"),("R2","rmsd"),("R2","bond")]:
        test(task+"."+field+".rank",out["ranking"][task][field]["rank"],"=",1)
    test("D.below_floor",sum(row["certificate"]["below_floor"] for row in out["summary"]["D"]),"=",0)
    test("R1.grouped_hits",out["contacts"]["R1"]["group"]["hits"],">=",1)
    test("R1.grouped_excess",out["contacts"]["R1"]["group"]["excess"],">",0)
    test("R1.recruitment",out["funnel"]["R1"]["entry"][V3]["plaques"]["hits"],">",1)
    for key in ("via_plaques","via_weld"):
        test("Scratch."+key,out["funnel"]["Scratch"]["group"][V3][key]["hits"],">",0)
    test("Scratch.cluster_excess",out["contacts"]["Scratch"]["cluster"]["excess_f1"][0],">",0)
    test("Scratch.cluster_f1",out["contacts"]["Scratch"]["cluster"]["micro_f1"][0],">",0)
    for n,key,limit in [(32768,"prep_ms",5.),(32768,"ms",55.),(32768,"step_ms",220.),
         (32768,"step_peak_bytes",450000000),(262144,"step_ms",1800.),(262144,"step_peak_bytes",1300000000),
         (1048576,"ms",2400.),(1048576,"peak_bytes",1800000000),(1048576,"step_peak_bytes",6800000000),
         (10485760,"gross_ms",25000.),(10485760,"combined_bytes",9500000000)]:
        test("scale."+str(n)+"."+key,out["grid"][V3][str(n)][key],"<",limit)
    for n,key,limit in [(32768,"ms",500.),(131072,"ms",2300.),(131072,"peak_bytes",2500000000)]:
        test("ribbon."+str(n)+"."+key,out["ribbon"][str(n)][key],"<",limit)
    test("ribbon.131072.boundary",out["ribbon"]["131072"]["boundary"],"=",1.)
    for n,key,op,goal in [(32768,"ms","<=",35.),(32768,"step_ms","<=",160.),(1048576,"step_peak_bytes","<",2500000000)]:
        test("goal."+str(n)+"."+key,out["grid"][V3][str(n)][key],op,goal)
    for key,limit in (("forward_ms",2400.),("peak_bytes",1800000000)):
        test("heterogeneous.1048576."+key,out["heterogeneous"]["1048576"][key],"<",limit)
    return d
