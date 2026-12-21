#!/usr/bin/env python3
# (c) 2026 Vlad-Andrei Pomirleanu
"""Qualify, enroll, measure, validate and replay from the same directory."""
import sys
sys.dont_write_bytecode=True
from bootstrap import bind

def main():
    bind()
    import argparse
    from common import ROOT, OUT, LOCK, digest, read, record, reserve, AUTHOR
    from enrollment import check,freeze,validate,compare,roster
    from schedule import jobs,name,spawn,execute,receipt,verified
    from evidence import audit
    from verify_published import publish,verify
    cli=argparse.ArgumentParser(description="Local measurement and verification")
    op=cli.add_mutually_exclusive_group(required=True)
    for k in ("precheck","measure","status","summarize","replay","seal","quick"):
        op.add_argument("--"+k,action="store_true")
    cli.add_argument("--case",help="One registered job, using the key printed by --status")
    args=cli.parse_args()
    reserve(48<<20)
    work=list(jobs())
    if args.case and args.case not in set(map(name,work)):
        cli.error("Unknown case")
    if args.case and not (args.replay or args.measure):
        cli.error("Use --case with --measure or --replay")
    if args.precheck:
        if not LOCK.exists():
            if (ROOT/"RELEASE.sha256").exists():
                raise PermissionError("Existing publication")
            values=[]
            for stage in ("compile","qualification"):
                values.append(spawn(stage,stage))
            record(OUT/"phase1/resources.json",dict(stages=values))
            stamp=freeze()
            print("Enrolled",stamp,flush=True)
        else:
            stamp=check()
            validate(read(OUT/"phase1/qualification.json"))
        if not (OUT/"custody/before.json").exists():
            spawn("custody_before","custody before")
        else:
            spawn("custody_check","custody","replay")
        print("Precheck verified",stamp,"Unconditional shift gate refuted",flush=True)
        return
    stamp=check()
    if args.status:
        waiting=[name(j) for j in work if not receipt(j).exists()]
        print(len(work)-len(waiting),"of",len(work),"complete")
        for key in waiting:
            print(key)
        return
    if args.measure:
        if (ROOT/"RELEASE.sha256").exists():
            raise SystemExit("Published directory. Use --replay.")
        if not (OUT/"custody/before.json").is_file():
            raise SystemExit("Run --precheck first")
        if not (ROOT/".work/build/libtok.dylib").is_file():
            spawn("compile","compile")
        for i,j in enumerate(work):
            if args.case and name(j)!=args.case:
                continue
            if not receipt(j).exists():
                print(f"[{i+1}/{len(work)}] {name(j)}",flush=True)
            execute(j)
        return
    if args.summarize:
        for j in work:
            verified(j,stamp)
        if not (OUT/"custody/after.json").exists():
            spawn("custody_after","custody after")
        data=audit()
        target=OUT/"summary.json"
        if target.exists():
            compare(read(target),data)
        else:
            record(target,data)
        print("Missed or unverified criteria",", ".join(data["misses"]),flush=True)
        return
    if args.seal:
        publish()
        return
    if args.quick:
        verify()
        return
    if args.replay:
        report=verify()
        print("Missed or unverified criteria",", ".join(report["misses"]),flush=True)
        spawn("custody_replay_before","custody before","replay")
        spawn("compile","compile","replay")
        spawn("qualification","qualification","replay")
        for i,j in enumerate(work):
            if args.case and name(j)!=args.case:
                continue
            print(f"[{i+1}/{len(work)}] replay {name(j)}",flush=True)
            execute(j,replay=True)
        spawn("custody_replay_after","custody after","replay")
        verify()
        print("Verified replay",args.case or "all cases",stamp,flush=True)

if __name__=="__main__":
    main()
