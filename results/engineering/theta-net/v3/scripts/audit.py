# (c) 2026 Vlad-Andrei Pomirleanu
"""Reconstruct scores, traces and allocation accounts from the frozen observations."""
from collections import Counter
import itertools,json,math
from statistics import median
import numpy as np
from seal import ROOT,RUNS,require,verify,assignments
from custody import digest
from checks import memory,valid_hash,positive
from inputs import read,AUTHOR,SETS,dataset,signature
from storage import array_digest,load_weights,signature as state_id
from evaluation import score_one,group_by_input,contact_table,class_summary
from trials import CRITERIA,selection,score_selection,rate,cadence,rank_floor
from words import planted
from scaling import MULTI,SEED
from funnel import inventory
from theta3.config import Config

def stream(t,n,ane=False):
    tiles=(n+4095)//4096
    require(t["author"]==AUTHOR and t["tile_visits"]==tiles*2 and t["tile_allocations"]==0 and
            t["arena_bytes"]==33554432 and t["device_bytes"]>=t["planned_bytes"]>=33554432,"Tile lifetime")
    require(t["spectral_samples"]==tiles and 0<=t["relative_trace_tail"]<=1 and
            0<=t["negative_spectral_part"]<.0001 and t["bf16_distance_max"]>0,"Spectral samples")
    require(t["seconds"]>0 and t["prep_seconds"]>0 and t["gpu_seconds"]>0 and t["cpu_seconds"]>=0 and
            0<=t["concurrent_seconds"]<=min(t["gpu_seconds"],t["cpu_seconds"])+1.e-6,"Engine intervals")
    require(0<=t["triple_overlap_seconds"]<=min(t["lift_overlap_seconds"],t["concurrent_seconds"])+1.e-6
            and 0<=t["lift_overlap_seconds"]<=min(t["gpu_seconds"],t["lift_seconds"])+1.e-6,"Pointwise intervals")
    require((t["lift_seconds"]>0)==ane and (ane or t["preferred_neural"]==0),"Pointwise branch")

