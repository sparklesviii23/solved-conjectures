# (c) 2026 Vlad-Andrei Pomirleanu
"""A common projected loss, local wall-clock budget and validation-only selection."""
import os,time,math,io,zipfile,ctypes as C
from dataclasses import dataclass
import numpy as np
from theta4.pipeline import *
from seal import record,read
from limits import space,ROOT
from custody import sha

SEEDS=(13,29,53)
BATCH=512
RATE=.00048
DECAY=.012
AVERAGE=.97
ARNAME='theta'
def budget(tag):return 45. if tag in ('R1','R2') else 90.
def key(tag,name,seed):return f'{tag}/m{FAMILIES.index(name)}_s{seed}'
def folder(tag,name,seed):return ROOT/'results/fits'/key(tag,name,seed)
def save_npz(path,**values):
    path=Path(path);path.parent.mkdir(exist_ok=True,parents=True)
    space(sum(v.nbytes for v in values.values())+131072)
    temp=path.with_suffix('.partial')
    with zipfile.ZipFile(temp,'w',compression=zipfile.ZIP_STORED) as h:
        h.comment=CREDIT.encode()
        for k,a in values.items():
            f=io.BytesIO()
            np.lib.format.write_array(f,np.asarray(a),allow_pickle=False)
            h.writestr(k+'.npy',f.getvalue())
    temp.replace(path)
def weights(path,stamp):
    with zipfile.ZipFile(path) as h:
        if h.comment!=CREDIT.encode() or h.namelist()!=['theta.npy']:raise ValueError("Coefficient archive")
        v=np.lib.format.read_array(io.BytesIO(h.read('theta.npy')),allow_pickle=False)
    require(v,(NW,),np.float32)
    if not np.isfinite(v).all() or digest(v)!=stamp:raise ValueError("Coefficient identity")
    return v
class Adam:
    def __init__(self,w):
        self.w=w.copy()
        self.m=np.zeros_like(w);self.v=np.zeros_like(w)
        self.avg=w.copy();self.step=0
    def apply(self,g,rate=RATE):
        self.step+=1
        args=(rate,1./(1.-.9**self.step),1./(1.-.999**self.step),DECAY,min(AVERAGE,1.-1./self.step))
        if library().adam4(NW,*[ptr(v) for v in (self.w,g,self.m,self.v,self.avg)],*[C.c_float(z) for z in args]):
            raise ArithmeticError('Optimizer norm')
def full_step(state,ref,w,include_prep=False,name=THETA):
    mx.clear_cache();mx.reset_peak_memory()
    begin=time.perf_counter()
    if include_prep:state=prepare(state.obs)
    view=make_view(name,state)
    ready=time.perf_counter()
    label=train_target(state,ref)
    a=Adam(w)
    start=time.perf_counter()
    ans=metal(view,w,label) if name==THETA else whole_gradient(name,view,w,label)
    mid=time.perf_counter()
    a.apply(ans.g)
    end=time.perf_counter()
    sizes=blocks(ans.g) if name==THETA else np.array([np.linalg.norm(v) for v in unpack(name,ans.g).values()])
    if digest(a.w)==digest(w):raise ArithmeticError("Missing update")
    return dict(author=CREDIT,model=name,sites=len(state),input_s=ready-begin,label_s=start-ready,core_s=mid-start,adam_s=end-mid,
      step_s=end-start,inclusive_s=end-begin,active=ans.active,combined=guards.receipt(),blocks=sizes.tolist(),
      live_blocks=int((sizes>0).sum()),nonzero_scalars=int(np.count_nonzero(ans.g)),loss=float(.5*np.mean((ans.y-label)**2)),
      before=digest(w),after=digest(a.w),target=digest(label),gradient=digest(ans.g))
@dataclass
class Example:
    state:State
    label:np.ndarray
    repeats:int=1
