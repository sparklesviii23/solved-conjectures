# (c) 2026 Vlad-Andrei Pomirleanu
"""Frozen N2 sequence. Only the six new variants can enter the fit loop."""
from time import perf_counter
import gc,math
import numpy as np
import mlx.core as mx
import limits
from seal import ROOT,CREDIT,write,save,read,sha,ensure,require_test,digest
from contract import MARKS,MATCH,marks,batches,expected_contract,check_common
from fitting import SEEDS,rate,checksum
from schur.datasets import development
from fitting import AdamW,active
from v3.network import variables
from v3.operator import loss
from schur.runtime import fp
from schur import guards
from v3.geometry import MAIN,BF,DET,DIRECT,VARIANTS,prepare,sizes
from v3.network import initialize,validate
from v3.operator import fields,compiled
def spec(name):
    return expected_contract(name,'bf16' if name==BF else 'fp32',list(sizes(name)),
                             'Morton')
def directory(name,seed):
    ensure(name in VARIANTS and seed in SEEDS,'New fits only')
    return ROOT/'results/fits/N2'/name/str(seed)
def load_state(name,seed,lock=None):
    if lock is None:lock=require_test()
    path=directory(name,seed)
    x=read(path/'fit.json')
    check_common(x,name,seed,lock)
    ensure(x['contract']==spec(name) and x['precision']==spec(name)['precision'],'New fit specification')
    ensure(sha(path/'weights.npz')==x['archive'],'State archive')
    with np.load(path/'weights.npz',allow_pickle=False) as t:w={k:t[k] for k in t.files}
    validate(w)
    ensure(checksum(w)==x['selected'],'State value')
    return variables(w)
def dataset(name):
    train=list(development('N2','train'));checks=list(development('N2','val'))
    marks(train,checks)
    def pack(e):
        layout=prepare(e.obs,name)
        d=fields(layout)
        y=mx.array(layout.target(e.ref));mx.eval(y)
        return len(e.obs),d,y
    return train,[pack(e) for e in train],[pack(e) for e in checks]
def validation(name,w,checks):
    values=[]
    for n,d,y in checks:
        p=compiled(name,n,'pred')(w,d)
        values.append(float(loss(p[:n],y[:n])))
    ensure(np.isfinite(values).all(),'Validation finite')
    return math.fsum(values)/len(values)
def run(name,seed,data,steps=1000,visit=None,lock=None):
    ensure(name in VARIANTS and seed in SEEDS,'Fit identity')
    ensure((lock is None and 1<=steps<=1000) or (steps==4000 and lock==require_test()),'Phase')
    train,samples,checks=data
    seq,h=batches(train,seed)
    state=initialize(seed,name);validate(state);opt=AdamW(variables(state));start=checksum(state)
    best=validation(name,opt.w,checks);chosen=0;elapsed=0.;peak=0
    trace=[dict(author=CREDIT,step=0,validation=best)]
    print(name,seed,0,best,flush=True)
    stats={};values=[];norms=[]
    if visit:visit(0,opt.w,None)
    for step,(j,draw) in enumerate(seq[:steps],1):
        n,d,y=samples[j]
        ensure(n==len(train[j].obs),'Exposure alignment')
        lr=rate(step,4000);h.update(np.float64(lr).tobytes())
        mx.reset_peak_memory()
        begin=perf_counter()
        value,grad=compiled(name,n,'step')(opt.w,d,y)
        norm=opt.step(grad,lr)
        mx.eval(opt.w,opt.m,opt.v,value,norm)
        seconds=perf_counter()-begin
        elapsed+=seconds
        peak=max(peak,active())
        stats.setdefault(str(n),[]).append(seconds*1000)
        ensure(math.isfinite(float(value)) and math.isfinite(float(norm)),'Finite gradients and loss')
        values.append(float(value));norms.append(float(norm))
        if visit:visit(step,opt.w,grad)
        if step%250==0 or step==steps:
            cur=validation(name,opt.w,checks)
            if cur<best:
                best=cur;chosen=step;state={k:fp(x).copy() for k,x in opt.w.items()}
            trace.append(dict(author=CREDIT,step=step,learning_rate=lr,training=math.fsum(values)/len(values),
                              gradient_rms=math.sqrt(math.fsum(norms)/len(norms)),validation=cur,seconds=elapsed))
            print(name,seed,step,'train %.7f val %.7f selected %d time %.2f'%(trace[-1]['training'],cur,chosen,elapsed),flush=True)
            values.clear();norms.clear()
            limits.space()
    ensure(opt.t==steps,'Step count')
    repeat=validation(name,variables(state),checks)
    ensure(abs(repeat-best)<=5.e-6*best,'Repeat validation')
    rec=dict(author=CREDIT,model=name,seed=seed,task='N2',lock=lock,trainable=750657,contract=spec(name),
             precision=spec(name)['precision'],steps=steps,initial=start,selected=checksum(state),final=checksum(opt.w),
             validation=best,repeat_validation=repeat,selected_step=chosen,trace=trace,inputs=MARKS,schedule=digest(seq),
             exposures=h.hexdigest(),seconds=elapsed,mean_step_ms=elapsed*1000/steps,active_peak=peak,
             groups={k:dict(author=CREDIT,count=len(t),mean_ms=float(np.mean(t)),median_ms=float(np.median(t)),
                       p90_ms=float(np.quantile(t,.9))) for k,t in stats.items()})
    if lock is not None:
        check_common(rec,name,seed,lock)
        path=directory(name,seed)
        save(path/'weights.npz',**state)
        write(path/'fit.json',dict(rec,archive=sha(path/'weights.npz'),guard=guards.receipt(),disk=limits.record()))
        load_state(name,seed,lock)
    return rec
def fit(name):
    lock=require_test()
    proof=read(ROOT/'results/target_inputs.json')
    ensure(proof['lock']==lock and proof['input_reconstructions']==53,'All input identities before training')
    data=None
    for seed in SEEDS:
        path=directory(name,seed)
        if (path/'fit.json').is_file():load_state(name,seed,lock)
        else:
            if data is None:data=dataset(name)
            run(name,seed,data,4000,lock=lock)
            mx.clear_cache();gc.collect()
