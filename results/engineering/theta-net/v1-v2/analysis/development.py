# (c) 2026 Vlad-Andrei Pomirleanu
"""Verify the development partition, training groups and paired calibration summaries."""

from pathlib import Path
import math
from inputs import AUTHOR,read,dataset
from grouping import grouped,split_rows
from evidence import require
from protect import digest


def folds(item):
    from calibrate_chains import subset
    out = {}
    for task,variants in item["tasks"].items():
        rows = [r for key in ("train","val") for r in grouped(task,key)]
        by_digest = {r["key"]:r for r in rows}
        require(len(by_digest)==len(rows),"Overlapping calibration groups")
        receipts = [q for q in item["receipts"] if q["task"]==task]
        require([q["fold"] for q in receipts]==[0,1,2,3,4,-1])
        for receipt in receipts:
            training,check = split_rows(rows,receipt["fold"])
            require(receipt["train"]==[r["key"] for r in training] and
                    receipt["check"]==[r["key"] for r in check],"Fold assignment")
            if receipt.get("intensity_groups"):
                require(receipt["intensity_groups"]==receipt["train"],"Independent training controls")
            require(receipt["steps"]==item["steps"] and receipt["seconds"]>0)
            require(len(receipt["state"])==64 and math.isfinite(receipt["prior"]))
        require(set(variants)==set(item["controls"]),"Paired intervention set")
        for key,entry in variants.items():
            items = entry["rows"]
            require(sorted(r["key"] for r in items)==sorted(by_digest))
            for r in items:
                identity = by_digest[r["key"]]
                require(r["fold"]==identity["fold"] and r["n"]==identity["n"])
                require(r["entries"]==len(identity["entries"]))
            for category in ("short","medium","val"):
                sub = [q for q in items if category==("val" if q["fold"]==-1
                        else "short" if q["n"]<=85 else "medium")]
                require(subset(sub)==entry["summary"][category],"Calibration arithmetic")
        out[task] = dict(groups=len(rows),train=sum(r["fold"]>=0 for r in rows),
                         short=sum(r["fold"]>=0 and r["n"]<=85 for r in rows),
                         val=sum(r["fold"]<0 for r in rows),settings=len(variants))
    return out



def fragments(item):
    from fragments import windows,report
    base = read(Path("results/development")/(item["base"]+".json"))
    counts = {}
    for task,record in item["fragments"].items():
        parents = grouped(task)
        expected = {r["key"]:r for r in windows(task,parents)}
        rows = record["rows"]
        require(sorted(r["key"] for r in rows)==sorted(expected),"Fragment coverage")
        receipts = {r["fold"]:r for r in base["receipts"] if r["task"]==task}
        for v in rows:
            ref = expected[v["key"]]
            require(all(v[k]==ref[k] for k in ("parent","start","n","fold")),"Crop position")
            fold = receipts[v["fold"]]
            require(v["parent"] in fold["check"] and v["parent"] not in fold["train"],"Parent fold")
            require(v["fold"]>=0 and len(v["signs"])==2 and all(r["n"]==v["n"] for r in v["signs"]))
            if v["stems"]<3:
                require(v["far"]==0,"Rigid stem count")
        require(report(rows)==record["summary"],"Fragment summary")
        counts[task] = dict(total=len(rows),few=sum(q["stems"]<3 for q in rows))
    return counts

def gauges(item):
    from gauge_study import windows,report
    base = read(Path("results/development")/(item["base"]+".json"))
    counts = {}
    for task,record in item["gauges"].items():
        parents = grouped(task)
        expected = windows(task,parents)
        for side in ("train","val"):
            for r in grouped(task,side):
                expected.append(dict(r,origin="val" if side=="val" else r["side"],
                                     parent=r["key"],start=0,external=0))
        def index(r):
            return tuple(r[k] for k in ("key","parent","start","n","fold","origin","external"))
        rows = record["rows"]
        require(sorted(map(index,rows))==sorted(map(index,expected)),"Signed-volume coverage")
        receipts = {r["fold"]:r for r in base["receipts"] if r["task"]==task}
        for v in rows:
            fold = receipts[v["fold"]]
            require(v["parent"] in fold["check"] and v["parent"] not in fold["train"],"Gauge fold")
            require(len(v["signs"])==2 and all(r["n"]==v["n"] for r in v["signs"]))
            require(v["signs"][0]["polarity"]>=0.>v["signs"][1]["polarity"])
            if "signed_floor" in item["config"]:
                z=v["target"]
                require(set(z)=={"smooth","improper"} and len(z["smooth"])==len(z["improper"])==2)
                require(all(-1<=a<=1 for a in z["smooth"]) and all(0<=a<=1 for a in z["improper"]))
                n=v["signs"][0]["entries"]
                require(all(abs(q*n-round(q*n))<1.e-9 for q in z["improper"]))
            if v["stems"]<3:
                require(v["far"]==0 and v["votes"]["far"]==0.,"Rigid stem count")
        require(report(rows)==record["summary"],"Signed-volume summary")
        counts[task] = dict(total=len(rows),few=sum(q["stems"]<3 for q in rows))
    return counts


