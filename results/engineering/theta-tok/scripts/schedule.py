# (c) 2026 Vlad-Andrei Pomirleanu
"""Fixed workload enumeration, receipts and deterministic replay routing."""
from pathlib import Path
import os
import time
import sys
from common import ROOT, OUT, AUTHOR, read, record, digest, run_guarded
from enrollment import check

SPEC=read(ROOT/"protocol/schedule.json")
SEEDS=SPEC["seeds"]
DOMAINS=SPEC["T1"]["domains"]
CASES=SPEC["T4"]["cases"]
SHORT=("bpe","unigram","fixed","entropy","theta","fsq")
KEYS=("raw","egnn","fsq","theta")

def name(job):
    return "-".join(map(str,job))

def jobs():
    yield ("inputs",)
    for seed in SEEDS:
        yield ("fit",seed)
    for seed in SEEDS:
        yield ("audiofit",seed)
        yield ("audio",seed)
    for seed in SEEDS:
        for domain in DOMAINS:
            yield ("real",domain,seed)
    for seed in SEEDS:
        yield ("step",seed)
    for i,seed in enumerate(SEEDS):
        for case in CASES:
            for j in range(4):
                yield ("space",case,(j+i)%4,seed)
    for i,seed in enumerate(SEEDS):
        for domain in DOMAINS:
            for j in range(6):
                yield ("scale",(i+j)%6,seed,domain)
    for i,seed in enumerate(SEEDS):
        for j in range(5):
            yield ("text",(j+2*i)%5,seed)

def products(job):
    k,*a=job
    if k=="inputs":
        return [OUT/"inputs.json"]
    if k=="fit":
        s=a[0]
        return [OUT/"vocab"/f"seed_{s}.json"]+[OUT/"vocab"/f"{tag}_{s}.bin" for tag in SHORT]
    if k=="real":
        return [OUT/"t1"/f"{a[0]}_{a[1]}.json"]
    if k=="scale":
        return [OUT/"scaling"/f"{a[2]}_{SHORT[a[0]]}_{a[1]}.json"]
    if k=="step":
        return [OUT/"step"/f"{a[0]}.json"]
    if k=="audiofit":
        return [OUT/"t3"/f"fit_{a[0]}.json",OUT/"t3"/f"sound_{a[0]}.npz"]
    if k=="audio":
        return [OUT/"t3"/f"test_{a[0]}.json"]
    if k=="space":
        return [OUT/"t4"/f"{a[0]}_{KEYS[a[1]]}_{a[2]}.json"]
    if k=="text":
        return [OUT/"t2"/f"{SHORT[a[0]]}_{a[1]}.{ext}" for ext in ("json","npz")]
    raise KeyError(k)

def receipt(job):
    return OUT/"resources"/(name(job)+".json")

def identity(job):
    return {str(p.relative_to(ROOT)):digest(p) for p in products(job)}

def validate_receipt(job,stamp,r,inventory):
    if r["lock"]!=stamp or r["products"]!=inventory or r["stage"]!=name(job):
        raise ValueError("Receipt drift "+name(job))
    assert r["author"]==AUTHOR and r["samples"]>0 and r["offline"]
    assert 0<r["combined"]<=6500000000 and r["workspace"]<=1100000000 and r["free_min"]>=5.2*2**30
    if r["combined"]<r["tree_rss"]+r["device_and_cache"] or r["elapsed"]<=0:
        raise ValueError("Inconsistent resource accounting")
    return r

def verified(job,stamp):
    return validate_receipt(job,stamp,read(receipt(job)),identity(job))

def spawn(stage,tag,mode="run"):
    return run_guarded([sys.executable,"-B",str(ROOT/"scripts/worker.py"),mode,stage],tag)

def execute(job,replay=False):
    stamp=check()
    tag=name(job)
    if replay or receipt(job).exists():
        verified(job,stamp)
        if not replay:
            return
    if not replay and (ROOT/"RELEASE.sha256").exists():
        raise PermissionError("Published directory")
    result=spawn(tag,tag,"replay" if replay else "run")
    if not replay:
        observed=read(products(job)[0])
        def peak(x):
            if isinstance(x,dict):
                return max([int(x.get("combined",0))]+[peak(v) for v in x.values() if isinstance(v,(dict,list))])
            if isinstance(x,list):
                return max([0]+[peak(v) for v in x if isinstance(v,(dict,list))])
            return 0
        result.update(lock=stamp,products=identity(job),worker_peak=peak(observed))
        result["combined"]=max(result["combined"],result["worker_peak"]+result["controller_rss"])
        record(receipt(job),result)
        verified(job,stamp)
