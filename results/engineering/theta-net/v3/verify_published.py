#!/usr/bin/env -S python3 -SB
# (c) 2026 Vlad-Andrei Pomirleanu
"""Verify attribution, inventories, experiment summaries and physical editions."""
import sys
sys.dont_write_bytecode=True
import bootstrap
if __name__=="__main__":bootstrap.enter()
from seal import ROOT,RELEASE,inventory,validate_list,require,verify,protect,DOCS,assignments,RUNS
from checks import scan,memory
from inputs import AUTHOR,read
from custody import digest
from omega import guards

def content(historical=True):
    from artwork import check as artwork
    from summary import derive,REPORT
    from verify_release import REPLAY
    from publish import ART,FIGURES
    lock=verify()
    if historical:protect()
    require(assignments()==read(RUNS/"inputs.json"),"Input identity")
    for p in DOCS:
        require((ROOT/p).is_file() and (ROOT/p).stat().st_size>500,"Missing report "+p)
    r=read(REPLAY)
    require(r["lock"]==lock and len(r["jobs"])==40 and r["changed_predictions"]==0 and
            r["checkpoints"]==15 and r["heterogeneous"]==3,"Replay ledger")
    memory(r["process"])
    for z in r["jobs"]:
        require(digest(RUNS/z["job"]/"result.json")==z["digest"],"Result changed")
    require(derive()==read(REPORT),"Derived measurements changed")
    a=read(ART)
    require(artwork(FIGURES,a["labels"])==a,"Physical editions")
    s=scan(public=True)
    memory(guards.receipt())
    return s

def check(historical=True):
    raw=RELEASE.read_bytes()
    n=validate_list(raw)
    require(raw==inventory(public=True),"Public inventory mismatch")
    s=content(historical)
    require(s["files"]==n,"Publication coverage")
    print("Publication PASS",n,"files",digest(RELEASE),flush=True)

if __name__=="__main__":
    if len(sys.argv)>1:raise SystemExit("Use ./verify_published.py")
    check()