def translation(item):
    from gauge_study import windows
    from calibrate_chains import subset
    base = read(Path("results/development")/(item["base"]+".json"))
    counts = {}
    for task,record in item["translation"].items():
        parents = grouped(task)
        expected = windows(task,parents) if task=="R1" else []
        for side in ("train","val"):
            for r in grouped(task,side):
                expected.append(dict(r,origin="val" if side=="val" else r["side"],
                                     parent=r["key"],start=0))
        def index(r):
            return tuple(r[k] for k in ("key","parent","start","n","fold"))
        rows = record["rows"]
        require(sorted(map(index,rows))==sorted(map(index,expected)),"Contour coverage")
        authority = {index(r):r for r in expected}
        receipts = {r["fold"]:r for r in base["receipts"] if r["task"]==task}
        if "response" in record:
            response_controls(item,record,receipts)
        for v in rows:
            fold = receipts[v["fold"]]
            require(v["parent"] in fold["check"] and v["parent"] not in fold["train"],"Contour fold")
            key = authority[index(v)]
            label = key["origin"]
            if label=="window":
                label += "_few" if v["stems"]<3 else "_many"
            require(v["label"]==label and set(v["result"])==set(item["variants"]))
            for q in v["result"].values():
                require(q["key"]==v["key"] and q["entries"]==len(key["entries"]))
                require(q["fold"]==v["fold"] and q["n"]==v["n"])
        summaries = {key:{k:subset([q["result"][k] for q in rows if q["label"]==key])
                         for k in item["variants"]} for key in set(q["label"] for q in rows)}
        require(summaries==record["summary"],"Body translation summaries")
        counts[task] = dict(total=len(rows),settings=len(item["variants"]))
    return counts


def radial(item):
    n = len(dataset("A")["train"])
    require("base" not in item["radial_fits"] and item["training"]==n)
    require(item["pairs"]==1400*n*len(item["states"]))
    for key in item["states"]:
        state = read(Path("results/development")/(key+".json"))
        require(state["task"]=="A" and len(state["state"])==64)
    for fit in item["radial_fits"].values():
        require(len(fit["coefficients"])==fit["cols"] and fit["ridge"]>0 and fit["scale"]>0)
    for case in item["calibration"]:
        require(case["fit"]=="base" or case["fit"] in item["radial_fits"])
        require(set(case["states"])==set(item["states"]))
        for k in ("agreement","rmsd","bond"):
            expect = sum(v[k] for v in case["states"].values())/len(item["states"])
            require(math.isclose(expect,case["mean"][k],rel_tol=1.e-11,abs_tol=1.e-11))
        require(case["merit"]==case["mean"]["agreement"]-.034*case["mean"]["rmsd"])
    return dict(pairs=item["pairs"],fits=len(item["radial_fits"]))



def tile_fields(item):
    require(item["platform"]=="metal" and 0<item["combined"]<=10500000000)
    fields={"X","P","d0","d1","elastic","confidence","chi"}
    extra={"E","order","sheets","clashes","global_chi","log_ratio"}
    out=[]
    for q in item["full_width"]:
        name=q["task"]
        keys=fields|(extra if name=="R1" else set())
        require(name in ("R1","A") and q["n"]==q["sites"] and q["n"]>4096 and q["seed"]==1)
        require(q["reference"]==0 or 4096<q["reference"]<q["n"])
        require(set(q["layout"])==keys and q["layout"]["X"]==[q["n"],3])
        if name=="R1":
            require(q["layout"]["sheets"]==[4,q["n"],3] and q["layout"]["E"]==[4])
        z=q["rows"]
        require([v["width"] for v in z]==[q["reference"],64,2048,4096])
        for v in z:
            require(set(v["bits"])==keys and all(type(t) is int and t>=0 for t in v["bits"].values()))
            require(len(v["signature"])==64 and (v["signature"]==z[0]["signature"])==(sum(v["bits"].values())==0))
        out.append(dict(task=name,order=q["n"],reference=q["reference"],fields=len(keys),
                        changed=sum(sum(v["bits"].values()) for v in z)))
    return out


