#!/usr/bin/env python3
# (c) 2026 Vlad-Andrei Pomirleanu
"""An independent timing experiment on row-binned restriction. No change to enrolled sources."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from bootstrap import bind
bind()

from functools import lru_cache
import argparse
import ctypes as C
import itertools
import subprocess
from statistics import median,mean
import numpy as np
from common import ROOT, OUT, BUILD, checksum, record, read, digest, run_guarded, AUTHOR, ptr, native, reserve
from enrollment import check, roster
from datasets import SEEDS

HERE=ROOT/"extensions"
DATA=OUT/"supplement/paired"
STAMP=HERE/"paired.sha256"
PLAN=HERE/"paired.md"
CODE=HERE/"moments.cpp"
TEMP=ROOT/".work/paired"
REPEAT=3
METHODS=("raw","enrolled","binned")
CASES=("7K00","4V88","dragon")
OPTIONS="-std=c++20 -O3 -mcpu=apple-m4 -ffp-contract=off -fno-fast-math -Wall -Wextra -Werror -dynamiclib".split()

def manifest():
    check()
    return roster([CODE,Path(__file__).resolve(),PLAN])

def jobs():
    for case in CASES:
        for index,seed in enumerate(SEEDS):
            for repeat in range(REPEAT):
                start=(index+repeat)%len(METHODS)
                for method in METHODS[start:]+METHODS[:start]:
                    yield case,str(seed),str(repeat),method

def build():
    if not (BUILD/"libtok.dylib").is_file() or not (BUILD/"atlas.dylib").is_file():
        raise FileNotFoundError("Run the primary replay first")
    run_guarded(["clang++",*OPTIONS,str(CODE),"-o",str(BUILD/"moments.dylib")],"moments")

@lru_cache(maxsize=1)
def library():
    lib=native("moments.dylib")
    for name,i,p in (("project_moments",3,10),("ordered_frames",2,3),("row_means",3,3)):
        fn=getattr(lib,name)
        fn.argtypes=[C.c_int]*i+[C.c_void_p]*p
        fn.restype=C.c_int
    return lib

def projected(edges,groups):
    from bridge import enter
    geo=enter()[2]
    if not len(edges):
        return geo.edges(),0.
    group=geo.ids(groups)
    n,m,e=len(group),int(group.max())+1,len(edges)
    if group.shape!=(n,) or not 1<=n<=1048576 or e>33554432:
        raise ValueError("Projection bounds")
    results=[np.empty(e,k) for k in "iiff"]
    term=np.empty(1,"d")
    args=(group,edges.a,edges.b,edges.d,edges.w,*results,term)
    used=library().project_moments(n,m,e,*(ptr(x) for x in args))
    if not 0<=used<=e:
        raise ValueError("Edge restriction")
    return geo.edges(*(x[:used].copy() for x in results)),float(term[0])

def frame(c,near):
    centers=np.ascontiguousarray(c,"d")
    links=np.ascontiguousarray(near,"i")
    n,k=links.shape
    if centers.shape!=(n,3) or n>1048576:
        raise ValueError("Frame bounds")
    basis=np.empty((n,3,3),"d")
    bad=library().ordered_frames(n,k,ptr(centers),ptr(links),ptr(basis))
    if bad<0:
        raise ValueError("Ordered frames")
    return basis,bad

def row_mean(x,g):
    if x.dtype!=np.float32:
        raise ValueError("Input precision")
    x=np.ascontiguousarray(x)
    group=np.ascontiguousarray(g,"i")
    n,k=x.shape
    m=int(group.max())+1
    if not 1<=m<=n<=1048576 or group.shape!=(n,) or k>32:
        raise ValueError("Mean bounds")
    y=np.empty((m,k),"d")
    if library().row_means(n,m,k,ptr(group),ptr(x),ptr(y)):
        raise ValueError("Row mean")
    return y

def activate():
    # Process-local substitution. The numerical source tree stays read only.
    import spatial, motifs
    library()
    spatial.projected=projected
    motifs.mean=row_mean
    motifs.frame=frame

def qualification():
    import spatial, motifs
    from bridge import enter
    geo=enter()[2]
    rng=np.random.default_rng(934)
    residual=0.
    cases=0
    for n in (3,7,31,64,257,4097):
        for mode in range(6):
            m=max(3,n//(mode+1))
            group=np.arange(n,dtype="i")%m
            rng.shuffle(group)
            x=rng.normal(size=(n,8)).astype("f")
            if mode==1:
                x[:,1:3]=0.
            if mode==2:
                x[:]=0.
            test=row_mean(x,group)
            assert np.array_equal(test,motifs.mean(x,group))
            near=rng.integers(-1,m,(m,4),dtype="i")
            cand=frame(test[:,:3],near)
            ref=motifs.frame(test[:,:3],near)
            assert cand[1]==ref[1] and np.array_equal(cand[0],ref[0])
            count=n*9 if mode else 0
            a=rng.integers(n,size=count,dtype="i")
            b=rng.integers(n,size=count,dtype="i")
            if mode==3:
                b[:]=a
            if mode==4:
                b[::2]=0
            p=geo.edges(a,b,rng.random(count,dtype="f"),rng.random(count,dtype="f"))
            v,c=projected(p,group)
            u,r=spatial.projected(p,group)
            for name in "abdw":
                assert np.array_equal(getattr(v,name),getattr(u,name)),name
            residual=max(residual,abs(c-r)/max(1.,abs(r)))
            assert residual<1.e-10
            cases+=1
    print("Synthetic edge, mean and frame comparisons",cases,"worst relative intercept",residual)
    return dict(cases=cases,worst_intercept=residual)

def run_one(case,seed,repeat,method):
    from bridge import enter,observation,warmup,coefficients,sync
    import spatial
    enter()
    if method=="binned":
        activate()
    w=coefficients("M4" if case=="dragon" else "M1-AllAtom",5,int(seed))
    warmup(w,5)
    o,ref=observation(case)
    sync()
    # No reference field is passed to the predictors.
    if method=="raw":
        pred,meta=spatial.raw(o,w,False)
    else:
        pred,meta=spatial.lifted(o,w,False)
    tag="raw" if method=="raw" else "theta"
    enrolled=OUT/"t4"/f"{case}_{tag}_{seed}.json"
    prev=read(enrolled)
    h=checksum(np.ascontiguousarray(pred))
    assert checksum(w)==prev["state_sha256"]
    same=meta.get("internal_sha256")==prev["timings"].get("internal_sha256")
    same_c=meta["chart"]["pivots"]==prev["timings"]["chart"]["pivots"]
    gap=max([0.]+[abs(a-b)/max(1.,abs(b)) for a,b in
                  zip(meta.get("intercept",[]),prev["timings"].get("intercept",[]))])
    data=dict(case=case,seed=int(seed),repeat=int(repeat),method=method,
        reference=digest(enrolled),coordinate_sha256=h,coordinate_equal=h==prev["score"]["coordinate_sha256"],
        tape_equal=same,pivots_equal=same_c,relative_intercept=gap,order=len(o),timings=meta)
    name="-".join([case,seed,repeat,method])
    record(TEMP/(name+".json"),data,replace=True)
    print(name,round(meta["seconds"],5),"s",data["coordinate_equal"],same,same_c,flush=True)

def summarize(rows,proof):
    assert len(rows)==len(set(jobs())) and len(rows)==81
    assert len({(r["case"],r["seed"],r["repeat"],r["method"]) for r in rows})==len(rows)
    cases={}
    for case in CASES:
        pool=[r for r in rows if r["case"]==case]
        assert len(pool)==27
        stats={}
        for tag in METHODS:
            selected=[r for r in pool if r["method"]==tag]
            assert len(selected)==9
            stats[tag]={k:median(r["timings"][k] for r in selected)
                        for k in ("geometry_s","assembly_s","core_s","post_s","seconds")}
            stats[tag]["peak_bytes"]=max(r["resources"]["combined"] for r in selected)
            stats[tag]["sites_s"]=selected[0]["order"]/stats[tag]["seconds"]
        matched=[]
        for seed,repeat in itertools.product(SEEDS,range(REPEAT)):
            v={r["method"]:r["timings"]["seconds"] for r in pool
               if r["seed"]==seed and r["repeat"]==repeat}
            matched.append({k:v[k]/v["binned"] for k in ("raw","enrolled")})
        ratios={}
        for name in ("raw","enrolled"):
            x=[r[name] for r in matched]
            ratios[name]=dict(median=median(x),mean=mean(x),min=min(x),max=max(x),faster=sum(z>1 for z in x))
        counts={k:sum(r[k] for r in pool) for k in ("coordinate_equal","tape_equal","pivots_equal")}
        cases[case]=dict(absolute=stats,ratio=ratios,agreement=counts,
                         max_intercept_gap=max(r["relative_intercept"] for r in pool))
        print(case,counts,round(ratios["raw"]["median"],4),"median speed relative to raw")
    return dict(phase="exploratory",source_lock=digest(STAMP),primary_lock=check(),qualification=proof,
                cases=cases,rows=rows)

def main():
    parser=argparse.ArgumentParser()
    op=parser.add_mutually_exclusive_group(required=True)
    op.add_argument("--qualify",action="store_true")
    op.add_argument("--freeze",action="store_true")
    op.add_argument("--measure",action="store_true")
    op.add_argument("--check",action="store_true")
    op.add_argument("--replay",action="store_true")
    op.add_argument("--one",nargs=4,help=argparse.SUPPRESS)
    args=parser.parse_args()
    reserve(64<<20)
    if args.qualify or args.freeze:
        build()
        proof=qualification()
        if args.freeze:
            with STAMP.open("xb") as f:
                f.write(manifest())
            STAMP.chmod(0o444)
            record(DATA/"qualification.json",proof)
        return
    if STAMP.read_bytes()!=manifest():
        raise ValueError("Secondary enrollment drift")
    if args.one:
        if tuple(args.one) not in set(jobs()):
            raise ValueError("Unregistered timing")
        run_one(*args.one)
        return
    proof=read(DATA/"qualification.json")
    path=DATA/"results.json"
    if args.check:
        result=read(path)
        assert dict(summarize(result["rows"],proof),author=AUTHOR)==result
        for row,job in zip(result["rows"],jobs(),strict=True):
            c,s,r,m=job
            tag="raw" if m=="raw" else "theta"
            prior=OUT/"t4"/f"{c}_{tag}_{s}.json"
            assert (c,int(s),int(r),m)==tuple(row[k] for k in ("case","seed","repeat","method"))
            assert digest(prior)==row["reference"]
            assert (read(prior)["score"]["coordinate_sha256"]==row["coordinate_sha256"])==row["coordinate_equal"]
            assert row["resources"]["combined"]<6500000000 and row["resources"]["offline"]
        return
    if not (OUT/"summary.json").is_file():
        raise ValueError("Primary summary required")
    if args.measure and ((ROOT/"RELEASE.sha256").exists() or path.exists()):
        raise FileExistsError("Use --replay")
    build()
    TEMP.mkdir(parents=True,exist_ok=True)
    rows=[]
    for job in jobs():
        key="-".join(job)
        stat=run_guarded([sys.executable,"-B",__file__,"--one",*job],key)
        row=read(TEMP/(key+".json"))
        row["resources"]=stat
        rows.append(row)
    report=summarize(rows,proof)
    if args.replay:
        for got,want in zip(rows,read(path)["rows"],strict=True):
            for k in ("reference","coordinate_sha256","tape_equal","pivots_equal","method","case","seed","repeat"):
                assert got[k]==want[k]
    else:
        record(path,report)

if __name__=="__main__":
    main()