def check_scale_mode(r,n,train=False,ane=False):
    memory(r["memory"])
    require(r["n"]==n and r["rank"]==(16 if n>1048576 else 64) and r["tiles"]==(n+4095)//4096,"Order")
    require(len(r["samples"])==3,"Repetitions")
    samples=[r["warmup"],*r["samples"]]
    if train:
        require(r["steps"]==len(samples)==4 and valid_hash(r["target"]) and r["params"]==748160 and
                len(set(a["weights"] for a in samples))==4 and positive(r["setup_ns"]),"Optimizer")
        fields=["prep_ns","optimizer_ns","step_ns","readout_ns","gross_ns"]
    else:
        require(r["ane"] is ane and r["repeat_mismatches"]==0 and r["finite"]==n and
                positive(r["arena_setup_ns"]),"Forward")
        fields=["prep_ns","forward_ns","gross_ns"]
    for i,a in enumerate(samples):
        require(i==a["rep"] and a["finite"]==n and valid_hash(a["coordinates"]) and
                all(positive(a[k]) for k in fields),"Timing sample")
        require(a["active_bytes"]>=a["telemetry"]["device_bytes"] and
                a["active_bytes"]<9500000000,"Device allocation")
        stream(a["telemetry"],n,ane)
        if train:
            require(a["step_ns"]==a["optimizer_ns"]+a["readout_ns"] and
                    a["gross_ns"]==a["step_ns"]+a["prep_ns"] and
                    valid_hash(a["weights"]) and valid_hash(a["cotangent"]) and math.isfinite(a["loss"]),"Supervised timing")
        else:
            require(a["coordinates"]==r["coordinates"] and
                    a["gross_ns"]==a["forward_ns"]+a["prep_ns"],"Inference replay")
    require(max(a["active_bytes"] for a in samples)==r["active_bytes"],"Peak")
    require(all(r[k]==median(a[k] for a in r["samples"]) for k in fields),"Median timing")

def check_scale(r,n,ane):
    require(r["n"]==n and r["seed"]==SEED,"Scale seed")
    check_scale_mode(r["forward"],n)
    require(("training" in r)==(n<=1048576) and ("heterogeneous" in r)==(ane and n in MULTI),"Scale modes")
    if n<=1048576:check_scale_mode(r["training"],n,True)
    if ane and n in MULTI:check_scale_mode(r["heterogeneous"],n,ane=True)

def check_ribbon(r,n,y):
    memory(r["memory"])
    require(r["n"]==n and r["seed"]==42 and r["finite"]==n and
            r["letters"]==array_digest(planted(n)["feats"].argmax(1)),"Ribbon seed")
    require(y["sheets"].shape==(4,n,3) and y["X"].shape==(n,3) and y["E"].shape==(4,)
            and y["pairs"].shape==(3,2) and y["mates"].shape==(n,),"Sheet dimensions")
    require(array_digest(y["X"])==r["coordinates"] and r["digest"]==state_id(y) and
            r["chosen"]==int(y["E"].argmin()) and r["energy"]==y["E"].tolist() and
            y["collisions"].tolist()==r["collisions"] and
            np.array_equal(y["X"],y["sheets"][r["chosen"]]),"Energy minimum")
    m=y["mates"]
    live=np.flatnonzero(m>=0)
    require(m.min()>=-1 and m.max()<n and np.array_equal(m[m[live]],live) and
            not np.any(m[live]==live),"Pair involution")
    require(r["first"]==int(np.sum(m[:18]==n-55-np.arange(18))) and
            r["last"]==int(np.sum(m[-15:]==n-40-np.arange(15))) and
            r["recovered"]==(r["first"]+r["last"])/33,"Boundary witnesses")
    require(len(r["samples"])==3 and r["fold_ns"]==median(t["fold_ns"] for t in r["samples"]),"Fold sampling")
    for j,t in enumerate([r["warmup"],*r["samples"]]):
        require(t["rep"]==j and t["digest"]==r["digest"] and positive(t["fold_ns"]),"Repeated sheet")
        stream(t["telemetry"],n)
    require(max(t["active_bytes"] for t in [r["warmup"],*r["samples"]])==r["active_bytes"],"Fold peak")

def trace(r,c,train,val):
    task=r["task"]
    key=c["selection"][task]
    budget=c["budgets"][task]*10**9
    require(r["budget_ns"]==budget and r["criterion"]==key and r["params"]==c["trainable"] and
            r["updates"]==len(r["steps"])>0 and r["method"]==c["name"] and positive(r["prep_ns"]),"Training design")
    rng=np.random.default_rng(r["seed"])
    plan=None
    if task=="R1" and Config().window_period:
        from segments import intervals,choice
        cfg=Config()
        plan=intervals(task,train,cfg.window_sizes,cfg.window_rule)
        parents=[signature(e,task) for e in train]
        counts={str(k):0 for k in (0,*cfg.window_sizes)}
        require(r["intervals"]["plan"]==json.loads(json.dumps(plan)),"Window plan")
    elapsed=0
    j=0
    limit=cadence(task,0,budget)
    for i,(index,ns,lr) in enumerate(r["steps"]):
        require(index==int(rng.integers(len(train))) and positive(ns) and elapsed<budget,"Update ordering")
        require(lr==rate(i+1,elapsed,budget,c["optimizer"],task),"Learning rate")
        if plan is not None:
            span=choice(index,i,plan,parents[index],cfg.window_period)
            counts[str(span[1] if span else 0)]+=1
        elapsed+=ns
        if elapsed>=limit:
            q=r["trace"][j]
            require(q["step"]==i+1 and q["train_ns"]==elapsed and positive(q["readout_ns"]) and
                    len(q["validation"])==len(val) and math.isfinite(q["loss"]),"Validation boundary")
            values=[score_selection(x,key) for x in q["validation"]]
            require(q["values"]==values and q["metric"]==float(np.mean(values)),"Checkpoint objective")
            expected=None if task=="D" else float(np.mean([x["rmsd"] for x in q["validation"]]))
            require(q["validation_rmsd"]==expected,"Validation mean")
            limit=cadence(task,elapsed,budget)
            j+=1
    if plan is not None:require(counts==r["intervals"]["counts"],"Window counts")
    require(j==len(r["trace"]) and r["training_ns"]==elapsed>=budget and
            r["step_mean_ms"]==elapsed/len(r["steps"])/1.e6 and positive(r["peak_bytes"]),"Budget")
    best=selection(r["trace"],key)
    require(best==r["best"] and r["best_step"]==r["trace"][best]["step"],"Selected checkpoint")

def evaluation(task,table,data):
    rows=table["rows"]
    for row,e in zip(rows,data,strict=True):
        x=np.asarray(row["coordinates"],dtype=np.float64)
        require(row["author"]==AUTHOR and row["source"]==signature(e,task) and row["n"]==len(x) and
                positive(row["ns"]) and row["scores"]==score_one(task,x,e),"Coordinate score")
        if "energy" in row["aux"]:
            u=row["aux"]
            require(u["sheet"]==int(np.argmin(u["energy"])) and np.isfinite(u["energy"]).all(),"Chosen sheet")
    require(table["mean"]==class_summary(rows),"Aggregate")
    if task in ("R1","Scratch","R2"):
        require(table["contacts"]==contact_table([r["scores"] for r in rows]),"Contact control")
    if task in ("R1","Scratch"):
        groups=group_by_input(task,rows,data)
        require(groups==table["groups"] and contact_table(groups)==table["grouped"] and
                inventory(rows,data)==table["funnel"],"Contact funnel")

def check_trial(r,c,path,data):
    from theta3.model import initialize
    a=load_weights(path/"weights.npz")
    w=initialize(r["seed"])
    require(r["weights"]==digest(path/"weights.npz") and set(a)==set(w) and
        all(a[k].shape==w[k].shape and a[k].dtype==np.float32 for k in a),"Parameter checkpoint")
    require(r["split"]=="test","Held-out partition")
    trace(r,c,data["train"],data["val"])
    task=r["task"]
    evaluation(task,r["evaluation"],data["test"])
    if task=="D":
        require(r["rank_certificate"]==rank_floor(r["evaluation"]["rows"],data["test"]),"Rank five bound")
    elif task in ("R1","Scratch"):
        v=r["evaluation"]
        require(len(v["groups"])==c["contacts"][task+"_distinct"],"Distinct inputs")
        if task=="R1":
            require(v["contacts"]["pairs"]==c["contacts"]["R1_entry_truth"] and
                    v["grouped"]["pairs"]==c["contacts"]["R1_group_truth"],"R1 truth counts")

def inspect(replay=False,selector=None):
    from run_locked import schedule
    from trials import replay as replay_fit
    from scaling import inference,ribbon
    from omega.runtime import setup
    from omega import guards
    root=verify()
    plan=read(RUNS/"schedule.json")
    c=read(CRITERIA)
    done=read(RUNS/"complete.json")
    jobs=schedule()
    require(plan["jobs"]==jobs and set(done["jobs"])==set(jobs) and len(jobs)==40 and
            plan["lock"]==root==done["lock"] and not done["failures"] and plan["ane"] is True,"Locked roster")
    require(read(RUNS/"inputs.json")==assignments(),"Input digests")
    memory(done["process"])
    previous=plan["time_ns"]
    data=None
    summaries=[]
    last_task=None
    for j,key in enumerate(jobs):
        path=RUNS/key
        entry=done["jobs"][key]
        require(entry["returncode"]==0 and digest(path/"result.json")==entry["digest"],"Result provenance "+key)
        receipt,r=[read(path/(name+".json")) for name in ("start","result")]
        require(receipt["job"]==r["job"]==key and receipt["index"]==j and receipt["lock"]==r["lock"]==root and
                previous<=receipt["time_ns"]==r["start_ns"]<=r["end_ns"]<=entry["finish_ns"]<=done["time_ns"],"Job chronology")
        previous=entry["finish_ns"]
        require(r["platform"]["backend"]=="mlx" and "M4 Pro" in r["platform"]["device"],"Platform")
        memory(r["process"])
        name,index=key.rsplit("_",1)
        n=int(index)
        use=replay and (selector is None or key==selector)
        if use:o=setup("metal")
        brief=dict(author=AUTHOR,job=key,digest=entry["digest"],combined_peak=r["process"]["combined_peak"])
        if name=="scale":
            check_scale(r,n,plan["ane"])
            if use:
                for k,ane in (("forward",False),("heterogeneous",True)):
                    if k in r:
                        require(inference(o,n,ane,replay=True)==r[k]["coordinates"],"Coordinate digest "+key)
                        brief[k]=n
        elif name=="ribbon":
            check_ribbon(r,n,load_weights(path/"ribbon.npz"))
            if use:
                require(ribbon(o,n,replay=True)==r["digest"],"Four-sheet digest "+key)
                brief["ribbon"]=n
        else:
            if last_task!=name:
                data=dataset(name,include_test=True)
                last_task=name
            require(name==r["task"] and n==r["seed"],"Task and seed")
            check_trial(r,c,path,data)
            if use:brief["restored"]=replay_fit(o,r,path,data)
        summaries.append(brief)
        guards.charge()
        print("Verified",key,flush=True)
    require(verify()==root,"Frozen source coverage")
    return summaries