def tails(item):
    from theta.model import initialize
    w = initialize(0)
    cases = item["partial_leaf"]
    family = item.get("family","A")
    require(family in ("A","R1"))
    keys = {"X","loss","chi","d0","d1","P","elastic","confidence"}
    if family=="R1":
        keys |= {"E","sheets","order","clashes","global_chi","log_ratio"}
    orders = [q["order"] for q in cases]
    require(len(set(orders))==len(cases) and min(orders)>(512 if family=="R1" else 4096))
    require(item["platform"] in ("metal","mlx","cpu"))
    worst = bits = directions = 0
    details = []
    for case in cases:
        require(case["terms"]==sum(v.size for v in w.values()) and case["seed"]==1)
        small=family=="R1" and case["order"]<=2048
        staged=family=="R1" and case["order"]>2048 and item["platform"]=="mlx"
        staged=staged or (family=="A" and case["order"]>8193 and item["platform"]!="cpu")
        small=small or (family=="A" and case["order"]==8193)
        require(case.get("staged_reference",False)==staged)
        require(case.get("reference_width",0) in ((0,32768) if family=="A" and case["order"]>65536 else (0,)))
        require([v["tile_rows"] for v in case["rows"]]==([0] if small else [])+[64,2048,4096])
        require(item.get("combined",0)<=10500000000)
        peak = count = 0
        for row in case["rows"]:
            require(set(row["relative"])==set(w))
            require(set(row["bits"])==keys)
            require(all(type(v) is int and v>=0 for v in row["bits"].values()))
            require(all(math.isfinite(v) and v>=0. for v in row["relative"].values()))
            bits += sum(row["bits"].values())
            peak = max(peak,max(row["relative"].values()))
            count += sum(row["bits"].values())
            worst = max(worst,peak)
            directions += 1
        details.append(dict(order=case["order"],reference=case.get("reference_width",0),
                            staged=staged,directions=len(case["rows"]),changed=count,worst=peak))
    return dict(details=details,combined=item.get("combined"),orders=orders,directions=directions,platform=item["platform"],changed=bits,worst=worst,family=family)


def controls(folder):
    from theta.config import Config
    cfg = Config()
    graph = read(folder/"axes1.json")
    axis, = [v for v in graph["axis_analysis"] if v["dimension"]==6 and v["penalty"]==.1]
    require(tuple(axis["coefficients"])==cfg.axis_rule,"Graph response provenance")
    if cfg.bond_rule:
        tangent = read(folder/"tangent1.json")
        joint, = [v for v in tangent["fits"] if v["cols"]==16 and v["penalty"]==.1]
        require(tuple(joint["coefficients"])==cfg.bond_rule,"Bond response provenance")
        require(tangent["rows"]==len(dataset("R2")["train"])*len(tangent["states"]))
        for key in tangent["states"]:
            require(read(folder/(key+".json"))["task"]=="R2","Bond state provenance")




def frame_study(item):
    import numpy as np
    d=dataset("D")
    a,b=len(d["train"]),len(d["val"])
    cohorts={(i%5,i,len(e["X"])) for i,e in enumerate(d["train"])}
    cohorts.update((-1,i,len(e["X"])) for i,e in enumerate(d["val"]))
    require(item["counts"]==[4,12,24,36] and len(item["powers"])==12)
    for count,experiment in item["spectral_frames"].items():
        require(set(experiment["settings"])=={str(k) for k in range(-1,5)})
        require(all(len(c)==int(count) and all(math.isfinite(x) for x in c)
                    for c in experiment["settings"].values()))
        rows=experiment["rows"]
        require(len(rows)==(a+b)*3)
        require(len(experiment["summary"])==6)
        for k in (96,192,320):
            state=[r for r in rows if r["step"]==k]
            require({(r["split"],r["index"],r["n"]) for r in state}==cohorts)
            for r in state:
                require(len(r["residual"])==len(r["error"])==36)
                require(all(np.isfinite(v) and v>=0 for v in r["error"]+r["residual"]))
                require(r["selected"]==[int(np.argmin(r["residual"][:m])) for m in item["counts"]])
            for which in ("val","fold"):
                group=[r for r in state if (r["split"]==-1)==(which=="val")]
                summary,=[t for t in experiment["summary"] if t["step"]==k and t["split"]==which]
                for src,dst in (("error","errors"),("residual","residual")):
                    measured=np.mean([[r[src][i] for i in r["selected"]] for r in group],0)
                    require(measured.tolist()==summary[dst])
    return dict(training=a,validation=b,settings=len(item["spectral_frames"]))


