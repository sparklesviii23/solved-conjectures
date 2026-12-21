# (c) 2026 Vlad-Andrei Pomirleanu
"""A separate, unrolled PyTorch CPU section on a small materialized domain."""
from inputs import AUTHOR
import numpy as np
from omega.runtime import setup
from omega.data import fixture
from theta3.folded import Section,relative
from theta3.training import Solver,flat
from theta3.model import prepare,initialize
from theta3.long_ribbon import fold
from tests.difference import compare
from tests.finite import capture
from words import planted

def direct(a,g,q,ch):
    n=len(g)
    if n>4096:raise ValueError("Materialized section")
    nbr=g[:,32:48].copy().view('i')
    back=g[:,48:52]
    dist=g[:,16:32].copy().view('H').astype(int)
    sym=g[:,63].astype(int)
    scales=g[:,60:62].copy().view("e").astype("f").ravel()
    x=np.zeros((n,16,48),'f')
    flip=np.zeros((n,16),'i')
    # Matrix characters and independently enumerated wedge sets.
    character=(dist[:,None,:]+sym[:,None,None]+2*sym[None,:,None]-
               np.roll(dist,-3,axis=1)[None,:,:]+65536)%7-3
    for i in range(n):
        cols=list(ch[4:12])+list(64*(i//64)+ch[12:16])+list(nbr[i])
        for slot,j in enumerate(cols):
            flip[i,slot]=i*16+slot
            if j<0 or j>=n or i==j:continue
            if slot<8:inner=cols[:8]
            elif slot<12:inner=[u for u in cols[8:12] if u<n]
            else:
                inner=list((set(nbr[i])&set(nbr[j]))-{-1})
                flip[i,slot]=16*j+12+int(back[i,slot-12])
            x[i,slot,:28]=a[i,slot,:28]
            x[i,slot,28:44]=(q[i].astype("i")@q[j].astype("i").T).ravel()*(scales[i]*scales[j])
            value=(character[i,inner]*character[inner,j]).sum(0)
            x[i,slot,44:]=(value[:4]+value[4:])/64.
    return x,flip

def witness():
    import torch as t
    n=256
    m=setup("metal")
    solver=Solver(m,-1.,2)
    with Section(n,reference=True) as sec:
        sec.prepare()
        g0=m.numpy(sec.gradients(solver)).copy()
        x0=sec.out.copy()
        p0=sec.bar.copy()
        v0=sec.value[0]
        u,perm=direct(*sec.slab(0))
        initial=np.empty((n,3),"f")
        aux=np.empty((n//64,64),"f")
        if sec.lib.section_observations(sec.ptr,initial.ctypes.data,aux.ctypes.data):
            sec.fail()
        o=setup("cpu")
        vec=o.array(m.numpy(solver.w).copy()).requires_grad_(True)
        weights=sec.weights(o,solver.unravel(vec))
        weights.retain_grad()
        goal=t.from_numpy(sec.goal)
    a=t.from_numpy(u)
    ok=a[:,:,:1]
    ste=lambda v:v+(t.trunc(v*2**24)*2.**-24-v).detach()
    z=ste(t.tanh(a@weights[:1536].reshape(48,32)))
    def advance(z,j):
        q,p=z.chunk(2,-1)
        for k in range(2):
            c=1536+64*j+32*k
            p=p+ste(.45*t.tanh(.5*q+weights[c:c+16]))
            q=q-ste(.68*t.tanh(.75*p+weights[c+16:c+32]))
        return t.cat((q,p),-1)*ok
    z=advance(z,0)
    z=z.reshape(-1,32)[t.from_numpy(perm).long()]
    z=t.cat([z[:,:12].roll(16,-1),z[:,12:]],1)
    z=advance(z,1)
    h=t.cat((z[:,:12].mean(1),z[:,12:].mean(1)),1)+t.from_numpy(aux.repeat(64,axis=0))
    y=t.tanh(h@weights[1664:5760].reshape(64,64))
    c=t.tanh(y@weights[5760:9856].reshape(64,64))
    pred=t.from_numpy(initial)+2.5*((y+.16*c)@weights[9856:].reshape(64,3))
    loss=((pred-goal)**2).mean()
    loss.backward()
    result=dict(author=AUTHOR,n=n,objective=abs(loss.item()-v0)/v0,
                forward=relative(o.numpy(pred),x0),gradient=relative(o.numpy(vec.grad),g0),
                compact=relative(o.numpy(weights.grad),p0))
    result["blocks"]=[relative(o.numpy(weights.grad)[a:b],p0[a:b]) for a,b in
                      [(0,1536),(1536,1664),(1664,5760),(5760,9856),(9856,10048)]]
    print("Explicit CPU pullback",result,flush=True)
    if max(result[k] for k in ("gradient","objective","forward","compact"))>=1.e-5:raise ArithmeticError("Direct section")
    return result

def ribbon():
    o=setup("metal")
    solver=Solver(o,-4.,0)
    n=4160
    with Section(n,train=False,ribbon=True) as s:
        x=planted(n)["feats"].argmax(1)
        y=fold(s,solver,x)
        again=fold(s,solver,x)
        if any(v.tobytes()!=again[k].tobytes() for k,v in y.items()):raise ArithmeticError("Word replay")
    expected=(y['mates'][:18]==n-55-np.arange(18)).sum()
    last=(y['mates'][-15:]==n-40-np.arange(15)).sum()
    if expected!=18 or last!=15:raise ArithmeticError(f"Boundary {expected}, {last}")
    return dict(author=AUTHOR,n=n,first=int(expected),last=int(last),energy=y["E"].tolist(),
                cells=y["collisions"].tolist(),bit_changes=0)

def predictions():
    results=[]
    for task,n in (("A",64),("A",128),("A",256),("R1",48),("D",64),("R2",19)):
        e=fixture(n,43,task)
        e["feats"][:,13]=(np.arange(n)%5==0)
        if task=="R2": e["feats"][:,10:15]=0.
        y=np.random.default_rng(133).normal(size=(n,10 if task=="D" else 3)).astype("f")
        b=prepare(e,task)
        w=initialize(0)
        x=[capture(setup(backend),b,w,y,-3.) for backend in ("metal","mlx","cpu")]
        for label,(i,j) in enumerate(((0,1),(0,2),(1,2))):
            a=compare(x[i],x[j])
            results.append(dict(author=AUTHOR,task=task,n=n,pair=label,**a))
            print("Synthetic",task,n,label,a["max_output"],a["max_gradient"],a["failed_gradients"][:6],flush=True)
    return dict(author=AUTHOR,comparisons=results)
