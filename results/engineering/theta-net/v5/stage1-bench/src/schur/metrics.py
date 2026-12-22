# (c) 2026 Vlad-Andrei Pomirleanu
"""Scoring code. Packed predictions belong to the evaluator, outside the operator."""
from pathlib import Path
from functools import lru_cache
import hashlib,math,time,gc
import numpy as np
import mlx.core as mx
from .execute import *
from .runtime import ptr,lib,output,fp,ix,array_id,relative
from .observations import pair_labels,common,points,seed_id
from . import guards
from seal import ROOT,ensure,CREDIT

def blocks_of_pairs(n,width=65536):
    z=np.arange(n,dtype='int64')
    offset=z*(2*n-1-z)//2
    for start in range(0,int(offset[-1]),width):
        pos=np.arange(start,min(start+width,offset[-1]),dtype='int64')
        i=np.searchsorted(offset,pos,side='right')-1
        yield start,ix(i),ix(i+1+pos-offset[i])

@lru_cache(None)
def inequality_kernel():
    return mx.fast.metal_kernel(name='distance_violations',input_names=['d','order','ids'],
                       output_names=['out'],source=(ROOT/'src/schur/violations.metal').read_text())
def violations(distance,n):
    ensure(len(distance)==n*(n-1)//2 and np.isfinite(distance).all(),'Packed distances')
    if distance.max()<=distance.min()+distance.min():return 0
    m=(n+31)//32
    ensure(m<1024,'Tile coordinate range')
    ids=np.empty(math.comb(m+2,3),'uint32')
    lib().triples(m,ptr(ids))
    d=mx.array(distance);order=mx.array([n],dtype=mx.uint32)
    count=0;k=inequality_kernel()
    for lo in range(0,len(ids),131072):
        index=ids[lo:lo+131072];size=len(index)
        ans,=k(inputs=[d,order,mx.array(index)],grid=(256*size,1,1),
               threadgroup=(256,1,1),output_shapes=[(size,)],output_dtypes=[mx.uint32])
        count+=int(np.sum(np.asarray(ans),dtype=np.int64))
    return count
def ranking(score,label,n):
    ensure(score.dtype==np.float32 and label.dtype==np.uint8 and len(score)==len(label),'Ranking rows')
    guards.reserve(len(score)*17+131072)
    z=np.empty(6,'d')
    ensure(lib().rank_scores(len(score),n,ptr(score),ptr(label),ptr(z))==0,'Ordered contacts')
    return dict(eligible=int(z[0]),contacts=int(z[1]),auprc=float(z[2]),trapezoid=float(z[3]),
                top_l=float(z[4]),top_fifth=float(z[5]))
@mx.compile
def distogram(p,label):
    raw=p[:,:64]
    err=mx.logsumexp(raw,axis=1)-mx.take_along_axis(raw,label[:,None],axis=1)[:,0]
    distance=mx.sum(mx.softmax(raw,axis=1)*(2.+(mx.arange(64)+.5)*(20./64.)),axis=1)
    return mx.stack((p[:,64],err,distance),axis=1)
def distribution(v,w,e,dt):
    n=len(v);m=n*(n-1)//2
    guards.reserve(12*m+80000000)
    label=np.empty(m,'uint8');score=np.empty(m,'f');dist=np.empty(m,'f')
    total=0.;last=0
    start=perf_counter();state=encoded(v,w,dt);wall=perf_counter()-start
    peak=active()
    for l,i,j in blocks_of_pairs(n):
        begin=perf_counter();q=query(v,i,j)
        pred=predict(v,w,q,dt,states=state);mx.eval(pred)
        wall+=perf_counter()-begin
        peak=max(peak,active())
        bins,contact,valid=pair_labels(e.ref,i,j,e.obs.chain,e.obs.index)
        terms=fp(distogram(pred,mx.array(bins)))
        last=l+len(i)
        label[l:last]=np.where(valid>0,contact,2)
        score[l:last]=terms[:,0]
        total+=float(np.sum(terms[:,1],dtype='d'))
        dist[l:last]=terms[:,2]
    ensure(last==m and np.isfinite(total) and np.isfinite(score).all(),'Distogram coverage')
    del state
    h=hashlib.sha256()
    for a in (dist,score):h.update(memoryview(a).cast('B'))
    bad=violations(dist,n)
    measures=ranking(score,label,n)
    measures.update(pairs=m,nll=total/m,violations=bad,triples=math.comb(n,3),violation_rate=bad/math.comb(n,3))
    return measures,h.hexdigest(),wall,peak

def teacher_matrix(teacher_state):
    from targets import teacher_values
    n=len(teacher_state[0]);m=n*(n-1)//2
    guards.reserve(256*m+131072)
    out=np.empty((m,64),'f')
    for l,i,j in blocks_of_pairs(n):
        out[l:l+len(i)]=teacher_values(teacher_state,i,j)
    ensure(np.isfinite(out).all(),'Teacher fields')
    return out

def operator(v,w,reference,dt):
    n=len(v);m=n*(n-1)//2
    num=den=mae=0.;peak=0;h=hashlib.sha256()
    start=perf_counter();state=encoded(v,w,dt);wall=perf_counter()-start
    for l,i,j in blocks_of_pairs(n):
        t=perf_counter();q=query(v,i,j)
        pred=predict(v,w,q,dt,states=state);mx.eval(pred)
        wall+=perf_counter()-t;peak=max(peak,active())
        a=fp(pred);h.update(memoryview(a).cast('B'))
        b=reference[l:l+len(i)].astype('d')
        diff=a.astype('d')-b
        num+=float(np.sum(diff*diff));den+=float(np.sum(b*b));mae+=float(np.sum(np.abs(diff)))
    ensure(np.isfinite(num) and den>0,'Finite operator norm')
    return dict(pairs=m,channels=64,relative=math.sqrt(num/den),rmse=math.sqrt(num/(m*64)),mae=mae/(m*64),
                squared_error=num,squared_norm=den),h.hexdigest(),wall,peak

def vector_metrics(x,y):
    a=x.astype('d');b=y.astype('d');d=a-b
    dot=(a*b).sum(1);prod=np.linalg.norm(a,axis=1)*np.linalg.norm(b,axis=1)
    return dict(relative=relative(a,b),mae=float(np.abs(d).mean()),cosine=float(np.mean(dot/np.maximum(prod,1.e-16))),
                rmsd=float(np.sqrt((d*d).sum(1).mean())),uncorrected=float(np.sqrt((b*b).sum(1).mean())))
def physical_scores(x,y):
    vec=vector_metrics(x[:,1:],y[:,1:])
    return dict(potential=relative(x[:,0],y[:,0]),force_mae=vec['mae'],force_cosine=vec['cosine'],
                force_relative=vec['relative'],force_rmsd=vec['rmsd'])
def energy(o,values):
    return float(o.q.astype('d')@values[:,0].astype('d'))*.5
def conservation(v,w,x,dt,probes=3):
    o=v.batch.obs
    rng=np.random.default_rng(seed_id(['conservation',o.name]))
    d=[];f=[];eps=1./128
    for _ in range(probes):
        direction=rng.normal(size=o.x.shape)
        direction/=np.linalg.norm(direction,axis=1)[:,None]
        coords=[fp(o.x+eps*sign*direction) for sign in (-1,1)]
        energies=[]
        for z in coords:
            displaced=points('N2',o.name,z,o.z,o.q)
            sub=view(common(displaced),v.name)
            p=fp(predict(sub,w,precision=dt))
            energies.append(energy(displaced,p))
            del sub,p
        d.append((energies[1]-energies[0])/(2*eps))
        f.append(float(np.sum((coords[1].astype('d')-coords[0])*(x[:,1:].astype('d')/(2*eps)))))
    d=np.asarray(d);f=np.asarray(f)
    value=np.linalg.norm(d+f)/(np.linalg.norm(d)+np.linalg.norm(f)+1.e-15)
    return float(value),[d.tolist(),f.tolist()]
