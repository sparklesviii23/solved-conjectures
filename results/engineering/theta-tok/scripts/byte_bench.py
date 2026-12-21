# (c) 2026 Vlad-Andrei Pomirleanu
"""T1. Extent-based cut matching and codec timing, including the inverse."""
import math
from pathlib import Path
import time
import numpy as np
from common import OUT, ROOT, budget, checksum, digest, record, read, reserve
from datasets import SEEDS, site_data, training_mix
from subwords import Model,NAMES,SHORT
import codec
import device
import causal

DOMAINS=("text","reference","speech","coordinates","scan")
SHIFTS=(1,2,3,5,7,13,31)
SIZES=(32768,131072,1048576,8388608,33554432,100000000)

def vocab(kind,seed):
    return OUT/"vocab"/f"{SHORT[kind]}_{seed}.bin"

def fit(seed):
    sample=training_mix(seed)
    span=max(2,min(32,round(len(sample)/(len(codec.starts(sample))-1))))
    roster=[]
    for k in range(6):
        dst=vocab(k,seed)
        dst.parent.mkdir(exist_ok=True,parents=True)
        started=time.perf_counter()
        model=Model(k,sample,span,dst)
        elapsed=time.perf_counter()-started
        ix,ids=model.segment(sample[:8192])
        loaded=Model(k,path=dst,load=True)
        assert np.array_equal(loaded.segment(sample[:8192])[1],ids)
        roster.append(dict(name=NAMES[k],seconds=elapsed,span=span,sha256=digest(dst),
                           n_vocab=32768 if k<2 else None,start_count=len(ix)-1))
    record(OUT/"vocab"/f"seed_{seed}.json",dict(seed=seed,models=roster,source=checksum(sample)))

def restore(kind,seed):
    dst=vocab(kind,seed)
    assert digest(dst)==read(OUT/"vocab"/f"seed_{seed}.json")["models"][kind]["sha256"]
    return Model(kind,path=dst,load=True)

def overlap(old,new,delta,n,h):
    """Match both ends of a token. Only fully interior intervals count."""
    old=np.ascontiguousarray(old,"u4")
    new=np.ascontiguousarray(new,"u4")
    out=np.zeros(6,"u8")
    f=codec.lib().tk_overlap
    f.argtypes=[codec.P,codec.I,codec.P,codec.I,codec.I,codec.I,codec.I,codec.P]
    f.restype=codec.I
    err=f(codec.ptr(old),len(old)-1,codec.ptr(new),len(new)-1,delta,n,h,codec.ptr(out))
    if err:
        raise ValueError("Invalid interior")
    a,b,common,cuts,left,right=map(int,out)
    return dict(shift=delta,base=a,after=b,matches=common,
                fraction=common/max(1,a),jaccard=common/max(1,a+b-common),
                boundary_symdiff=left+right-2*cuts,cut_match=cuts/max(1,left))

def rigid(x,seed):
    base=codec.starts(x,2)
    result=[]
    for axis,sign in (((1,0,2),(1,-1,1)),((2,0,1),(1,1,1)),((0,2,1),(-1,1,1))):
        y=(x[:,axis].astype("i8")*sign+[1123,814,-121]).astype("i4")
        assert np.linalg.det(np.eye(3)[list(axis)]*np.array(sign)[:,None])>0
        alt=codec.starts(y,2)
        result.append(dict(overlap(base,alt,0,len(x),0),kind='lattice'))
    rng=np.random.default_rng(seed)
    arr=x.astype('d')
    for _ in range(37):
        q,_=np.linalg.qr(rng.standard_normal((3,3)))
        q[:,2]*=np.linalg.det(q)
        idx,error=codec.intrinsic(arr@q+rng.standard_normal(3)*100)
        result.append(dict(overlap(base,idx,0,len(x),0),kind='intrinsic',round_error=error))
    return result

