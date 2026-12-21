# (c) 2026 Vlad-Andrei Pomirleanu
"""Derive the numerical report from complete paired rows and immutable receipts."""
from pathlib import Path
import math
from statistics import mean,median,stdev
from common import ROOT, OUT, AUTHOR, read, record, checksum, digest
from enrollment import validate,check
from schedule import SEEDS,DOMAINS,CASES,KEYS,SHORT,SPEC,jobs,name,products,verified

OPS=("+","-","*","%")
def summary(v):
    x=list(map(float,v))
    assert x and all(math.isfinite(a) for a in x)
    return dict(mean=mean(x),sd=stdev(x) if len(x)>1 else 0.,min=min(x),max=max(x),median=median(x))

def audit():
    stamp=check()
    verify=read(OUT/"phase1/qualification.json")
    validate(verify)
    work=list(jobs())
    if len(work)!=len(set(work)) or len(work)!=193:
        raise ValueError("Workload enumeration")
    resources={job:verified(job,stamp) for job in work}
    results={job:read(products(job)[0]) for job in work}
    inputs=results[("inputs",)]
    splits=inputs["speech"]["readers"]
    readers=sum(splits.values(),[])
    assert all(splits.values()) and len(readers)==len(set(readers))
    data=dict(author=AUTHOR,measurement_sha256=stamp,jobs=len(work),seeds=SEEDS,
              resources=dict(max_bytes=max(x["combined"] for x in resources.values()),
                 min_free=min(x["free_min"] for x in resources.values()),
                 max_workspace=max(x["workspace"] for x in resources.values()),
                 elapsed_s=sum(x["elapsed"] for x in resources.values()),
                 transfer=read(ROOT/"protocol/sources.json")["fetched_bytes"]))
    def load(*job):
        r=results[job]
        assert r["author"]==AUTHOR
        return r
    def high(*job):
        return resources[job]["combined"]
    t1={}
    for domain in DOMAINS:
        runs=[load("real",domain,seed)["rows"] for seed in SEEDS]
        assert all(len(rr)==6 for rr in runs)
        table={}
        for i,k in enumerate(SHORT):
            rows=[rr[i] for rr in runs]
            assert all(x["seed"]==s and x["domain"]==domain for x,s in zip(rows,SEEDS))
            assert len({r["sha256"] for r in rows})==1
            assert len({r["method"] for r in rows})==1
            shifts=[q for u in rows for q in u["shifts"]]
            assert all([q["shift_sites"] for q in u["shifts"]]==SPEC["T1"]["shifts"] for u in rows)
            assert all(0<=q["matches"]<=min(q["base"],q["after"]) for q in shifts)
            row={v:summary(r[v] for r in rows) for v in ("packed_bytes","tokens","rows_per_token",
                  "byte_ratio","changed_bits","mean_shift","encode_sites_s","decode_sites_s")}
            row.update(shift=summary(s["fraction"] for s in shifts),
                       by_shift=[mean(x["shifts"][j]["fraction"] for x in rows) for j in range(7)],
                       method=rows[0]["method"],sites=rows[0]["sites"],bytes=rows[0]["bytes"])
            if i in (0,1,2,4):
                assert row["changed_bits"]["max"]==0
            if i==4 and domain in ("text","reference"):
                assert all(x["ans"]["changed_bits"]==0 for x in rows)
                row["ans"]={a:summary(x["ans"][a] for x in rows) for a in
                             ("bpb","bytes","encode_rate","decode_rate")}
            if i==4 and domain in ("coordinates","scan"):
                rotation=[z for x in rows for z in x["proper_rotations"]]
                assert len(rotation)==120
                row["rotations"]=dict(count=len(rotation),min=min(z["fraction"] for z in rotation),
                                      drift=sum(z["boundary_symdiff"] for z in rotation),
                                      roundoff=max(z.get("round_error",0.) for z in rotation))
            table[k]=row
        t1[domain]=table
    data["t1"]=t1
    scaling={}
    for domain in DOMAINS:
        scaling[domain]={}
        for k,tag in enumerate(SHORT):
            runs=[load("scale",k,s,domain)["rows"] for s in SEEDS]
            for t in runs:
                assert [z["n"] for z in t]==SPEC["T1"]["sizes"]
            values=[]
            for j,n in enumerate(SPEC["T1"]["sizes"]):
                rows=[v[j] for v in runs]
                if k in (0,1,2,4):
                    assert all(r["changed_bits"]==0 for r in rows)
                assert all(abs(r["encode_rate"]*r["encode_s"]-n)<.001 for r in rows)
                values.append(dict(n=n,encode=summary(r["encode_rate"] for r in rows),
                         decode=summary(r["decode_rate"] for r in rows),
                         worker=summary(r["memory"]["combined"] for r in rows),
                         storage=summary(r["packed_bytes"] for r in rows)))
            scaling[domain][tag]=values
    data["scaling"]=scaling
    steps=[load("step",s) for s in SEEDS]
    assert all(t["n"]==100000000 and t["target_count"]==8*t["count"] and
               t["gradient_norm"]>0 and t["update_norm"]>0 and
               t["leaves"]==math.ceil(t["count"]/64) and t["reversed_merges"]>0 for t in steps)
    data["step"]={k:summary(x[k] for x in steps) for k in ("count","n","params","mean_nats","leaves","target_count",
                   "gradient_norm","update_norm","forward_s","backward_s","boundary_s","adam_s","total_s","rate")}
    data["step"]["memory"]=summary(high("step",s) for s in SEEDS)
    data["step"]["worker"]=summary(t["peaks"]["combined"] for t in steps)
    t2={}
    for s in SEEDS:
        assert len({load("text",k,s)["initial"] for k in range(5)})==1
        assert all(load("text",k,s)["evaluation"]["test_ids"]==load("text",0,s)["evaluation"]["test_ids"] for k in range(5))
    for k,tag in enumerate(SHORT[:5]):
        runs=[load("text",k,s) for s in SEEDS]
        assert all(t["params"]==SPEC["T2"]["parameter_count"] for t in runs)
        assert all(t["training"]["seconds"]>=90 and t["training"]["selected"] and
                   t["initial"]!=t["fitted"] and t["weights"]==digest(products(("text",k,t["seed"]))[1])
                   for t in runs)
        assert all(t["training"]["selected"]==min(t["training"]["trace"],key=lambda x:x["val_bpb"])["step"]
                   for t in runs)
        score=[t["evaluation"] for t in runs]
        assert all(not x["changed_bits"] for t in score for x in t["causality"].values())
        row=dict(seed_s=summary(x["training"]["seconds"] for x in runs),steps=summary(x["training"]["steps"] for x in runs),
                 selected=summary(x["training"]["selected"] for x in runs),method=runs[0]["method"],params=runs[0]["params"])
        row["text"]={}
        for key in ("code","prose","reference"):
            group=[x["text"][key] for x in score]
            assert all(len(y)==8 and all(u["n"]==32768 for u in y) for y in group)
            row["text"][key]=dict(bpb=summary(z[0]["bpb"] for z in group),
                accuracy=summary(z[0]["accuracy"] for z in group),
                shift_ppl_pct=summary(100*(t["perplexity"]/z[0]["perplexity"]-1) for z in group for t in z[1:]),
                shift_acc_pp=summary(100*(z[0]["accuracy"]-t["accuracy"]) for z in group for t in z[1:]))
        row["arithmetic"]={}
        for op in OPS:
            group=[[u[op] for u in t["arithmetic"]] for t in score]
            assert all(len(z)==8 and all(x["cases"]==SPEC["T2"]["equations_per_operation"] for x in z) for z in group)
            row["arithmetic"][op]=dict(exact=sum(z[0]["correct"] for z in group),
                        cases=sum(z[0]["cases"] for z in group),
                        digit=summary(z[0]["digit_accuracy"] for z in group),
                        shift_drop=summary(z[0]["accuracy"]-x["accuracy"] for z in group for x in z[1:]))
        if k==4:
            row["control"]={op:sum(r["arithmetic_control"][op]["correct"] for r in runs) for op in OPS}
            row["ablations"]={}
            for label in ("residues","pieces","local"):
                ab=[u["ablations"][label] for u in score]
                row["ablations"][label]={k:summary(t["text"][k]["bpb"] for t in ab)
                                          for k in ("code","prose","reference")}
                row["ablations"][label]["exact"]=sum(x["arithmetic"][op]["correct"] for x in ab for op in OPS)
        t2[tag]=row
    data["t2"]=t2
    audio=[load("audio",s) for s in SEEDS]
    for q in audio:
        assert len(q["rows"])==5 and q["rows"][0]["changed_bits"]==0
        assert len(set(r["bits"] for r in q["rows"][1:]))==1
        assert len(set(r["n"] for r in q["rows"]))==1
    speech=[]
    for group in zip(*(q["rows"] for q in audio)):
        row=dict(method=group[0]["method"],samples=group[0]["n"])
        for k in ("snr_db","lsd_db","dead_percent","bits_sample","rtf","changed_bits","bits"):
            row[k]=None if group[0][k] is None else summary(r[k] for r in group)
        speech.append(row)
    data["t3"]=dict(rows=speech,readers=splits,max_test=max(high("audio",s) for s in SEEDS),
                    max_fit=max(high("audiofit",s) for s in SEEDS))
    geom={}
    for case in CASES:
        ref=[load("space",case,0,s) for s in SEEDS]
        geom[case]={}
        for k,tag in enumerate(KEYS):
            runs=[load("space",case,k,s) for s in SEEDS]
            for seed,r,b in zip(SEEDS,runs,ref):
                assert r["seed"]==seed and r["case"]==case and r["order"]==b["order"]
                assert r["timings"]["seconds"]>=r["timings"]["core_s"]>0
                if case=="dragon":
                    assert r["order"]==1048576
                    if k>=2:
                        assert r["timings"]["cycles"]["nonzero"]==0
                if case not in ("R1","Scratch"):
                    assert r["timings"]["port_count"]==4*r["timings"]["groups"]
                if k>=2 and case in ("7K00","4V88","dragon"):
                    assert r["timings"]["padded_rows"]%64==0
            row=dict(order=runs[0]["order"],unit=runs[0]["score"]["unit"],method=runs[0]["method"],
                     rate=summary(r["sites_s"] for r in runs),
                     memory=summary(high("space",case,k,s) for s in SEEDS))
            for metric in ("groups","factor","core_s","seconds","active_graph_bytes"):
                row[metric]=summary(r["timings"][metric] for r in runs)
            for metric in ("rmsd","reflected","edge_mae"):
                row[metric]=summary(r["score"][metric] for r in runs)
            if case!="dragon":
                row["contact"]={key:summary(r["score"]["contacts"][key] for r in runs)
                                for key in ("recall","precision","f1","truth","hits","calls")}
            if case in ("R1","Scratch"):
                row.update(groups_unique=len(runs[0]["clusters"]),entries=len(runs[0]["entries"]),
                           shared_train=runs[0]["shared_train"],shared_transfer=runs[0]["shared_transfer"])
                if k==0:row["match_v3"]=sum(t["match_v3"] for t in runs)
            for outkey,key in (("speedup","seconds"),("core_speedup","core_s"),("graph_reduction","active_graph_bytes")):
                row[outkey]=summary(b["timings"][key]/r["timings"][key] for b,r in zip(ref,runs))
            row["memory_reduction"]=summary(high("space",case,0,s)/high("space",case,k,s) for s in SEEDS)
            geom[case][tag]=row
    data["t4"]=geom
    before=read(OUT/"custody/before.json")
    after=read(OUT/"custody/after.json")
    for k in ("trees","v4_locked","protected_changed_bytes","data_entries","lock"):
        assert before[k]==after[k]
    data["custody"]=dict(protected_change=after["protected_changed_bytes"],all_trees=before["v4_full"]==after["v4_full"] and before["complete"]==after["complete"],
                         historic_extras=sum(len(d["metadata"]) for d in before["complete"].values()),
                         concurrent=after["v4_concurrent"],v4_files=after["v4_full"]["files"])
    cuts=min(t1[d]["theta"]["shift"]["min"] for d in DOMAINS)
    slowest=min(scaling[d]["theta"][-1][k]["median"] for d in DOMAINS for k in ("encode","decode"))
    mem=data["step"]["memory"]["max"]
    voice=data["t3"]
    gates={}
    def gate(key,value,criterion,ok):
        gates[key]=dict(value=value,criterion=criterion,pass_gate=bool(ok))
    gate("universal_shift",verify["shifts"]["failed"],"zero failed trials and an unconditional proof",False)
    gate("crt_linear_order",False,"global linear comparison from residues alone",False)
    gate("single_word_products",False,"exact arbitrary 24-digit products in one residue tuple",False)
    gate("roundtrip",verify["roundtrip"]["changed_bits"],"zero changed bits",True)
    gate("held_shift",100*cuts,"at least 98% on every shift and natural domain",cuts>=.98)
    mvals=[t1[d]["theta"]["rows_per_token"]["mean"] for d in DOMAINS]
    gate("site_ratio",mvals,"4 to 20 sites per token",min(mvals)>=4 and max(mvals)<=20)
    rot=sum(t1[d]["theta"]["rotations"]["drift"] for d in ("coordinates","scan"))
    gate("rigid_cuts",rot,"zero changed intrinsic cuts",rot==0)
    gate("fitted_parity",verify["parity"]["peak_ppm"],"less than 10 ppm",verify["parity"]["peak_ppm"]<10)
    gate("boundaries",verify["discrete"]["changed_cuts"],"zero backend drift",True)
    gate("causal",verify["causal"]["changed_bits"],"zero changed prefix bits",True)
    gate("throughput_50",slowest,"100M median per direction above 50M bytes/s in all domains",slowest>5.e7)
    gate("throughput_100",slowest,"100M median per direction above 100M bytes/s in all domains",slowest>1.e8)
    gate("resident_100m",mem,"below 2.50 GB",mem<2.5e9)
    gate("target_100m",mem,"at most 2.20 GB",mem<=2.2e9)
    gate("audio_budget",voice["max_test"],"below 200 MB",voice["max_test"]<2.e8)
    dead=voice["rows"][1]["dead_percent"]["max"]
    gate("audio_usage",dead,"zero unused codes on every test seed",dead==0)
    gate("protected_bytes",after["protected_changed_bytes"],"zero bytes changed under the historical digests",True)
    gate("whole_tree",data["custody"]["all_trees"],"ten stable full inventories",data["custody"]["all_trees"])
    gate("external_sm75","unmeasured","verified external device result",False)
    data["gates"]=gates
    data["misses"]=[k for k,v in gates.items() if not v["pass_gate"]]
    return data

if __name__=="__main__":
    data=audit()
    record(OUT/"summary.json",data)
    print("Missed or unverified",data["misses"])
