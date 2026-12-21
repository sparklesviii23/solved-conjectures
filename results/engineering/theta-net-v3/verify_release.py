#!/usr/bin/env -S python3 -SB
# (c) 2026 Vlad-Andrei Pomirleanu
"""Validate a qualification or replay every enrolled prediction without refitting."""
import sys
sys.dont_write_bytecode=True
import bootstrap
if __name__=="__main__":bootstrap.enter()
import time,os
from pathlib import Path
from inputs import AUTHOR,read,serialize
from seal import ROOT,PRECHECK,LOCK,RELEASE,require,inventory,identity,verify,protect,seal_file,validate_list
from checks import certificates,dev_history,scan,memory,DEV
from tests.negative import corruptions
from omega import guards

REPLAY=ROOT/"results/verification.json"

def precheck():
    latest,n,peak=dev_history()
    frozen=LOCK.is_file()
    if frozen:verify()
    else:require(not PRECHECK.exists(),"A precheck is already registered")
    receipt=read(latest/"end.json")
    require(receipt["stage"]=="final" and not receipt["errors"],"Successful qualification required")
    c=certificates(latest)
    negative=corruptions(latest)
    labels=negative["labels"]
    assert len(set(labels))==len(labels)
    require(negative==read(latest/"negative.json"),"Negative replay")
    record=scan()
    raw=inventory(pre=True)
    total=validate_list(raw)
    baseline=protect()
    mem=guards.receipt()
    memory(mem)
    summary=dict(author=AUTHOR,attempt=latest.name,certificates=c,negative=negative["rejected"],
                 negative_digest=negative["digest"],sources=identity(raw),source_files=total,
                 unique_labels=len(set(labels)),scan=record,protected=baseline,passed=True,
                 development=dict(author=AUTHOR,count=n,numerical=len(list(DEV.glob("run??"))),peak=peak,limit=12,over_ceiling=0))
    if frozen:
        pinned=read(PRECHECK)
        for k,v in summary.items():require(pinned[k]==v,"Precheck changed "+k)
        memory(pinned["process"])
    else:
        summary.update(time_ns=time.time_ns(),process=mem)
        seal_file(PRECHECK,serialize(summary).encode())
    print("Precheck PASS",c["counts"],n,"development runs",len(labels),"distinct corruptions",flush=True)
    return summary

def replay():
    lock=verify()
    precheck()
    from audit import inspect
    jobs=inspect(True)
    receipt=dict(author=AUTHOR,lock=lock,jobs=jobs,changed_predictions=0,
        checkpoints=sum("restored" in x for x in jobs),ribbons=sum("ribbon" in x for x in jobs),
        forward=sum("forward" in x for x in jobs),heterogeneous=sum("heterogeneous" in x for x in jobs))
    require((receipt["checkpoints"],receipt["ribbons"],receipt["forward"],receipt["heterogeneous"])==(15,9,16,3),"Replay coverage")
    mem=guards.receipt()
    memory(mem)
    if not REPLAY.exists():
        require(not RELEASE.exists(),"Missing frozen replay")
        seal_file(REPLAY,serialize(dict(receipt,process=mem)).encode())
    else:
        previous=read(REPLAY)
        memory(previous.pop("process"))
        require(previous==receipt,"Replay record mismatch")
    if RELEASE.exists():
        from verify_published import check
        check(historical=False)
    print("Replay PASS",len(jobs),"job records with unchanged coordinates",flush=True)

if __name__=="__main__":
    if sys.argv[1:]==["--precheck"]:precheck()
    elif sys.argv[1:]==["--replay"]:replay()
    elif not sys.argv[1:]:
        from verify_published import check
        check()
    else:raise SystemExit("Use --precheck or --replay")
