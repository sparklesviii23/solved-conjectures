#!/usr/bin/env -S python3 -SB
# (c) 2026 Vlad-Andrei Pomirleanu
"""Bounded development enrollment. A failed invocation also consumes a slot."""
import bootstrap
if __name__=="__main__": bootstrap.enter()
from pathlib import Path
import sys,os,time,traceback,hashlib,json,fcntl,re,gc
from scripts.custody import CREDIT
ROOT=Path(__file__).resolve().parent
LOCK=ROOT/"results/theta_v3_code_lock/sha256_before_runs.txt"
DEV=ROOT/"results/development"
def version():
    h=hashlib.sha256()
    for p in sorted(Path(".").rglob("*")):
        if p.parts[0] in ("results",".work","figures") or not p.is_file():continue
        h.update(p.as_posix().encode());h.update(p.read_bytes())
    return h.hexdigest()
def enter_run(stage):
    if LOCK.exists():raise ValueError("Frozen sources")
    records=sorted(DEV.glob("run??"))
    if len(records)+len(list(DEV.glob("startup*.json")))>=12:raise ValueError("Development closed")
    folder=DEV/f"run{len(records)+1:02}"
    folder.mkdir()
    with (folder/"start.json").open("x") as f:
        json.dump(dict(author=CREDIT,time_ns=time.time_ns(),stage=stage,number=len(records)+1,version=version()),f,indent=2)
    return folder

def main(stage):
    out=enter_run(stage)
    from omega import guards
    guards.install()
    from inputs import save
    from omega.runtime import setup
    import numpy as np
    print("Enrolled",out.name,stage,flush=True)
    records={};errors=[]
    def attempt(label,proc):
        if label in records:raise ValueError("Repeated check")
        print("Checking",label,flush=True)
        try:
            v=proc()
            save(out/(label+".json"),v)
            if "failures" in v and v["failures"]:raise ArithmeticError(str(v["failures"][:6]))
            records[label]=True
        except Exception as e:
            traceback.print_exc()
            records[label]=False
            errors.append([label,type(e).__name__])
        gc.collect()
        guards.charge()
    if stage in ("algebra","sections","combined","final"):
        from tests import algebra,sections,finite
        o=setup("metal")
        if stage in ("algebra","sections","combined","final"):
            attempt("native",lambda:sections.small(o))
            for n in (4160,8255):
                if records.get("native"):
                    attempt(f"section{n}",lambda:sections.certificate(o,n))
        if stage!="sections":
            for backend in ("metal","mlx","cpu"):
                o=setup(backend)
                attempt("cases_"+backend,lambda:algebra.cases(o))
                attempt("ring_"+backend,lambda:algebra.ring(o))
                attempt("subnormal_"+backend,lambda:algebra.patterns(o))
                if stage!="final":
                    for task,n in (("A",64),("A",128),("R1",48),("D",64),("R2",19)):
                        attempt(f"finite_{backend}_{task}_{n}",lambda:finite.artificial(o,task,n))
    if stage=="combined":
        from tests import independent
        attempt("cpu_reference",independent.witness)
        attempt("ribbon",independent.ribbon)
        attempt("synthetic_directional",independent.predictions)
    if stage in ("calibration","combined") and not Path("protocol/contacts.json").exists():
        from calibrate import estimate
        attempt("calibration",estimate)
    if stage in ("parity","integration","final"):
        from tests.phase import complete
        complete(stage,out,attempt,records,errors)
    receipt=dict(author=CREDIT,stage=stage,checks=records,errors=errors,version=version(),
                end_ns=time.time_ns(),memory=guards.receipt())
    save(out/"end.json",receipt)
    print("Completion",len(records),"errors",errors,"memory",receipt["memory"]["combined_peak"],flush=True)
    if not records or errors:raise SystemExit(1)
    if stage=="final":
        from tests.phase import enroll
        enroll(out)

if __name__=="__main__":
    with open(".work/process.lock","a+") as mutex:
        fcntl.flock(mutex,fcntl.LOCK_EX|fcntl.LOCK_NB)
        main(sys.argv[1])
