#!/usr/bin/env -S python3 -SB
# (c) 2026 Vlad-Andrei Pomirleanu
"""Execute a single registered sweep. Each job may create its directory once."""
import sys
sys.dont_write_bytecode=True
import bootstrap
if __name__=="__main__":bootstrap.enter()
import os,subprocess,time,argparse,traceback,fcntl
from seal import ROOT,RUNS,verify,assignments,require
from custody import digest
from inputs import AUTHOR,SETS,read,save
from omega import guards

def schedule():
    c=read(ROOT/"protocol/criteria.json")
    return ([f"scale_{n}" for n in c["orders"]]+[f"ribbon_{n}" for n in c["ribbons"]]+
            [f"{task}_{seed}" for task in SETS for seed in c["seeds"]])

def worker(job):
    from omega.runtime import setup
    from trials import train
    from scaling import ribbon,scale
    lock=verify()
    plan=read(RUNS/"schedule.json")
    require(plan["jobs"]==schedule() and plan["lock"]==lock and job in plan["jobs"],"Unscheduled job")
    path=RUNS/job
    receipt=read(path/"start.json")
    require(receipt["job"]==job and receipt["lock"]==lock,"Receipt mismatch")
    kind,text=job.rsplit("_",1)
    n=int(text)
    o=setup("metal")
    if kind=="scale":r=scale(o,n,plan["ane"])
    elif kind=="ribbon":r=ribbon(o,n,path)
    elif kind in SETS:r=train(o,kind,n,path,lock)
    else:raise ValueError("Invalid job")
    r.update(author=AUTHOR,job=job,lock=lock,start_ns=receipt["time_ns"],end_ns=time.time_ns(),
             process=guards.receipt())
    save(path/"result.json",r)
    print("Completed",job,r["process"]["combined_peak"],flush=True)

def sweep(ane):
    lock=verify()
    require(not RUNS.exists(),"Registration is single-use")
    with open(ROOT/".work/process.lock","a+") as mutex:
        fcntl.flock(mutex,fcntl.LOCK_EX|fcntl.LOCK_NB)
        entries=schedule()
        require(len(entries)==len(set(entries))==40,"Schedule cardinality")
        RUNS.mkdir()
        save(RUNS/"schedule.json",dict(lock=lock,ane=ane,jobs=entries,time_ns=time.time_ns()))
        save(RUNS/"inputs.json",assignments())
        failed=[]
        finished={}
        for job in entries:
            require(verify()==lock,"Source lock changed")
            path=RUNS/job
            path.mkdir()
            save(path/"start.json",dict(job=job,lock=lock,time_ns=time.time_ns(),index=len(finished)))
            print("Starting",job,flush=True)
            result=subprocess.run([sys.executable,"-B","-u","run_locked.py","--worker",job],cwd=ROOT)
            if result.returncode:
                failed.append(job)
                print("Failed",job,result.returncode,flush=True)
            finished[job]=dict(author=AUTHOR,returncode=result.returncode,finish_ns=time.time_ns(),
                digest=digest(path/"result.json") if not result.returncode else None)
        save(RUNS/"complete.json",dict(lock=verify(),jobs=finished,failures=failed,time_ns=time.time_ns(),
                                      process=guards.receipt()))
        require(not failed,"An enrolled job failed. Its slot cannot be repeated.")

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--ane-heterogeneous",action="store_true",help="Include the opt-in Core ML comparisons")
    p.add_argument("--worker",help=argparse.SUPPRESS)
    args=p.parse_args()
    if args.worker:worker(args.worker)
    else:sweep(args.ane_heterogeneous)
