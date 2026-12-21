#!/usr/bin/env -S python3 -SB
# (c) 2026 Vlad-Andrei Pomirleanu
"""Render deterministic summaries, then close the complete publication inventory."""
import sys
sys.dont_write_bytecode=True
import bootstrap
if __name__=="__main__":bootstrap.enter()
import os,tempfile,shutil
from inputs import AUTHOR,read,serialize
from seal import ROOT,RELEASE,verify,require,seal_file,protect,inventory,validate_list,paths,DOCS
from checks import scan,memory
from summary import REPORT,derive
from verify_release import REPLAY
from omega import guards

ART=ROOT/"results/plates.json"
FIGURES=ROOT/"figures"

def render_all():
    from plates import render
    from artwork import check
    lock=verify()
    require(not RELEASE.exists() and read(REPLAY)["lock"]==lock,"Replay is required")
    report=derive()
    if REPORT.exists():require(read(REPORT)==report,"Changed derived record")
    else:seal_file(REPORT,serialize(report).encode())
    with tempfile.TemporaryDirectory(dir=ROOT/".work/tmp") as tmp:
        folder=Path(tmp)
        labels=render(report,folder)
        stats=check(folder,labels,preview=True)
        for p in sorted(folder.iterdir()):
            target=FIGURES/p.name
            if target.exists():require(target.read_bytes()==p.read_bytes(),"Figure changed")
            else:seal_file(target,p.read_bytes())
        if ART.exists():require(read(ART)==stats,"Figure audit")
        else:seal_file(ART,serialize(stats).encode())
    memory(guards.receipt())
    print("Prepared four plates in three editions",flush=True)

def close():
    from verify_published import content
    require(not RELEASE.exists(),"Publication already frozen")
    content()
    raw=inventory(public=True)
    n=validate_list(raw)
    seal_file(RELEASE,raw)
    for name in paths(public=True):
        p=ROOT/name
        p.chmod(0o555 if os.access(p,os.X_OK) else 0o444)
    require(raw==inventory(public=True),"Publication changed")
    print("Closed",n,"files",flush=True)

from pathlib import Path
if __name__=="__main__":
    if sys.argv[1:]==["--render"]:render_all()
    elif sys.argv[1:]==["--seal"]:close()
    else:raise SystemExit("Use --render or --seal")
