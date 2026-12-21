#!/usr/bin/env python3
# (c) 2026 Vlad-Andrei Pomirleanu
"""Dense Metal implementation of the enrolled 8-head update with a matched CPU reference."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from bootstrap import bind
bind()

import argparse
import ctypes as C
from functools import lru_cache
import time
import numpy as np
from common import OUT, ROOT, BUILD, AUTHOR, read, record, checksum, digest, run_guarded, meter, budget, ptr, native, reserve
from enrollment import check, roster
from schedule import SEEDS
import causal

HERE=Path(__file__).resolve().parent
TEMP=ROOT/".work/dense"
DATA=OUT/"supplement/dense"
LOCK=HERE/"dense.sha256"
METRICS="pyramid_s forward_s backward_s adam_s mean_nats gradient_norm update_norm leaves target_count reversed_merges padded_rows slabs source_bytes scratch_bytes".split()

def manifest():
    check()
    return roster([HERE/p for p in ("dense.md","trials.py","layout.h","dense.metal","dense.mm")])

def build():
    flags="clang++ -O3 -std=c++20 -DACCELERATE_NEW_LAPACK -mcpu=apple-m4 -ffp-contract=off -fno-fast-math -Wall -Wextra -Werror -fobjc-arc -dynamiclib -framework Foundation -framework Metal -framework Accelerate".split()
    run_guarded(flags+[str(HERE/"dense.mm"),"-o",str(BUILD/"dense.dylib")],"dense-compile")

@lru_cache(maxsize=1)
def runtime():
    lib=native("dense.dylib")
    p,i=C.c_void_p,C.c_int
    for name,args,ret in [("tk_error",[],C.c_char_p),("tk_active",[],C.c_size_t),
            ("tk_metal_starts",[p,i,p,p],i),("prepare_dense",[],i),
            ("step_dense",[p,i,p,i,p,p,p],i),("tk_step",[p,i,p,i]+[p]*7,i)]:
        f=getattr(lib,name)
        f.argtypes=args
        f.restype=ret
    if lib.prepare_dense():
        raise RuntimeError(lib.tk_error().decode())
    meter("dense",lib.tk_active())
    return lib

def relative(v,r):
    r=np.asarray(r,"d")
    v=np.asarray(v,"d")
    return float(1.e6*np.linalg.norm(v-r)/max(np.linalg.norm(r),1.e-30))

def cuts(raw):
    a=runtime()
    n=len(raw)
    ix=np.empty(n//2+2,"u4")
    m=a.tk_metal_starts(ptr(raw),n,ptr(ix),None)
    if m<1:
        raise RuntimeError(a.tk_error().decode())
    return ix[:m+1]

def gpu(x,ix,w):
    a=runtime()
    v=w.copy()
    g=np.empty_like(w)
    stats=np.empty(len(METRICS),"d")
    if a.step_dense(ptr(x),len(x),ptr(ix),len(ix)-1,ptr(v),ptr(g),ptr(stats)):
        raise RuntimeError(a.tk_error().decode())
    meter("dense",a.tk_active())
    obs=dict(zip(METRICS,map(float,stats)))
    assert obs["padded_rows"]==(-(len(ix)-1))%64 and obs["target_count"]==8*(len(ix)-1)
    assert np.isfinite(g).all() and np.isfinite(v).all()
    return obs,g,v

def cpu(x,ix,w,trace=False):
    a=runtime()
    v=w.copy()
    g,f,h=(np.zeros_like(w)for _ in range(3))
    stats=np.empty(len(causal.TIMES),"d")
    n=len(ix)-1
    inp=np.empty((n,64),"f") if trace else None
    y=np.empty((n,8),"u1") if trace else None
    if a.tk_step(ptr(x),len(x),ptr(ix),n,ptr(v),ptr(g),ptr(f),ptr(h),ptr(stats),
                 ptr(inp)if trace else None,ptr(y)if trace else None):
        raise RuntimeError("Reference update")
    return dict(zip(causal.TIMES,map(float,stats))),g,v,inp,y

def reference64(w,x,y):
    # Rebuild the objective directly. This small reference is limited to generated cases.
    assert 0<len(x)<=4096
    v=w.astype("d")
    h=np.tanh(x.astype("d")@v[:4096].reshape(64,64))
    W=v[4096:-2048].reshape(8,64,256)
    bias=v[-2048:].reshape(8,256)
    grad=np.zeros_like(v)
    derivative=np.zeros_like(h)
    loss=0.
    for j in range(8):
        logits=h@W[j]+bias[j]
        logits-=logits.max(1)[:,None]
        exp=np.exp(logits)
        sums=exp.sum(1)
        ix=(np.arange(len(x)),y[:,j])
        loss+=np.sum(np.log(sums)-logits[ix])
        scores=exp/sums[:,None]
        scores[ix]-=1
        grad[-2048:].reshape(8,256)[j]=scores.sum(0)
        grad[4096:-2048].reshape(8,64,256)[j]=np.ravel(h.T@scores).reshape(64,256)
        derivative+=scores@W[j].T
    grad[:4096]=(x.T@(derivative*(1.-h*h))).ravel()
    grad/=y.size
    return float(loss/y.size),grad,v-.001*grad/(np.abs(grad)+1.e-8)

def qualify():
    rng=np.random.default_rng(867)
    runtime()
    tests=[]
    for n in (1,2,7,17,257,511,1021,4099,5573,8189,8193,12439,19199):
        raw=rng.integers(0,256,n,dtype="u1")
        ix=cuts(raw)
        import codec
        assert np.array_equal(ix,codec.starts(raw))
        w=causal.initial(n)
        obs,g,v=gpu(raw,ix,w)
        _,_,_,x,y=cpu(raw,ix,w,True)
        loss,target,updated=reference64(w,x,y)
        tests.append(dict(n=n,count=len(ix)-1,gradient_ppm=relative(g,target),
           state_ppm=relative(v,updated),loss_abs=abs(loss-obs["mean_nats"])))
    # Fit the dense model on a fixed numerical stream, using the same update at each step.
    raw=rng.integers(0,256,4137,dtype="u1")
    ix=cuts(raw)
    w=causal.initial(13)
    fitted=[]
    for step in range(161):
        obs,g,v=gpu(raw,ix,w)
        if step in (0,160):
            _,_,_,x,y=cpu(raw,ix,w,True)
            loss,target,updated=reference64(w,x,y)
            fitted.append(dict(step=step,gradient_ppm=relative(g,target),state_ppm=relative(v,updated),
               mean_nats=obs["mean_nats"],loss_abs=abs(loss-obs["mean_nats"])))
        w=v
    high={k:max(r[k]for r in tests+fitted) for k in ("gradient_ppm","state_ppm","loss_abs")}
    print("Dense qualification",high,"fitted",fitted,flush=True)
    assert fitted[1]["mean_nats"]<fitted[0]["mean_nats"] and high["gradient_ppm"]<10 and high["state_ppm"]<10
    assert high["loss_abs"]<1.e-5
    return dict(tests=tests,fit=fitted,maximum=high,changed_cuts=0)

def full(seed):
    from datasets import training_mix
    source=training_mix(seed)
    n=100000000
    x=np.frombuffer((source*(n//len(source)+1))[:n],"u1")
    base=read(OUT/"step"/f"{seed}.json")
    assert checksum(x)==base["input_sha256"]
    runtime()
    begin=time.perf_counter()
    ix=cuts(x)
    boundary=time.perf_counter()-begin
    w=causal.initial(seed)
    obs,g,v=gpu(x,ix,w)
    elapsed=time.perf_counter()-begin
    high=budget()
    assert len(ix)-1==base["count"] and checksum(ix)==base["starts_sha256"]
    assert obs["target_count"]==base["target_count"] and obs["reversed_merges"]==base["reversed_merges"]
    # Independent, untimed CPU replay from identical parameters and boundaries.
    ref,gr,vr,_,_=cpu(x,ix,w)
    diff=dict(mean_nats_abs=abs(obs["mean_nats"]-ref["mean_nats"]),
        gradient_ppm=relative(g,gr),state_ppm=relative(v,vr),gradient_cpu=checksum(gr),state_cpu=checksum(vr),
        gradient_cpu_equal=checksum(gr)==base["gradient_sha256"],state_cpu_equal=checksum(vr)==base["state_sha256"])
    print("100M dense pass",seed,elapsed,"s",diff,flush=True)
    return dict(seed=seed,n=n,count=len(ix)-1,source=checksum(x),cuts=checksum(ix),
            gradient=checksum(g),state=checksum(v),stats=obs,parity=diff,boundary_s=boundary,
            total_s=elapsed,step_memory=high,device_bytes=runtime().tk_active(),rate=n/elapsed)

def valid(report):
    assert report["enrollment"]==digest(LOCK) and report["primary"]==check()
    for r,seed in zip(report["runs"],SEEDS,strict=True):
        base=read(OUT/"step"/f"{seed}.json")
        d=r["data"]
        assert d["n"]==100000000 and d["count"]==base["count"] and d["source"]==base["input_sha256"]
        assert d["stats"]["target_count"]==8*d["count"] and d["cuts"]==base["starts_sha256"]
        assert (d["parity"]["gradient_cpu"]==base["gradient_sha256"])==d["parity"]["gradient_cpu_equal"]
        assert (d["parity"]["state_cpu"]==base["state_sha256"])==d["parity"]["state_cpu_equal"]
        assert d["stats"]["padded_rows"]<64 and d["stats"]["gradient_norm"]>0 and d["stats"]["update_norm"]>0
        assert r["resources"]["combined"]<6500000000 and r["resources"]["offline"]
    print("Dense runs",len(report["runs"]),"peak gradient ppm",max(r["data"]["parity"]["gradient_ppm"] for r in report["runs"]))

def main():
    cli=argparse.ArgumentParser()
    op=cli.add_mutually_exclusive_group(required=True)
    for k in ("freeze","measure","qualify","check","replay"):
        op.add_argument("--"+k,action="store_true")
    op.add_argument("--one",help=argparse.SUPPRESS)
    cmd=cli.parse_args()
    reserve(64<<20)
    TEMP.mkdir(parents=True,exist_ok=True)
    if cmd.one=="qualify":
        record(TEMP/"qualification.json",qualify(),replace=True)
        return
    if cmd.qualify or cmd.freeze or cmd.replay:
        build()
        stat=run_guarded([sys.executable,"-B",__file__,"--one","qualify"],"dense-qualification")
        proof=read(TEMP/"qualification.json")
        if cmd.qualify:
            return
        if cmd.freeze:
            with LOCK.open("xb") as f:
                f.write(manifest())
            LOCK.chmod(0o444)
            record(DATA/"qualification.json",dict(qualification=proof,resources=stat))
            return
        assert read(DATA/"qualification.json")["qualification"]==proof
    if manifest()!=LOCK.read_bytes():
        raise ValueError("Dense enrollment changed")
    path=DATA/"results.json"
    if cmd.check:
        valid(read(path))
        return
    if not (OUT/"summary.json").is_file():
        raise ValueError("Primary summary required")
    if cmd.one:
        seed=int(cmd.one)
        assert seed in SEEDS
        record(TEMP/f"{seed}.json",full(seed),replace=True)
        return
    if cmd.measure:
        if path.exists() or (ROOT/"RELEASE.sha256").exists():
            raise FileExistsError("Use --replay")
        build()
    rows=[]
    for seed in SEEDS:
        stat=run_guarded([sys.executable,"-B",__file__,"--one",str(seed)],f"dense-{seed}")
        rows.append(dict(data=read(TEMP/f"{seed}.json"),resources=stat))
    result=dict(phase="exploratory",enrollment=digest(LOCK),primary=check(),runs=rows)
    valid(result)
    if cmd.measure:
        record(path,result)
    else:
        for new,old in zip(rows,read(path)["runs"],strict=True):
            for field in ("count","source","cuts","gradient","state","parity"):
                assert new["data"][field]==old["data"][field]

if __name__=="__main__":
    main()