def one_domain(kind,seed,domain):
    model=restore(kind,seed)
    x,mode=site_data(domain)
    raw=x.view("u1").reshape(-1)
    stride=len(raw)//len(x)
    rng=np.random.default_rng(seed)
    prefix=x[rng.integers(len(x),size=31)]
    start=time.perf_counter()
    if kind==4:
        tape=codec.encode(x,mode)
        encoded=time.perf_counter()-start
        start=time.perf_counter()
        y=codec.decode(tape,x.dtype,shape=x.shape,mode=mode)
        decoded=time.perf_counter()-start
        diff=int(np.bitwise_count(y.view("u1")^x.view("u1")).sum())
        size=len(tape)
        original=codec.starts(x,mode)
        tokens=len(original)-1
        factor=1
    else:
        encoded,decoded,tokens,size,diff,_,_=model.measure(raw,len(raw))
        original=model.segment(raw)[0]
        factor=stride
    if kind in (0,1,2,4): assert not diff
    shifts=[]
    for delta in SHIFTS:
        perturbed=np.concatenate([prefix[:delta],x],axis=0)
        if kind==4:
            shifted=codec.starts(perturbed,mode)
        else:
            shifted=model.segment(perturbed.view("u1").ravel())[0]
        z=overlap(original,shifted,delta*factor,len(x)*factor,(72 if mode==1 else 40)*factor)
        z["shift_sites"]=delta
        shifts.append(z)
    elapsed=encoded+decoded
    entropy=None
    if kind==4 and not mode:
        start=time.perf_counter()
        ans=codec.ans_encode(x)
        mid=time.perf_counter()
        restored=codec.ans_decode(ans)
        end=time.perf_counter()
        assert np.array_equal(x,restored)
        entropy=dict(bytes=len(ans),bpb=8*len(ans)/len(x),encode_rate=len(x)/(mid-start),
                     decode_rate=len(x)/(end-mid),changed_bits=0,sha256=checksum(ans))
    row=dict(method=NAMES[kind],domain=domain,seed=seed,sites=len(x),bytes=len(raw),
             shape=list(x.shape),site_bytes=stride,mode=mode,sha256=checksum(raw),packed_bytes=int(size),
             tokens=int(tokens),rows_per_token=len(x)/tokens,byte_ratio=len(raw)/size,
             changed_bits=int(diff),seconds=elapsed,encode_sites_s=len(x)/encoded,decode_sites_s=len(x)/decoded,
             encode_bytes_s=len(raw)/encoded,decode_bytes_s=len(raw)/decoded,
             ans=entropy,shifts=shifts,mean_shift=float(np.mean([s["fraction"] for s in shifts])),
             proper_rotations=rigid(x,seed) if mode==2 and kind==4 else [],memory=budget())
    return row

def domain_bench(domain,seed):
    rows=[one_domain(k,seed,domain) for k in range(6)]
    print(domain,seed,[(r["method"],round(r["mean_shift"]*100,3),r["changed_bits"]) for r in rows],flush=True)
    record(OUT/"t1"/f"{domain}_{seed}.json",dict(seed=seed,rows=rows))

def scale(kind,seed,domain):
    model=restore(kind,seed)
    x,_=site_data(domain)
    v=x.view("u1").reshape(-1)
    start=(seed*4093)%len(v)
    raw=np.concatenate([v[start:],v[:start]])
    rows=[]
    for n in SIZES:
        if kind==4:
            enc,dec,size,tokens=codec.scaling(raw,n,1)[0]
            diff=0
        else:
            enc,dec,tokens,size,diff,_,_=model.measure(raw,n)
        if kind in (0,1,2,4): assert diff==0
        rows.append(dict(n=n,encode_s=enc,decode_s=dec,encode_rate=n/enc,
                         decode_rate=n/dec,packed_bytes=int(size),tokens=int(tokens),
                         changed_bits=int(diff),memory=budget()))
    print(domain,seed,NAMES[kind],round(rows[-1]["encode_rate"]/1e6,2),"MB/s",flush=True)
    record(OUT/"scaling"/f"{domain}_{SHORT[kind]}_{seed}.json",
           dict(method=NAMES[kind],seed=seed,domain=domain,offset=start,rows=rows))

def full_step(seed):
    raw=training_mix(seed)
    seq=(raw*(100000000//len(raw)+1))[:100000000]
    # The Metal pipeline is compiled before timing, with a disjoint warm-up.
    device.bank()
    row=causal.step(seq,seed)
    assert row["n"]==100000000 and row["target_count"]==row["count"]*8
    assert row["gradient_norm"]>0 and row["update_norm"]>0
    row.update(input_sha256=checksum(seq),period=len(raw))
    record(OUT/"step"/f"{seed}.json",row)
    print("Step",seed,row["count"],round(row["total_s"],3),row["peaks"],flush=True)
