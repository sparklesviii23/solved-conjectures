# (c) 2026 Vlad-Andrei Pomirleanu
"""One-time supervision after enrollment. No reference enters the prediction input."""
from time import perf_counter
import numpy as np
from pathlib import Path
import mlx.core as mx
import gc
import limits
from seal import ROOT,CREDIT,write,save,read,sha,ensure,require_test
from schur.datasets import *
from schur.execute import view,encoded,query,predict
from schur.observations import exact,common
from schur.models import start,variables,DENSE
from schur import guards

TEACHER_SEED=91027
TARGETS=ROOT/'results/targets'
def teacher(obs):
    ensure(obs.task=='N3b','Pair reference task')
    batch=common(obs)
    v=view(batch,DENSE)
    weights=variables(start(DENSE,obs.task,TEACHER_SEED))
    h=encoded(v,weights)
    return v,weights,h
def teacher_values(state,i,j):
    v,weights,h=state
    out=predict(v,weights,query(v,i,j),states=h);mx.eval(out)
    return fp(out)
def uniform_pairs(n,count,seed):
    # Draw without replacement in the upper triangle by inverting row starts.
    rows=np.arange(n,dtype='int64')
    offsets=rows*(2*n-rows-1)//2
    pos=np.random.default_rng(seed).choice(int(offsets[-1]),count,replace=False)
    i=np.searchsorted(offsets,pos,side='right')-1
    j=i+1+pos-offsets[i]
    ensure(np.all(j>i) and j.max()<n,'Pair sample')
    return ix(np.stack((i,j),axis=1))

def manifest_inputs():
    for split in ('train','val'):
        for task in ('N2','N3b'):
            for o in operator_inputs(task,split):yield split,o
    for key in TEST_SRC:
        raw=physical(key)
        orders=list(CROPS)
        if key=='aSi':orders=sorted(set(orders)|set(ORDERS[:-1]))
        if key=='7K00':orders.append(142090)
        for n in orders:yield 'test',atom_input('N2',key,n,0,raw)
        del raw
    yield 'scale',atom_input('N2','scan',1048576)

def generate():
    lock=require_test()
    if not SPLIT_FILE.exists():write(SPLIT_FILE,dict(sequence_check(),lock=lock))
    rec=read(SPLIT_FILE)
    ensure(rec['lock']==lock and rec['maximum']<.25,'Cross-split identity')
    print('Sequence comparison',rec['maximum'],{k:v['retained'] for k,v in rec['auxiliary'].items()},flush=True)
    total=0;entries=[]
    for split,o in manifest_inputs():
        path=target_path(o);report=path.with_suffix('.json')
        info=dict(lock=lock,task=o.task,name=o.name,sites=len(o),partition=split,input=o.fingerprint())
        if not report.exists():
            if path.exists():path.unlink()
            begin=perf_counter()
            if o.task=='N2':
                y=exact(o.x,o.q)
                values=dict(reference=fp(y))
                info.update(summation='binary64',ordered_terms=len(o)*(len(o)-1),double_id=array_id(y))
                del y
            else:
                fixed=teacher(o)
                pairs=uniform_pairs(len(o),16384 if split=='train' else 4096,seed_id([o.name,'teacher']))
                y=teacher_values(fixed,*pairs.T)
                values=dict(reference=y,pairs=pairs)
                info.update(teacher=TEACHER_SEED,output_channels=64,queries=len(pairs),pairs=array_id(pairs))
                del fixed
            ensure(np.isfinite(values['reference']).all(),'Target finite')
            info.update(seconds=perf_counter()-begin,target=array_id(values['reference']))
            save(path,input=np.asarray(info['input'].encode()),**values)
            write(report,dict(info,archive=sha(path)))
            del values;mx.clear_cache();gc.collect()
        r=read(report)
        ensure(all(r[k]==info[k] for k in ('lock','input','name','sites','partition','task')) and r['archive']==sha(path),'Target record')
        total+=r.get('ordered_terms',0)
        entries.append(dict(author=CREDIT,path=str(report.relative_to(ROOT)),sha256=sha(report)))
        print('Labels',o.task,o.name,len(o),round(r['seconds'],3),flush=True)
    p=TARGETS/'index.json'
    if not p.exists():write(p,dict(lock=lock,files=entries,ordered_terms=total,guard=guards.receipt(),disk=limits.record()))
    ensure(read(p)['files']==entries,'Target inventory')
