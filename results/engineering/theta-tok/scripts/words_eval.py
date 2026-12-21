# (c) 2026 Vlad-Andrei Pomirleanu
"""T4. Evaluate the two fixed four-symbol partitions, once per distinct observation."""
from collections import defaultdict
import hashlib
import pickle
import time
import numpy as np
from common import OUT, checksum, record, read, digest, budget
from custody_tok import archive
from bridge import enter,sync,coefficients,pinned,V3,V4,METHODS,KEYS,SEEDS
from datasets import require
import motifs

def legacy(task,seed):
    from omega.ops import Ops
    idx=SEEDS.index(seed)
    folder=V3/"results/locked"/f"{task}_{idx}"
    f=folder/"weights.npz"
    pinned(f)
    prior=read(V3/"protocol/prior.json")["by_task"][task]["logit"]
    o=Ops("mlx","metal")
    with np.load(f,allow_pickle=False) as state:
        w=o.convert(dict(state))
    o.sync(w)
    return o,w,float(prior)

def pooled(b,g,lossy):
    """Average each live oriented incidence in the quotient and retain its pullback."""
    from theta3.config import Config
    m,n=int(g.max())+1,len(g)
    if not 4<=m<=64:
        raise ValueError("Coarse order")
    valid=b["valid"]
    if b["layout"].dense:
        ij=np.arange(n*n,dtype="i").reshape(n,n)
    else:
        ij=b["adjoint"].copy()
    live=(ij<n*n)&valid
    ij[~live]=0
    key=g[ij//n]*m+g[ij%n]
    count=np.bincount(key[live],minlength=m*m)
    def quant(x):
        if not lossy:
            return np.ascontiguousarray(x,dtype="f")
        edge=np.maximum(np.max(np.abs(x),axis=tuple(range(x.ndim-1))),1.e-6)
        return np.ascontiguousarray(np.rint(x*7/edge)*edge/7,dtype="f")
    site=quant(motifs.mean(b["node"],g))
    active=(count.reshape(m,m)>0)&~np.eye(m,dtype=bool)
    z=dict(task="R1",layout=Config().layout(m),node=site,piv=np.arange(m,dtype="i"),
           valid=active,descriptor=b["descriptor"])
    for name in ("edge","moments","inject"):
        feat=b[name][live]
        y=np.column_stack([np.bincount(key[live],v,minlength=m*m) for v in feat.T])
        z[name]=quant((y/np.maximum(count[:,None],1)).reshape(m,m,-1))
    if m<64:
        z.update(layout=Config().layout(64),piv=np.arange(64,dtype="i"))
        for k in ("node","edge","moments","inject","valid"):
            dims=[(0,64-m)] if k=="node" else [(0,64-m)]*2
            z[k]=np.pad(z[k],dims+[(0,0)]*(z[k].ndim-len(dims)))
    return z,key.astype("i"),live

def active_bytes(b):
    return sum(int(b[k].nbytes) for k in ("node","piv","valid","descriptor","edge","moments","inject"))

def evaluate_word(op,w,prior,task,observed,kind):
    from theta3 import model
    from theta3.observations import chain_observation
    from theta3.config import Config
    from theta3.sheaf import support
    from theta3.trunk import trunk
    start=time.perf_counter()
    # Only the four symbol columns are supplied to preparation.
    b=model.prepare(dict(feats=observed),task)
    n=len(observed)
    if kind==0:
        fine=op.convert(b)
        bc=fine
        m=n
        tape_size=0
        storage=active_bytes(b)
    else:
        links=chain_observation(observed,Config())[2]
        g=motifs.rungs(n,links)
        m=int(g.max())+1
        z,key,live=pooled(b,g,kind==2)
        ports=motifs.ring_ports(m)
        tape_size=0
        for slot in ("initial","other"):
            t=motifs.restrict(b[slot],g,ports,6.08,kind==2)
            b[slot]=np.ascontiguousarray(t.prolong(t.centers),dtype="f")
            tape_size+=len(t.tape)+(0 if t.scale is None else t.scale.nbytes)
        bc=op.convert(z)
        fine=op.convert(b)
        storage=active_bytes(z)+tape_size+key.nbytes+g.nbytes
    op.sync(bc)
    core=time.perf_counter()
    support_c,site,raw=trunk(op,w,bc)
    op.sync((site,raw))
    end=time.perf_counter()
    if kind!=0:
        site=site[op.array(g)]
        raw=raw[:m,:m].reshape(m*m,-1)[op.array(key)]*op.array(live.astype("f"))[...,None]
        s=support(op,fine)
    else:
        s=support_c
    result=model.geometry(op,w,fine,s,site,raw,prior,False,Config(),False)
    x=op.numpy(result["X"]).copy()
    elapsed=time.perf_counter()-start
    if not np.isfinite(x).all():
        raise ValueError("Nonfinite geometry")
    return x,dict(groups=m,order=n,seconds=elapsed,core_s=end-core,tape_bytes=tape_size,
                  active_graph_bytes=storage,hash=checksum(x))

def egnn_word(observed,w,field):
    p,metrics,geo,guards=enter()
    start=time.perf_counter()
    # The archived interface also returns a reference container. Supply no target.
    o,_=p.continuity.ribbon(dict(feats=observed,X=np.zeros((len(observed),3),"f")),field)
    state=p.prepare(o)
    view=p.make_view(p.EQUI,state)
    ready=time.perf_counter()
    ans=p.infer(p.EQUI,view,w)
    end=time.perf_counter()
    x,_=p.correct(state,ans.y)
    size=view.x.nbytes+view.u.nbytes+view.near.nbytes
    return x,dict(groups=len(x),order=len(x),seconds=time.perf_counter()-start,core_s=end-ready,
                  active_graph_bytes=size,tape_bytes=0,hash=checksum(x))

def load_words(task):
    path=archive(task)
    ref=read(V3/"protocol/inventories.json")["archives"][task]
    if digest(path)!=ref:
        raise ValueError("Four-symbol archive")
    with path.open("rb") as f:
        return pickle.load(f)

def groups_for(task):
    table=load_words(task)
    groups=defaultdict(list)
    def key(e):
        v=np.ascontiguousarray(e["feats"][:,:4],"f")
        if not np.array_equal(v,np.eye(4)[v.argmax(1)]):
            raise ValueError("Alphabet")
        return checksum(v)
    for i,e in enumerate(table["test"]):
        groups[key(e)].append(i)
    inside=len(set(groups)&{key(e) for e in table["train"]})
    transfer=len(set(groups)&{key(e) for e in load_words("R1")["train"]})
    return groups,table["test"],inside,transfer

def run(task,kind,seed):
    require()
    p,metrics,geo,guards=enter()
    groups,rows,inside,transfer=groups_for(task)
    if kind==1:
        weights=coefficients("R1",2,seed)
        field=read(V4/"protocol/chain.json")
        predict=lambda v:egnn_word(v,weights,field)
    else:
        op,w,prior=legacy(task,seed)
        predict=lambda v:evaluate_word(op,w,prior,task,v,kind)
    # One unscored synchronization on a synthetic four-symbol alphabet.
    rng=np.random.default_rng(116)
    predict(np.eye(4,dtype="f")[rng.integers(4,size=64)])
    sync()
    truth=calls=hits=0
    metrics_rows=[]
    group_rows=[]
    matched=0
    if kind==0:
        prior_rows=read(V3/"results/locked"/f"{task}_{SEEDS.index(seed)}"/"result.json")["evaluation"]["rows"]
    for key,idx in groups.items():
        obs=np.ascontiguousarray(rows[idx[0]]["feats"][:,:4],dtype="f")
        x,stats=predict(obs)
        sync()
        refs=[geo.Reference(geo.vec(rows[i]["X"])) for i in idx]
        n=len(x)
        contact=metrics.chain_scores(x,refs)
        truth+=int(contact["pairs"])
        calls+=int(contact["calls"])
        hits+=int(contact["hits"])
        group_rows.append(dict(stats,cluster=key,multiplicity=len(idx),contacts=contact))
        for i,reference in zip(idx,refs):
            target=reference.x
            z,flip=geo.proper(x,target)
            bond=np.linalg.norm(np.diff(target,axis=0),axis=1)
            err=np.abs(np.linalg.norm(np.diff(x,axis=0),axis=1)-bond)
            metrics_rows.append(dict(index=i,n=n,rmsd=geo.rms(z-target),reflected=bool(flip),
                                     edge_mae=float(np.mean(err)),cluster=key))
            if kind==0:
                prior_x=np.array(prior_rows[i]["coordinates"],"f")
                matched+=int(np.array_equal(x,prior_x))
    seconds=sum(r["seconds"] for r in group_rows)
    n=sum(r["order"] for r in group_rows)
    m=sum(r["groups"] for r in group_rows)
    score=dict(rmsd=float(np.mean([r["rmsd"] for r in metrics_rows])),
               edge_mae=float(np.mean([r["edge_mae"] for r in metrics_rows])),
               reflected=float(np.mean([r["reflected"] for r in metrics_rows])),unit="Å",
               contacts=dict(truth=truth,calls=calls,hits=hits,recall=hits/max(truth,1),
                             precision=hits/max(calls,1),f1=2*hits/max(1,calls+truth)))
    data=dict(groups=m,factor=n/m,seconds=seconds,core_s=sum(r["core_s"] for r in group_rows),
              active_graph_bytes=max(r["active_graph_bytes"] for r in group_rows),
              tape_bytes=sum(r["tape_bytes"] for r in group_rows))
    result=dict(method=METHODS[kind],case=task,seed=seed,order=n,score=score,clusters=group_rows,
                entries=metrics_rows,shared_train=inside,shared_transfer=transfer,
                match_v3=matched if kind==0 else None,sites_s=n/seconds,timings=data,
                inference_peak=budget(),memory=budget())
    print(task,seed,METHODS[kind],len(rows),len(groups),round(score["rmsd"],3),matched,flush=True)
    record(OUT/"t4"/f"{task}_{KEYS[kind]}_{seed}.json",result)