def seam_study(item):
    mode="seam_support" if "seam_support" in item else "perturbed_modes"
    sizes={}
    for task in ("R1","Scratch"):
        d=item[mode][task]
        rows=d["rows"]
        known={(r["key"],r["fold"],r["n"],"val" if s=="val" else r["side"])
               for s in ("train","val") for r in grouped(task,s)}
        require(len(rows)==len(known))
        require({(r["key"],r["fold"],r["n"],r["side"]) for r in rows}==known)
        sizes[task]=len(rows)
        for side in ("short","medium","val"):
            sub=[r for r in rows if r["side"]==side]
            if mode=="seam_support":
                stats=d["summary"][side]
            else:
                stats=d["tables"][side]["settings"]
                require(set(stats)==set(item["variations"]))
                for j,q in d["tables"][side]["union"].items():
                    require(q=={m:sum(r["union"][j][m] for r in sub) for m in ("hits","calls")})
            for k,v in stats.items():
                require(v=={m:sum(r["support"][k][m] for r in sub) for m in v})
                require(0<=v["hits"]<=v["possible"]<=v["candidates"])
                require(v["hits"]<=v["joined"]<=v["candidates"])
    return sizes


def paired_response(d,folder):
    rows=d.get("tradeoff",d.get("balance"))
    require(rows and len(d["states"])==len(set(d["states"])))
    for key in d["states"]:
        require(read(folder/(key+".json"))["task"]=="A")
    for row in rows:
        require(set(row["by_state"])==set(d["states"]))
        require(set(row["by_size"])=={"64","128","256"})
        for k in ("agreement","rmsd","bond"):
            expected=sum(v[k] for v in row["by_state"].values())/len(d["states"])
            require(math.isclose(expected,row["mean"][k],rel_tol=1.e-11,abs_tol=1.e-11))
    return dict(settings=len(rows),states=len(d["states"]))




def trace_study(d,folder):
    base=d.get("training_failure_control",d.get("training_state"))
    if base:
        ref=read(folder/(base+".json"))
        exc=ref["training_failure"]
        require(exc is not None and ref["task"]==d["task"])
    if "derivatives" in d:
        table=d["derivatives"]
        require(d["state"]==ref["state"] and len(table)==6)
        require(len({tuple(z["engines"]) for z in table})==6)
        for z in table:
            require(len(z["gradients"])==38)
            require(z["passed"]==(max(z["gradients"].values())<1.e-5 and
                                  max(z["outputs"].values())<1.e-5))
        return dict(checks=len(table),failed=sum(not z["passed"] for z in table),
                    gradient=max(max(z["gradients"].values()) for z in table),
                    output=max(max(z["outputs"].values()) for z in table))
    if "nonfinite" in d:
        require(d["case"]==exc["index"] and len(d["nonfinite"])==38)
        require(all(0<=i<224 for i in d["columns"]))
        require(d["nonfinite"]["attend0"]==64*len(d["columns"]))
        return dict(affected=len(d["columns"]),nonfinite=sum(d["nonfinite"].values()))
    exc=d["training_failure"]
    obs=d["observations"]
    require(all(b["ns"]>a["ns"] and b["step"]>a["step"] for a,b in zip(obs,obs[1:])))
    if exc:
        require(0<=exc["index"]<len(dataset(d["task"])["train"]))
        require(exc["step"]==d["steps"] and exc["ns"]==d["ns"]<d["budget"])
        require(exc["compiled"]["value"][0]==exc["plain"]["value"][0]==0)
        require(any(count>0 for count,v in exc["compiled"]["gradients"].values()))
    else:
        require(d["ns"]>=d["budget"] and obs[-1]["step"]==d["steps"])
    return dict(steps=d["steps"],finite=exc is None)


def interventions(d):
    records=[v for case in d["trials"] for v in case["metrics"]]
    require(len(records)==6*len(d["trials"]))
    for case in d["trials"]:
        seq=[tuple(v["pair"]) for v in case["metrics"]]
        require(len(set(seq))==len(seq) and all(a!=b for a,b in seq))
    return dict(directions=len(records),failures=sum(not v["passed"] for v in records))



def seam_controls(item):
    from gauge_study import windows
    out={}
    require(set(item["seam_catalogue"])=={"R1","Scratch"})
    for task,rows in item["seam_catalogue"].items():
        pool=windows(task,grouped(task)) if task=="R1" else []
        for split in ("train","val"):
            for r in grouped(task,split):
                pool.append(dict(r,origin=r["side"] if split=="train" else "val",
                                 start=0,parent=r["key"]))
        keys=("origin","start","parent","key","fold","n")
        require(len(pool)==len(rows))
        for source,q in zip(pool,rows,strict=True):
            require(all(source[k]==q[k] for k in keys))
            require(0<=q["earlier"]<=q["baseline"])
            last=2.
            for v in q["options"]:
                require(.01499<=v["minimum"]<=v["mean"]+1.e-6<=1.0001)
                require(0<=v["common"]<=4 and 0<=v["cost"]<=1.5)
                require(0<=v["removed"] and v["positive"] in (0,1))
                require(v["score"]==v["minimum"]*v["mean"]/(1.+v["cost"])<=last)
                last=v["score"]
        out[task]=dict(groups=len(pool),choices=sum(len(q["options"]) for q in rows))
    return out


