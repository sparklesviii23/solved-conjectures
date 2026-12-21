# (c) 2026 Vlad-Andrei Pomirleanu
"""T4. Paired geometric inference on original, scalar and lifted observation graphs."""
from dataclasses import dataclass
import gc
import time
import numpy as np
import motifs
from common import OUT, checksum, budget, record
from bridge import enter,sync,coefficients,warmup,observation,METHODS,KEYS

def total_bytes(*arrays):
    return sum(int(a.nbytes) for a in arrays if isinstance(a,np.ndarray))

def edges_bytes(p):
    return total_bytes(p.a,p.b,p.d,p.w)

def scene_size(chart):
    v=chart.frame
    return total_bytes(v.x,v.m,v.code,v.route,chart.sites,chart.pivots,chart.neighbours)

def projected(p,groups):
    pipeline,_,geo,_=enter()
    if not len(p):
        return geo.edges(),0.
    return pipeline.hierarchy.compress(p,groups)

def skeleton(o):
    p,_,g,_=enter()
    if o.tag=="M1-AllAtom":
        x,diagnostic=p.hierarchy.atom_assembly(o)
        scale=.52
    else:
        x,diagnostic=p.surface.locate(o)
        x=g.relax(x,o.local,29,.92,.004)
        scale=max(o.unit,.006*g.rms(x))
    return g.centre(x),scale

def chart_summary(chart):
    return dict(order=len(chart.frame),leaves=chart.stats["leaves"],
                schur_trace=chart.stats["residual"],negative_mass=chart.stats["negative_mass"],
                ports=int((chart.neighbours>=0).sum()),pivots=chart.stats["pivot_sha256"])

def closed_ports(near):
    idx=np.arange(len(near))
    good=total=0
    for j in range(near.shape[1]):
        k=near[:,j]
        valid=k>=0
        total+=int(valid.sum())
        good+=int((np.any(near[k]==idx[:,None],axis=1)&valid).sum())
    if total!=good:
        raise ValueError("Nonreciprocal ports")
    return good

def restriction(o,x,lossy):
    p,metrics,geo,guards=enter()
    if o.tag=="M1-AllAtom":
        group=geo.ids(o.meta["owner"])
    else:
        group=motifs.patches(len(x),o.local.a,o.local.b)
    centers=geo.vec(motifs.mean(x,group))
    if len(centers)<5:
        raise ValueError("Degenerate graph order")
    local,l0=projected(o.local,group)
    far,l1=projected(o.far,group)
    values=geo.vec(motifs.mean(o.info,group))
    first=np.full(len(centers),len(o),"i")
    np.minimum.at(first,group,np.arange(len(o),dtype="i"))
    reduced=geo.Observed(o.tag,o.name,values,geo.ids(o.chain[first]),local,far,o.unit)
    near=geo.reciprocal(reduced)
    nports=closed_ports(near)
    tape=motifs.restrict(x,group,near,o.unit,lossy)
    info=geo.features(reduced,centers)
    if lossy:
        # Sixteen levels per normalized scalar channel.
        info=geo.vec((np.round(np.clip(info,-2.,2.)*3.75+7.5)-7.5)/3.75)
    chart=geo.chart(info,near)
    stored=len(tape.tape)+total_bytes(tape.g,tape.centers,tape.scale,tape.basis,tape.near)
    meta=dict(tape_bytes=len(tape.tape),storage_bytes=stored,groups=len(centers),
              factor=len(x)/len(centers),port_count=nports,deficient=tape.deficient,
              intercept=[l0,l1],local_step=tape.step,internal_sha256=tape.stamp,
              chart=chart_summary(chart))
    return tape,reduced,chart,meta

