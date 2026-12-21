#!/usr/bin/env python3
# (c) 2026 Vlad-Andrei Pomirleanu
"""Extended translation audit. Both prefix insertion and right cyclic shift at every offset 1..37.
Use the same exclusion widths as T1 and verify that the seven previous prefixes reproduce exactly.
For the two byte domains, also compare all 64 germ bytes of every aligned interval. For other
domains check the complete retained input, since their lifting predictors act within each span.
The set of cyclic shifts repeats across seeds. This is coverage, not independent replication.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from bootstrap import bind
bind()

import argparse
import numpy as np
from common import OUT,ROOT,AUTHOR,checksum,digest,record,read,run_guarded,reserve
from enrollment import check,roster
from schedule import SEEDS,DOMAINS

FILE=Path(__file__).resolve()
LOCK=FILE.with_suffix(".sha256")
TEMP=ROOT/".work/translation"
OUTPUT=OUT/"supplement/shifts.json"

def identity():
    check()
    return roster([FILE])

def cuts(x,mode):
    import codec
    if mode:
        return codec.starts(x,mode),None
    g,ix=codec.germs(x)
    return ix,g.reshape(-1,64)[:len(ix)-1]

def germ_diff(ix,old,jx,new,delta,n,h,expected):
    # Independent ordered search for equal complete intervals.
    live=np.flatnonzero((ix[:-1]>=h)&(ix[1:]<=n-h))
    off=np.searchsorted(jx,ix[live]+delta)
    assert np.all(off<len(jx)-1)
    match=(jx[off]==ix[live]+delta)&(jx[off+1]==ix[live+1]+delta)
    assert int(match.sum())==expected
    diff=np.any(old[live[match]]!=new[off[match]],axis=1)
    return int(diff.sum())

def measure(domain,seed):
    from byte_bench import overlap
    from datasets import site_data
    x,mode=site_data(domain)
    given=read(OUT/"t1"/f"{domain}_{seed}.json")["rows"][4]
    assert checksum(x)==given["sha256"]
    n=len(x)
    h=72 if mode==1 else 40
    base,g=cuts(x,mode)
    rng=np.random.default_rng(seed)
    prefix=x[rng.integers(n,size=37)]
    prior={r["shift_sites"]:r for r in given["shifts"]}
    rows=[]
    for d in range(1,38):
        for move in ("prefix","cyclic"):
            v=np.concatenate([prefix[:d],x]) if move=="prefix" else np.concatenate([x[-d:],x[:-d]])
            assert np.array_equal(v[d+h:n-h+d],x[h:n-h])
            alt,gg=cuts(v,mode)
            z=overlap(base,alt,d,n,h)
            if move=="prefix" and d in prior:
                assert prior[d]==dict(z,shift_sites=d)
            mismatch=germ_diff(base,g,alt,gg,d,n,h,z["matches"]) if g is not None else None
            rows.append(dict(kind=move,changed_germs=mismatch,**z))
    return dict(domain=domain,seed=seed,source=given["sha256"],horizon=h,rows=rows)

def jobs():
    return [f"{d}-{s}"for d in DOMAINS for s in SEEDS]

def summary(data):
    assert set(data)==set(jobs())
    stats={}
    for d in DOMAINS:
        cases=[data[f"{d}-{s}"]["values"] for s in SEEDS]
        for c in cases:
            assert len(c["rows"])==74
            assert [(r["shift"],r["kind"]) for r in c["rows"]]==[(i,k)for i in range(1,38)for k in ("prefix","cyclic")]
        assert all(c["rows"][1::2]==cases[0]["rows"][1::2]for c in cases)
        stats[d]={}
        for move in ("prefix","cyclic"):
            rows=[r for c in cases for r in c["rows"] if r["kind"]==move]
            stats[d][move]=dict(comparisons=len(rows),changed=sum(r["boundary_symdiff"]>0 for r in rows),
               minimum=min(r["fraction"]for r in rows),matches=sum(r["matches"]for r in rows),
               changed_germs=sum(r["changed_germs"]for r in rows)if rows[0]["changed_germs"]is not None else None)
        print(d,"prefix and cyclic",[(v["changed"],v["minimum"],v["changed_germs"])for v in stats[d].values()])
    return dict(phase="exploratory",source_lock=digest(LOCK),primary_lock=check(),stats=stats,measurements=data)

def main():
    parser=argparse.ArgumentParser()
    op=parser.add_mutually_exclusive_group(required=True)
    for k in ("freeze","measure","replay","check"):
        op.add_argument("--"+k,action="store_true")
    op.add_argument("--one",choices=jobs(),help=argparse.SUPPRESS)
    cmd=parser.parse_args()
    reserve(64<<20)
    if cmd.freeze:
        with LOCK.open("xb")as f:
            f.write(identity())
        LOCK.chmod(0o444)
        return
    assert LOCK.read_bytes()==identity() and (OUT/"summary.json").is_file()
    if cmd.check:
        data=read(OUTPUT)
        assert data==dict(summary(data["measurements"]),author=AUTHOR)
        return
    TEMP.mkdir(parents=True,exist_ok=True)
    if cmd.one:
        d,s=cmd.one.split("-")
        record(TEMP/(cmd.one+".json"),measure(d,int(s)),replace=True)
        return
    if cmd.measure and ((ROOT/"RELEASE.sha256").exists()or OUTPUT.exists()):
        raise FileExistsError("Use --replay")
    data={}
    for job in jobs():
        stat=run_guarded([sys.executable,"-B",__file__,"--one",job],"shifts-"+job)
        data[job]=dict(values=read(TEMP/(job+".json")),resources=stat)
    v=summary(data)
    if cmd.measure:
        record(OUTPUT,v)
    else:
        saved=read(OUTPUT)
        for key in jobs():
            assert data[key]["values"]==saved["measurements"][key]["values"]
        assert v["stats"]==saved["stats"]

if __name__=="__main__":
    main()