def interior(item):
    from interior_ladders import PLANTS
    from statistics import median
    records=item["interior_ladders"]
    expected=[(n,[list(q) for q in rows],seed) for n,rows in PLANTS for seed in (2,11,101)]
    require(len(records)==len(expected))
    total=hits=0
    for v,(n,rows,seed) in zip(records,expected,strict=True):
        require((v["order"],v["ladders"],v["seed"])==(n,rows,seed))
        require(v["span"]==max(j-i for i,j,r in rows) and v["genus"]==0)
        require(v["changed_bytes"]==dict.fromkeys(("p","open","mates","mass","far"),0))
        require(len(v["ns"])==4 and min(v["ns"])>0 and median(v["ns"][1:])*1.e-6==v["median_ms"])
        require(len(v["recovered"])==len(rows))
        for count,(_,_,r) in zip(v["recovered"],rows,strict=True):
            require(type(count) is int and 0<=count<=r)
            total+=r
            hits+=count
    return dict(words=len(records),rungs=total,hits=hits,max_span=max(q["span"] for q in records),
                slowest_ms=max(q["median_ms"] for q in records))


def response_controls(record,table,receipts):
    import numpy as np
    from ribbon_motion import solve
    require([v["fold"] for v in table["response"]]==[0,1,2,3,4,-1])
    for q in table["response"]:
        fold=receipts[q["fold"]]
        require(q["words"]==fold["train"] and q["state"]==fold["state"])
        terms=tuple(np.array(q[k]) for k in ("gram","first","rhs"))
        require(terms[0].shape==terms[1].shape==(30,30) and terms[2].shape==(30,))
        require(all(np.isfinite(v).all() for v in terms))
        for mat in terms[:2]:
            require(np.allclose(mat,mat.T) and np.linalg.eigvalsh(mat)[0]>=-1.e-8)
        require(set(q["coefficients"])==set(record["directions"]))
        for key,args in record["directions"].items():
            require(np.allclose(solve(terms,*args),q["coefficients"][key],rtol=1.e-12,atol=1.e-12))
    require(all((not q) or ((q["rule"] in record["directions"] or (q["rule"]=="" and q["gain"]==0.)) and math.isfinite(q["gain"]))
                for q in record["variants"].values()))


def interval_training(item):
    import numpy as np
    from inputs import signature
    from gauge_study import windows
    from segments import intervals,part,choice
    from calibrate_chains import subset
    obj=item["training_intervals"]
    task=obj["task"]
    seed=obj.get("seed",0)
    period=obj["period"]
    require(type(seed) is int and seed in (0,1,2) and type(period) is int and period>=0)
    parents=grouped(task)
    probes=windows(task,parents)
    authority={r["key"]:r for r in probes}
    rows=obj["windows"]
    require(len(rows)==len(probes) and sorted(q["result"]["key"] for q in rows)==sorted(authority))
    for receipt in item["receipts"]:
        fold=receipt["fold"]
        train,_=split_rows(parents,fold)
        samples=[e for r in train for e in r["entries"]]
        plan=(intervals(task,samples,obj["lengths"],item["grid"]) if period else
              {r["key"]:[] for r in train})
        require(receipt["intervals"]=={k:list(map(list,v)) for k,v in plan.items()})
        derived={signature(part(r["entries"][0],s),task) for r in train for s in plan[r["key"]]}
        require(not derived.intersection(receipt["check"]))
        keys=[signature(e,task) for e in samples]
        counts={str(k):0 for k in (0,*obj["lengths"])}
        for j,index in enumerate(np.random.default_rng(seed).integers(len(keys),size=item["steps"])):
            span=choice(index,j,plan,keys[index],obj["period"])
            counts[str(span[1] if span else 0)]+=1
        require(receipt["histogram"]==counts)
        for q in rows:
            v=q["result"]
            if v["fold"]!=fold:
                continue
            r=authority[v["key"]]
            require(q["parent"]==r["parent"] and q["start"]==r["start"] and r["fold"]==fold)
            require(q["parent"] in receipt["check"] and v["key"] not in derived)
    test={k:subset([q["result"] for q in rows if k==("few" if q["result"]["rigid"]<3 else "many")])
          for k in ("few","many")}
    require(test==obj["summary"])
    return dict(words=len(parents),probes=len(probes),period=obj["period"],seed=seed)


