# (c) 2026 Vlad-Andrei Pomirleanu
"""T3. Speaker-disjoint fitting, validation and streamed measurement."""
import numpy as np
import time
from common import OUT, AUTHOR, budget, record, read, digest
from datasets import clips
import acoustic as a
import codec

METHODS=("Θ-Tok lossless","Θ-Tok compact","Mel 50 Hz","VQ-VAE","FSQ")

def sample(split,rng,limit):
    selected=[]
    for _,_,x in clips(split):
        raw=x[:len(x)//16*16].reshape(-1,16)
        n=min(len(raw),1024)
        if n:
            selected.append(raw[rng.choice(len(raw),n,replace=False)])
    pool=np.vstack(selected)
    return pool[rng.choice(len(pool),min(limit,len(pool)),replace=False)]

def learn(seed,train,val,small=False):
    rng=np.random.default_rng(seed)
    book,trace=a.theta_train(train,val,rng,iterations=3 if small else 24)
    levels=a.scalar_train(train)
    net,lcurve=a.vae_train(train,val,rng,steps=100 if small else 2000)
    return dict(theta=book,levels=levels,vae=net),dict(theta_mse=trace,vae_mse=lcurve)

def fit(seed):
    rng=np.random.default_rng(seed)
    x=sample("train",rng,49152)
    v=sample("val",rng,8192)
    state,training=learn(seed,x,v)
    out=OUT/"t3"
    out.mkdir(exist_ok=True,parents=True)
    file=out/f"sound_{seed}.npz"
    arrays={"theta":state["theta"]}
    for k in ("levels","vae"):
        arrays.update({k+str(j):t for j,t in enumerate(state[k])})
    np.savez(file,author=AUTHOR,**arrays)
    record(out/f"fit_{seed}.json",dict(seed=seed,train=len(x),val=len(v),curves=training,
                                      weights=digest(file),memory=budget()))

def restore(seed):
    path=OUT/"t3"/f"sound_{seed}.npz"
    if digest(path)!=read(OUT/"t3"/f"fit_{seed}.json")["weights"]:
        raise ValueError("Acoustic identity")
    with np.load(path) as d:
        return dict(theta=d["theta"],vae=[d["vae"+str(i)] for i in range(10)],
                    levels=[d["levels"+str(i)] for i in range(3)])

def evaluate(seed,samples,state):
    totals={k:dict(energy=0.,error=0.,lsd=0.,bins=0,n=0,bits=0,changed_bits=0,
                   seconds_encode=0.,seconds_decode=0.,codes=np.zeros(256,"i8"),records=0) for k in METHODS}
    example=None
    for speaker,key,pcm in samples:
        for i in range(0,len(pcm),32000):
            x=pcm[i:i+32000]
            if len(x)==0:
                continue
            for k,stats in totals.items():
                if k==METHODS[0]:
                    t=time.perf_counter()
                    tape=codec.encode(x,1)
                    mid=time.perf_counter()
                    y=codec.decode(tape,"i2",shape=x.shape,mode=1)
                    fwd,bwd=mid-t,time.perf_counter()-mid
                    bits=len(tape)*8
                    assert np.array_equal(x,y)
                else:
                    # Equal final zero-padding for all four constant-rate comparisons.
                    padded=np.pad(x,(0,(-len(x))%a.STEP))
                    codes,y,fwd,bwd=a.compact(k,padded,state,seed+i)
                    y=y[:len(x)]
                    bits=codes.nbytes*8
                    if k!="Mel 50 Hz":
                        stats["codes"]+=np.bincount(codes,minlength=256)
                stats["n"]+=len(x)
                stats["records"]+=1
                stats["bits"]+=bits
                stats["changed_bits"]+=int(np.bitwise_count(x.view("u2")^y.view("u2")).sum())
                stats["energy"]+=float(np.sum(x.astype("d")**2))
                stats["error"]+=float(np.sum((x.astype("d")-y)**2))
                stats["seconds_encode"]+=fwd
                stats["seconds_decode"]+=bwd
                if len(x)>=512:
                    z=a.spectral(x,y)
                    stats["lsd"]+=float(z.sum())
                    stats["bins"]+=len(z)
                if example is None and k==METHODS[1] and len(x)>=8192 and np.max(np.abs(x.astype("i4")))>1000:
                    j=int(np.argmax(np.abs(x.astype("i4"))))
                    left=max(0,min(len(x)-512,j-256))
                    example=dict(key=key,speaker=speaker,first=i+left,source=x[left:left+512].tolist(),
                                 compact=y[left:left+512].tolist())
    rows=[]
    for k,s in totals.items():
        usage=s.pop("codes")
        if not s["n"] or not s["bins"]:
            raise ValueError("Empty signal")
        row=dict(**s,method=k,snr_db=float(10*np.log10(s["energy"]/s["error"])) if s["error"] else None,
                 lsd_db=s["lsd"]/s["bins"],bits_sample=s["bits"]/s["n"],
                 rtf=s["n"]/16000/(s["seconds_encode"]+s["seconds_decode"]),
                 dead_percent=100*int(np.sum(usage==0))/256 if usage.any() else None,
                 usage=usage.tolist() if usage.any() else None)
        rows.append(row)
    if len(set(s["bits"] for s in rows[1:]))!=1:
        raise ValueError("Rate mismatch")
    import resource
    peaks=budget()
    peaks["decoder_rss"]=resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss
    peaks["combined"]+=peaks["decoder_rss"]
    return dict(seed=seed,rows=rows,excerpt=example,peaks=peaks)

def run(seed):
    result=evaluate(seed,clips("test"),restore(seed))
    print(seed,[(s["method"],s["snr_db"],s["dead_percent"]) for s in result["rows"]],flush=True)
    record(OUT/"t3"/f"test_{seed}.json",result)
