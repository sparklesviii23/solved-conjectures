#!/usr/bin/env python3
# (c) 2026 Vlad-Andrei Pomirleanu
"""Two secondary checks, separately enrolled and replayed."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from bootstrap import bind
bind()

import argparse
import time
from statistics import median,mean
import numpy as np
from common import OUT, ROOT, record, read, checksum, digest, run_guarded, AUTHOR, reserve
from enrollment import check,roster
from schedule import SEEDS,DOMAINS,SPEC

SOURCE=Path(__file__).resolve()
LOCK=SOURCE.with_suffix(".sha256")
DATA=OUT/"supplement/refinements"
TEMP=ROOT/".work/refinements"
K=256

def manifest():
    check()
    return roster([SOURCE,SOURCE.with_suffix(".md")])

def reassign(x,raw,feats):
    import acoustic as a
    ids=a.nearest(feats,a.descriptor(raw))
    count=np.bincount(ids,minlength=K)
    low=np.flatnonzero(count<len(x)/(8*K))
    sums=np.column_stack([np.bincount(ids,v,minlength=K) for v in x.T])
    centers=sums/np.maximum(count,1)[:,None]
    centers[count==0]=raw[count==0]
    error=np.sum((x.astype("d")-centers[ids])**2,axis=1)
    loss=np.bincount(ids,error,minlength=K)
    donors=[k for k in np.argsort(-loss,kind="stable") if count[k]>=len(x)/(2*K)]
    for i,j in zip(low,donors):
        samples=x[ids==j].astype("d")
        z=samples-centers[j]
        axis=np.linalg.eigh(z.T@z)[1][:,-1]
        if axis[np.argmax(np.abs(axis))]<0:
            axis*=-1
        sorted_samples=samples[np.argsort(z@axis,kind="stable")]
        k=len(sorted_samples)//2
        if k:
            centers[i]=np.mean(sorted_samples[:k],axis=0)
            centers[j]=np.mean(sorted_samples[k:],axis=0)
    return np.rint(centers).clip(-32768,32767).astype("i4"),min(len(low),len(donors))

def refit(seed):
    from speech import restore,sample
    import acoustic as a
    rng=np.random.default_rng(seed)
    x=sample("train",rng,49152)
    v=sample("val",rng,8192)
    assert len(x)==49152 and len(v)==8192
    raw=a.lift(restore(seed)["theta"],True)
    train=a.descriptor(x)
    val=a.descriptor(v)
    best=None
    curve=[]
    for step in range(1,17):
        raw,split=reassign(x,raw,train)
        descriptors=a.descriptor(raw)
        train_hist=np.bincount(a.nearest(train,descriptors),minlength=K)
        ix=a.nearest(val,descriptors)
        mse=float(np.mean((v.astype("d")-raw[ix])**2))
        rare=int(np.sum(train_hist<len(x)/(8*K)))
        row=dict(iteration=step,split=split,rare=rare,val_mse=mse,minimum=int(train_hist.min()))
        curve.append(row)
        key=(rare,mse,step)
        if best is None or key<best:
            chosen=a.lift(raw)
            best=key
    assert np.array_equal(a.lift(a.lift(chosen,True)),chosen)
    np.save(TEMP/f"book-{seed}.npy",chosen,allow_pickle=False)
    return dict(seed=seed,selection=best[-1],trace=curve,table=checksum(chosen),
                train=checksum(x),validation=checksum(v))

def listen(seed):
    from datasets import clips
    import acoustic as a
    fit=read(TEMP/f"fit-{seed}.json")
    book=np.load(TEMP/f"book-{seed}.npy",allow_pickle=False)
    assert checksum(book)==fit["table"]
    count=np.zeros(K,"i8")
    unpadded=count.copy()
    sn=err=lsd=enc=dec=0.
    n=blocks=bins=0
    import hashlib
    output=hashlib.sha256()
    for speaker,key,pcm in clips("test"):
        for i in range(0,len(pcm),32000):
            x=pcm[i:i+32000]
            if not len(x):
                continue
            padded=np.pad(x,(0,(-len(x))%a.STEP))
            ids,y,fwd,bwd=a.compact("Θ-Tok compact",padded,dict(theta=book),seed+i)
            y=y[:len(x)]
            assert ids.nbytes*16==len(padded)
            count+=np.bincount(ids,minlength=K)
            unpadded+=np.bincount(ids[:len(x)//16],minlength=K)
            enc+=fwd
            dec+=bwd
            err+=float(np.sum((x.astype("d")-y)**2))
            sn+=float(np.sum(x.astype("d")**2))
            n+=len(x)
            blocks+=1
            if len(x)>=512:
                spectrum=a.spectral(x,y)
                lsd+=float(spectrum.sum())
                bins+=len(spectrum)
            output.update(ids)
            output.update(y)
    bits=8*int(count.sum())
    enrolled=read(OUT/"t3"/f"test_{seed}.json")["rows"][1]
    assert n==enrolled["n"] and bits==enrolled["bits"] and blocks==enrolled["records"]
    return dict(seed=seed,table=fit["table"],samples=n,blocks=blocks,bits=bits,rate=bits/n,
        encode_s=enc,decode_s=dec,real_time=n/16000/(enc+dec),snr_db=float(10*np.log10(sn/err)),
        lsd_db=lsd/bins,usage=count.tolist(),complete_usage=unpadded.tolist(),
        unused=int(sum(count==0)),unused_complete=int(sum(unpadded==0)),output=output.hexdigest())

def blocked(seed,domain):
    import codec
    from datasets import site_data
    x,_=site_data(domain)
    v=x.view("u1").reshape(-1)
    offset=(seed*4093)%len(v)
    size=SPEC["T1"]["baseline_block"]
    n=SPEC["T1"]["sizes"][-1]
    assert size==65536 and n==100000000
    blocks=0
    forward=inverse=0.
    spans=packed=0
    period=np.tile(v,1+(size+len(v)-1)//len(v))
    start=time.perf_counter()
    for i in range(0,n,size):
        begin=(offset+i)%len(v)
        k=min(size,n-i)
        source=period[begin:begin+k]
        assert len(source)==k
        enc,dec,b,tokens=codec.scaling(source,k,1)[0]
        forward+=float(enc)
        inverse+=float(dec)
        packed+=int(b)
        spans+=int(tokens)
        blocks+=1
    loop_s=time.perf_counter()-start
    return dict(seed=seed,domain=domain,offset=offset,bytes=n,blocks=blocks,changed_bits=0,
        tape_bytes=packed,tokens=spans,encode_bytes_s=n/forward,decode_bytes_s=n/inverse,loop_s=loop_s)

def jobs():
    for key in ("fit","test"):
        for seed in SEEDS:
            yield f"{key}-{seed}"
    for d in DOMAINS:
        for seed in SEEDS:
            yield f"{d}-{seed}"

def worker(job):
    assert job in set(jobs())
    key,s=job.split("-")
    seed=int(s)
    if key=="fit":
        row=refit(seed)
    elif key=="test":
        for other in SEEDS:
            assert (TEMP/f"fit-{other}.json").exists()
        row=listen(seed)
    else:
        row=blocked(seed,key)
    record(TEMP/(job+".json"),row,replace=True)

def summarize(rows):
    assert set(rows)==set(jobs())
    tests=[]
    for seed in SEEDS:
        fit=rows[f"fit-{seed}"]["row"]
        test=rows[f"test-{seed}"]["row"]
        assert test["table"]==fit["table"] and test["bits"]==sum(test["usage"])*8
        assert min(fit["trace"],key=lambda z:(z["rare"],z["val_mse"],z["iteration"]))["iteration"]==fit["selection"]
        assert test["unused_complete"]==sum(k==0 for k in test["complete_usage"])
        assert test["unused"]==sum(k==0 for k in test["usage"])
        tests.append(test)
    audio={k:mean(t[k] for t in tests) for k in ("snr_db","lsd_db","rate","real_time")}
    audio.update(unused=max(t["unused"]for t in tests),unused_complete=max(t["unused_complete"]for t in tests),
                 min_complete=min(min(t["complete_usage"])for t in tests))
    for k in ("fit","test"):
        audio[k+"_peak"]=max(rows[f"{k}-{seed}"]["resources"]["combined"] for seed in SEEDS)
    scale={}
    for d in DOMAINS:
        v=[rows[f"{d}-{seed}"]for seed in SEEDS]
        for y in v:
            assert y["row"]["changed_bits"]==0 and y["row"]["bytes"]==100000000
        scale[d]={k:median(r["row"][k]for r in v)for k in ("encode_bytes_s","decode_bytes_s","loop_s","tape_bytes")}
        scale[d]["peak"]=max(r["resources"]["combined"] for r in v)
    print("Blocked streams",len(scale),"acoustic check",audio)
    return dict(phase="exploratory",source_lock=digest(LOCK),primary_lock=check(),audio=audio,blocked=scale,rows=rows)

def main():
    cli=argparse.ArgumentParser()
    group=cli.add_mutually_exclusive_group(required=True)
    for k in ("freeze","measure","check","replay"):
        group.add_argument("--"+k,action="store_true")
    group.add_argument("--one",help=argparse.SUPPRESS)
    args=cli.parse_args()
    reserve(64<<20)
    if args.freeze:
        with LOCK.open("xb") as f:
            f.write(manifest())
        LOCK.chmod(0o444)
        return
    if manifest()!=LOCK.read_bytes():
        raise ValueError("Secondary enrollment drift")
    if args.one:
        worker(args.one)
        return
    dest=DATA/"results.json"
    if args.check:
        found=read(dest)
        assert found==dict(summarize(found["rows"]),author=AUTHOR)
        return
    if not (OUT/"summary.json").is_file():
        raise ValueError("Primary summary required")
    if args.measure and ((ROOT/"RELEASE.sha256").exists() or dest.exists()):
        raise FileExistsError("Use --replay")
    TEMP.mkdir(parents=True,exist_ok=True)
    rows={}
    for key in jobs():
        stat=run_guarded([sys.executable,"-B",__file__,"--one",key],key)
        rows[key]=dict(resources=stat,row=read(TEMP/(key+".json")))
    report=summarize(rows)
    if args.measure:
        record(dest,report)
    else:
        old=read(dest)
        for key in jobs():
            for field,value in rows[key]["row"].items():
                if field not in ("encode_s","decode_s","real_time","encode_bytes_s","decode_bytes_s","loop_s"):
                    assert old["rows"][key]["row"][field]==value,(key,field)

if __name__=="__main__":
    main()