def limits():
    """Reconcile the guard samples of the interrupted development runs."""
    from hashlib import sha256
    import re
    record=read(Path("protocol/limits.json"))
    require(record["scope"]=="development" and record["author"]==AUTHOR)
    require(record["limit"]==10500000000 and record["check_interval_ms"]==5 and record["charge_usd"]==0)
    expected={"packed01":10714600512,"ritile1":10530108458,"trace01":10506548473,"v2mlx0":10545982539}
    require([q["tag"] for q in record["aborts"]]==sorted(expected))
    for q in record["aborts"]:
        require(q["combined"]==q["active_cache"]+q["rss"]==expected[q["tag"]])
        require(q["excess"]==q["combined"]-record["limit"]>0)
        require(q["line"]==f'Memory guard: active+cache={q["active_cache"]}, rss={q["rss"]}')
        require(re.fullmatch(r"[a-f0-9]{64}",q["source_sha256"]))
        src=Path(".cache")/(q["tag"]+".log")
        if src.exists():
            require(sha256(src.read_bytes()).hexdigest()==q["source_sha256"] and q["line"] in src.read_text())
    return record


def pivots(item):
    import numpy as np
    from pivot_sensitivity import design,select
    plan=[(a,b,s) for a,b in ((0.,.002),(.1,.002),(.5,.002),(1.,.002),(0.,.02))
          for s in (103,107,109,113,127)]
    if "secondary_pivots" in item:
        plan=[(0.,.002,s) for s in (range(2003,2131) if item.get("confirmation") else range(1009,1073))]
        rows=item["secondary_pivots"]
    else:
        rows=item["pivot_sensitivity"]
    require([(r["leakage"],r["noise"],r["seed"]) for r in rows]==plan,"Pivot schedule")
    for r in rows:
        g,x,ids,face=design(r["seed"])
        x[face]*=np.float32(r["leakage"])
        _,piv,lp,support=select(g,x,ids)
        require(r["order"]==2048 and r["global_anchors"]==piv.tolist() and r["leaf_anchors"]==lp.tolist())
        require(len(set(piv)|set(lp.ravel())|set(support.ravel()))==8+32*52)
        require(r["global_interface"]==int(face[piv].sum()) and r["local_interface"]==int(face[lp].sum()))
        require(r["same_mask"]["two_level"]==r["same_slots"]["two_level"])
        for key in ("same_mask","same_slots"):
            v=r[key]
            require(v["seed"]==r["seed"] and v["order"]==2048)
            require(v["flat"]>0 and v["two_level"]>0 and v["ratio"]==v["flat"]/v["two_level"])
            require(len(v["scaled_inner_products"])==6 and np.isfinite(v["scaled_inner_products"]).all())
            require(0<=v["interpolation"]<1.e-5 and 0<=v["contracted"]<1.e-5)
    if "secondary_pivots" in item:
        def measures(k):
            values=np.array([v[k]["ratio"] for v in rows])
            return dict(minimum=float(values.min()),median=float(np.median(values)),
                        peak=float(values.max()),passed=int((values>=2.5).sum()),count=len(rows))
        return {k:measures(k) for k in ("same_mask","same_slots")}
    return {k:[min(v[k]["ratio"] for v in rows[i:i+5]) for i in range(0,len(rows),5)]
            for k in ("same_mask","same_slots")}


def wordstudy(item):
    from statistics import median
    from words import planted
    from theta.partition import inside
    from theta.ribbon import decompose
    from compare import signature
    import numpy as np
    raw=item["word_sensitivity"]
    require(0<item["combined"]<=10500000000)
    require([(r["order"],r["seed"]) for r in raw]==[(n,s) for n in (30000,32768) for s in range(24)])
    for r in raw:
        n,seed=r["order"],r["seed"]
        word=planted(n,seed)
        require(r["word"]==signature({"feats":word["feats"]}))
        require(len(r["output"])==64 and r["initialization"]==seed%3 and r["slots"]==16)
        part=inside(word["feats"].argmax(1))
        require(r["first"]==int((part.mates[:18]==n-55-np.arange(18)).sum()))
        require(r["last"]==int((part.mates[-15:]==n-40-np.arange(15)).sum()))
        require(r["genus"]==int(decompose(part.mates).genus)==0)
        t=r["sheet"]
        require(t in range(4) and r["peak"]>0 and r["ns"]>0)
        require(len(r["bracket"])==len(r["clashes"])==len(r["distances"])==4)
        require(all(0<=a<=v<=b for (a,b),v in zip(r["bracket"],r["clashes"],strict=True)))
        require(all(0<=v and math.isfinite(v) for v in r["distances"]))
        require(r["contact"]==(r["distances"][t]<8.) and r["clash_fraction"]==r["clashes"][t]/n)
        require(r["pair_fraction"]==r["clashes"][t]/((n-1)*(n-2)/2))
    def summary(rows):
        return dict(words=len(rows),first=sum(r["first"] for r in rows),last=sum(r["last"] for r in rows),
                    selected=sum(r["contact"] for r in rows),
                    maximum=max(r["distances"][r["sheet"]] for r in rows),
                    all_sheets=sum(sum(x<8. for x in r["distances"]) for r in rows),
                    max_clash=max(r["clash_fraction"] for r in rows),
                    passing=sum(r["clash_fraction"]<.001 for r in rows),
                    median_ms=median(r["ns"] for r in rows)*1.e-6,slowest_ms=max(r["ns"] for r in rows)*1.e-6,
                    peak=max(r["peak"] for r in rows),frozen=sum(a==b for r in rows for a,b in r["bracket"]))
    return {str(n):summary([q for q in raw if q["order"]==n]) for n in (30000,32768)}