def collection(tag,split,full=True):
    grouped={}
    for o,r in development(tag,split,full):
        k=o.name
        if k not in grouped:
            s=prepare(o)
            grouped[k]=Example(s,train_target(s,r))
        else:
            e=grouped[k];e.repeats+=1
            e.label+=(train_target(e.state,r)-e.label)/e.repeats
    return list(grouped.values())
def views(name,items):
    return [(make_view(name,item.state),item.label) for item in items]
def cut(name,v,label,first):
    stop=min(len(label),first+BATCH)
    k=slice(first,stop)
    if name==THETA:return v.tile(first,stop-first),label[k],None
    return v,label[k],k
def val_slices(name,validation):
    samples=[]
    n=min(8,len(validation))
    for j in range(8):
        v,label=validation[j%n]
        last=max(0,(len(label)-BATCH)//8)
        first=int(last*(j+.5)/8)*8
        samples.append(cut(name,v,label,first))
    return samples
def score(name,w,checks):
    loss=[]
    if name!=THETA:q=unpack(name,mx.array(w))
    for v,y,k in checks:
        if name==THETA:p=metal(v,w).y
        else:p=np.asarray(apply(name,q,v.data(k)))
        loss.append(float(np.mean((p-y)**2,dtype='d')*.5))
    value=math.fsum(loss)/len(loss)
    if not math.isfinite(value):raise ArithmeticError("Selection statistic")
    return value
def update(name,sample,opt,rate):
    view,label,k=sample
    if name==THETA:res=metal(view,opt.w,label)
    else:res=gradient(name,view,opt.w,label,k)
    opt.apply(res.g,rate)
    return float(np.mean((res.y-label)**2)*.5)
def fit(tag,name,seed,train,val,limit,progress=False):
    mx.set_default_device(mx.gpu)
    W=initial(name,seed);opt=Adam(W)
    rng=np.random.default_rng(seed+837)
    checks=val_slices(name,val)
    # Dropped, untimed initialization touches no held-out graph.
    update(name,cut(name,*train[0],0),Adam(W),0.)
    baseline=score(name,W,checks)
    best=np.inf;selected=None;log=[];selected_step=0
    start=time.perf_counter()
    times=sorted(set([.10,.5,1.]+[limit*t/20. for t in range(1,20)]))
    next_check=0
    max_dt=0.;last=0.;batch_loss=0.;batch_count=0;rows=0
    while True:
        t=time.perf_counter();elapsed=t-start
        if opt.step>0 and elapsed+max(.021,min(.11,max_dt*1.6))>=limit:break
        v,label=train[rng.integers(len(train))]
        length=len(label)
        first=int(rng.integers(1+max(0,(length-BATCH)//8)))*8
        sample=cut(name,v,label,first)
        rate=RATE*(.13+.87*.5*(1+math.cos(math.pi*min(1.,elapsed/limit))))
        batch_loss+=update(name,sample,opt,rate)
        batch_count+=1;rows+=len(sample[1])
        now=time.perf_counter()-start
        max_dt=max(.993*max_dt,now-elapsed)
        if next_check<len(times) and now>=times[next_check] and now<limit-.035:
            value=score(name,opt.avg,checks)
            if value<best:
                best=value;selected=opt.avg.copy();selected_step=opt.step
            log.append([opt.step,now,batch_loss/batch_count,value])
            batch_count=0;batch_loss=0.
            while next_check<len(times) and times[next_check]<=now:next_check+=1
            if progress:print(tag,name,seed,opt.step,round(now,3),value,flush=True)
    dt=time.perf_counter()-start
    if selected is None:raise ArithmeticError("Unselected fit")
    if not np.isfinite(selected).all() or np.array_equal(selected,W):raise ArithmeticError("No learning")
    return selected,dict(author=CREDIT,task=tag,model=name,seed=seed,seconds=dt,limit=limit,
          train_graphs=len(train),val_graphs=len(val),scalar_count=NW,steps=opt.step,seen_rows=rows,
          selected_step=selected_step,validation=best,initial_validation=baseline,
          curve=log,initial=digest(W),coefficients=digest(selected),guard=guards.receipt())