def lifted(o,w,lossy):
    pipeline,metrics,geo,guards=enter()
    t=time.perf_counter()
    x,scale=skeleton(o)
    gtime=time.perf_counter()-t
    tape,coarse,chart,meta=restriction(o,x,lossy)
    full=scene_size(chart)+edges_bytes(coarse.local)+edges_bytes(coarse.far)+meta["storage_bytes"]
    frame=chart.frame
    extra=-len(frame)%64
    if extra:
        from theta4.core import Frame
        frame=Frame(np.pad(frame.x,((0,extra),(0,0))),np.pad(frame.m,((0,extra),(0,0))),
                    np.pad(frame.route,((0,extra//8),(0,0))),np.pad(frame.code,(0,extra)))
        full+=total_bytes(frame.x,frame.m,frame.route,frame.code)
    meta["padded_rows"]=len(frame)
    before=time.perf_counter()
    ans=pipeline.infer(pipeline.THETA,frame,w)
    after=time.perf_counter()
    # Coarse stress correction is followed by local-frame transport.
    c=geo.vec(tape.centers+2.*scale*np.tanh(ans.y[:len(coarse)]*.5))
    if len(coarse.local):
        proposal=geo.relax(c,coarse.local,2,.75,.3)
        c=.99*c+.01*proposal
    prolonged=geo.vec(tape.prolong(c))
    # Same fine stress and orientation test as the native path.
    state=pipeline.State(o,prolonged,chart,scale,{},None)
    output,_=pipeline.correct(state,np.zeros_like(prolonged))
    sync()
    elapsed=time.perf_counter()-t
    meta.update(seconds=elapsed,geometry_s=gtime,assembly_s=before-t-gtime,core_s=after-before,
                post_s=elapsed-(after-t),active_graph_bytes=full,device_bytes=ans.active)
    if o.tag=="M4":
        meta["cycles"]=motifs.chain_boundary(o.meta["faces"],tape.g)
    return output,meta

def raw(o,w,egnn):
    pipeline,_,geo,guards=enter()
    name=pipeline.EQUI if egnn else pipeline.THETA
    t=time.perf_counter()
    state=pipeline.prepare(o)
    begin=time.perf_counter()
    view=pipeline.make_view(name,state)
    ready=time.perf_counter()
    ans=pipeline.infer(name,view,w)
    after=time.perf_counter()
    x,_=pipeline.correct(state,ans.y)
    sync()
    elapsed=time.perf_counter()-t
    size=scene_size(state.chart)+edges_bytes(o.local)+edges_bytes(o.far)
    if egnn:
        size+=total_bytes(view.u,view.near)
    meta=dict(groups=len(o),factor=1.,chart=chart_summary(state.chart),seconds=elapsed,
              geometry_s=state.stats["geometry_s"],assembly_s=ready-t-state.stats["geometry_s"],
              core_s=after-ready,post_s=elapsed-(after-t),active_graph_bytes=size,
              device_bytes=ans.active,port_count=closed_ports(state.chart.neighbours))
    return x,meta

def metrics(o,x,ref):
    p,m,geo,guards=enter()
    target=ref.x
    if not np.isfinite(x).all() or x.shape!=target.shape:
        raise ValueError("Output extent")
    aligned,flip=geo.proper(x,target)
    rmsd=geo.rms(aligned-target)
    mae=float(m.bond_mae(x,target,o.local))
    out=dict(rmsd=rmsd,reflected=bool(flip),edge_mae=mae,edges=len(o.local),
             coordinate_sha256=checksum(np.ascontiguousarray(x)),unit="scan" if o.tag=="M4" else "Å")
    if o.tag!="M4":
        truth=m.shell(target,x,o.chain,1)
        calls=m.shell(x,None,o.chain,2)
        a,b,h=map(int,(truth[150],calls[150],truth[151]))
        out.update(contacts=dict(truth=a,calls=b,hits=h,recall=h/max(1,a),
                                precision=h/max(1,b),f1=2*h/max(1,a+b)))
    return out

def run(case,kind,seed):
    enter()
    tag="M4" if case=="dragon" else "M1-AllAtom"
    fam=2 if kind==1 else 5
    w=coefficients(tag,fam,seed)
    warmup(w,fam)
    start=time.perf_counter()
    o,ref=observation(case)
    prepared=time.perf_counter()-start
    sync()
    initial=budget()
    if kind<2:
        x,data=raw(o,w,kind==1)
    else:
        x,data=lifted(o,w,kind==2)
    inference=budget()
    scores=metrics(o,x,ref)
    if kind==3 and seed==13:
        # Fixed display sample. No display coordinate re-enters prediction.
        g=enter()[2]
        aligned,_=g.proper(x,ref.x)
        idx=np.random.default_rng(2904).choice(len(x),size=min(len(x),4096),replace=False)
        fitted=aligned[idx].astype("d")
        target=ref.x[idx].astype("d")
        mid=target.mean(0)
        _,_,basis=np.linalg.svd(target-mid,full_matrices=False)
        for v in basis:
            if v[np.argmax(np.abs(v))]<0:
                v*=-1
        scores["projection"]=dict(sample=len(idx),
               measured=np.round((target-mid)@basis.T,6).tolist(),
               estimated=np.round((fitted-mid)@basis.T,6).tolist())
    sync()
    result=dict(case=case,method=METHODS[kind],seed=seed,order=len(o),acquire_s=prepared,
                timings=data,score=scores,input_peak=initial,inference_peak=inference,
                sites_s=len(o)/data["seconds"],memory=budget(),state_sha256=checksum(w))
    print(case,seed,METHODS[kind],len(o),scores["rmsd"],data["seconds"],budget(),flush=True)
    record(OUT/"t4"/f"{case}_{KEYS[kind]}_{seed}.json",result)