def screening(item,folder):
    import numpy as np
    from collections import Counter
    from itertools import product
    obj=item["screened_elastic"]
    reference=read(folder/(obj["fit"]+".json"))["elastic_projection"]
    sizes=Counter(str(len(e["X"])) for e in dataset("A")["val"])
    plan=[(0,0.,0.,0),*product((3,9,15,24),(4.,7.),(0.,.04,.08),(3,6,12))]
    rows=obj["records"]
    require([tuple(q["fields"]) for q in rows]==plan and obj["seconds"]>0.)
    for q in rows:
        require(set(q["order"])==set(sizes) and set(q["states"])==set(reference["controls"]))
        z=q["mean"]
        for k in ("rmsd","agreement","mae","bond"):
            require(abs(np.mean([v[k] for v in q["states"].values()])-z[k])<1.e-10)
            require(abs(sum(sizes[j]*v[k] for j,v in q["order"].items())/sum(sizes.values())-z[k])<1.e-10)
        require(z["rmsd"]>0. and 0<=z["agreement"]<=1 and q["merit"]==z["agreement"]-.034*z["rmsd"])
    require(np.allclose([rows[0]["mean"][k] for k in ("rmsd","agreement")],
                        reference["scores"][0]["mean"],atol=1.e-12,rtol=0.))
    best=max(rows,key=lambda q:q["merit"])
    return dict(control=rows[0]["merit"],merit=best["merit"],choice=best["fields"])


def elastic_validation(item):
    import numpy as np
    from itertools import product
    obj=item["elastic_projection"]
    names=obj["controls"]
    require(obj["seconds"]>0 and len(set(names))==len(names))
    for k in names:
        ref=read(Path("results/development")/(k+".json"))
        require(ref["task"]=="A" and ref["split"]=="train/val" and len(ref["state"])==64)
    inputs=dataset("A")
    require(obj["rows"]==len(names)*len(inputs["train"]) and obj["cases"]==len(inputs["val"]))
    plan=[(0,0.,0.),*product((3,9,15,20,24),(.002,.03),(0.,.20,1.,4.))]
    trials=obj["scores"]
    require([(v["width"],v["ridge"],v["local"]) for v in trials]==plan)
    for v in trials:
        require(set(v["validation"])==set(names))
        a=np.array([[v["validation"][k][field] for field in ("rmsd","agreement")] for k in names])
        require((a[:,0]>0).all() and (a[:,1]>=0).all() and (a[:,1]<=1).all())
        require(np.allclose(a.mean(0),v["mean"],atol=1.e-12,rtol=0.))
        x,g=v["mean"]
        require(v["merit"]==g-.034*x)
        require(len(v["coefficients"])==v["width"] and np.isfinite(v["coefficients"]).all())
    return dict(control=trials[0]["mean"],best=max(trials,key=lambda v:v["merit"])["mean"])


def tile_coverage(review):
    """Check all short final leaves, two ribbon orders and the full-width graph controls."""
    reports=[]
    for stem,family,orders in (("tails4","A",list(range(4097,4160))),("ritile3","R1",[4097,4160])):
        for backend in ("metal","mlx","cpu"):
            key=stem+backend
            r=review[key]["stream"]
            require(r["orders"]==orders and r["family"]==family and r["platform"]==backend)
            require(r["directions"]==3*len(orders) and all(t["reference"]==0 for t in r["details"]))
            require(r["changed"]==0 and r["worst"]<1.e-6 and 0<r["combined"]<=10500000000,
                    "Partial interval control")
            reports.append(dict(record=key,backend=backend,family=family,orders=len(orders),
                                comparisons=r["directions"],bits=r["changed"],gradient=r["worst"],
                                bytes=r["combined"]))
    for label,orders in (("longtiles11",[4097,8193,12288]),("longtiles12",[32768,65536]),
                         ("longtiles14",[98304]),("longtiles15",[131072])):
        v=review[label]["stream"]
        require(v["orders"]==orders and v["platform"]=="metal" and v["family"]=="A")
        require(all(q["reference"]==0 for q in v["details"]))
        require(v["changed"]==0 and v["worst"]<1.e-6,"Full-width control")
    u=review["width1"]["outputs"]
    require([(r["task"],r["order"],r["reference"],r["fields"],r["changed"]) for r in u]==[
            ("R1",30000,0,13,0),("R1",32768,0,13,0),("A",262144,16384,7,0)])
    return reports


def study():
    limits()
    folder = Path("results/development")
    controls(folder)
    review = {}
    for p in sorted(folder.glob("*.json")):
        d = read(p)
        key = p.stem
        require(d["author"]==AUTHOR and d["experiment"]==key and d["host"]=="local")
        require(d["charge_usd"]==0 and d["network_disabled"] and d["split"]=="train/val")
        require(len(d["source"])==64 and d["rss"]<=10500000000)
        summary = dict(source=d["source"],sha256=digest(p))
        if "receipts" in d:
            summary.update(groups=folds(d),steps=d["steps"],base=d["base"])
            if "training_intervals" in d:
                summary["intervals"]=interval_training(d)
            if d["base"]:
                base = read(folder/(d["base"]+".json"))
                require({(q["task"],q["fold"],q["state"]) for q in d["receipts"]}<=
                        {(q["task"],q["fold"],q["state"]) for q in base["receipts"]})
        elif "development_scaling" in d:
            from scale_audit import reconstruct
            from records import slopes
            from register import THETA,criteria
            setup = criteria()
            chart = reconstruct(d["development_scaling"],setup)
            require(chart==d["curves"],"Development graph clocks")
            require(slopes({THETA:chart},setup["slope_min"])[THETA]==d["slopes"],"Scaling regression")
            summary.update(graph_orders=len(chart),ribbon_orders=len(d["ribbons"]))
        elif "parent_intervals" in d:
            from paired_folds import compare
            x=d["parent_intervals"]
            require(x==compare(x["task"],x["first"],x["second"],list(x["settings"])))
            summary.update(paired_parents=len(x["settings"]),draws=x["draws"])
        elif "pivot_sensitivity" in d or "secondary_pivots" in d:
            summary.update(pivot_study=pivots(d))
        elif "seam_catalogue" in d:
            summary.update(seam_inventory=seam_controls(d))
        elif "interior_ladders" in d:
            summary.update(interior=interior(d))
        elif "spectral_frames" in d:
            summary.update(frames=frame_study(d))
        elif "seam_support" in d or "perturbed_modes" in d:
            summary.update(seam_groups=seam_study(d))
        elif "tradeoff" in d or "balance" in d:
            summary.update(validation=paired_response(d,folder))
        elif "word_sensitivity" in d:
            summary.update(words=wordstudy(d))
        elif "screened_elastic" in d:
            summary.update(screening=screening(d,folder))
        elif "elastic_projection" in d:
            summary.update(projection=elastic_validation(d))
        elif "full_width" in d:
            summary.update(outputs=tile_fields(d))
        elif "partial_leaf" in d:
            summary.update(stream=tails(d))
        elif "translation" in d:
            summary.update(translation=translation(d),base=d["base"])
        elif "radial_fits" in d:
            summary.update(radial=radial(d))
        elif "gauges" in d:
            summary.update(gauges=gauges(d),base=d["base"])
        elif "fragments" in d:
            summary.update(fragments=fragments(d),base=d["base"])
        elif "trace" in d:
            trace = d["trace"]
            require(d["ns"]>=d["budget_ns"] and trace[-1]["step"]==d["steps"])
            best = max(trace,key=lambda z:z["selection"])
            require(best["step"]==d["selected"],"Development checkpoint")
            require(all(a["step"]<b["step"] and a["ns"]<b["ns"] for a,b in zip(trace,trace[1:])))
            summary.update(task=d["task"],best=best,steps=d["steps"],ns=d["ns"])
        elif "trials" in d:
            summary.update(interventions(d))
        elif "training_failure" in d or "training_failure_control" in d or "nonfinite" in d:
            summary.update(diagnostic=trace_study(d,folder))
        review[key] = summary
    require(all(set(dataset(t))=={"train","val"} for t in ("A","R1","D","Scratch","R2")))
    return review
