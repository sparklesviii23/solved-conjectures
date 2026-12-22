# (c) 2026 Vlad-Andrei Pomirleanu
"""Independent arithmetic for the complete learned projections and their adjoints."""
from .execute import *
from .runtime import fp,ix,relative,array_id
from .readout import adjoint
from seal import CREDIT

def flatten(g):
    return np.concatenate([fp(g[k]).ravel() for k in sorted(g)])

def metal(v,w,q,y,linear=False,width=4096):
    ensure(native(v.name) and v.name!=FAST,'Two-slice comparison')
    h,_=native_features(v,w,width)
    p=predict(v,w,q,states=(h,None))
    cost,g,d=adjoint(v.task,split_state(w),h,v.fields[3],q,y,linear)
    g['weights']=coupling.run(v.batch,v.chart,fp(w['weights']),fp(d),width=width)[1]
    return fp(p),flatten(g),float(cost)

def torch_projection(task,w,h,unit,q):
    import torch as t
    if pair_task(task):
        i,j,e,s=q
        a,b=h[i],h[j]
        basis=t.cat((.5*(a+b)+.35*a*b,(a[:,:32]-b[:,:32])**2*(.5+s[:,None]),e),dim=1)
        return basis@w['read']+w['bias']
    v=((h@w['vector'])[:,:,None]*unit).sum(1)
    if task=='N2':return t.cat((h@w['scalar']+w['offset'],v),dim=1)
    return v
def torch_loss(task,p,gold):
    import torch as t
    if task=='N1':
        a=t.nn.functional.cross_entropy(p[:,:64],gold[:,0].long())
        b=t.nn.functional.binary_cross_entropy_with_logits(p[:,64],gold[:,1],reduction='none')
        return a+.7*(gold[:,2]*b*(1.+9.*gold[:,1])).sum()/t.maximum(gold[:,2].sum(),t.tensor(1.))
    d=(p-gold)**2
    if task=='N2':return d[:,0].mean()+12.*d[:,1:].mean()
    return d.mean()/(.35**2 if task=='N3a' else 1.)
def reference(v,w,q,y,backend,linear=False):
    n=len(v);task=v.task
    data=v.batch.f,v.chart.a[:n],v.chart.t[:n],v.batch.unit,fp(y)
    query=tuple((ix if j<2 else fp)(a) for j,a in enumerate(q))
    raw={k:fp(v) for k,v in w.items()}
    if backend=='torch':
        import torch as t
        x,a,b,u,gold=(t.tensor(o) for o in data)
        questions=tuple(t.tensor(z) for z in query)
        z={k:t.tensor(a,requires_grad=True) for k,a in raw.items()}
        h=coupling.floating(x,a,b,z['weights'],t,True)
        p=torch_projection(task,z,h,u,questions)
        cost=(p*gold).sum() if linear else torch_loss(task,p,gold)
        g=t.autograd.grad(cost,[z[k] for k in sorted(z)])
        return fp(p.detach().numpy()),np.concatenate([fp(r.detach().numpy()).ravel() for r in g]),float(cost.detach())
    ensure(backend=='mlx','Reference arithmetic')
    with mx.stream(mx.cpu):
        x,a,b,u,gold=[mx.array(o) for o in data]
        questions=tuple(mx.array(z) for z in query)
        z={k:mx.array(a) for k,a in raw.items()}
        def objective(parameters):
            h=coupling.floating(x,a,b,parameters['weights'],mx,True)
            p=project(v.name,task,parameters,h,None,u,questions)
            cost=mx.sum(p*gold) if linear else loss(task,p,gold)
            return cost,p
        (cost,p),g=mx.value_and_grad(objective)(z);mx.eval(cost,p,g)
        return fp(p),flatten(g),float(cost)
def delta(candidate,baseline):
    p,g,c=candidate;q,d,f=baseline
    ensure(p.shape==q.shape and g.shape==d.shape and np.isfinite(p).all() and np.isfinite(g).all(),'Parity shape')
    return dict(author=CREDIT,output=relative(p,q)*1.e6,gradient=relative(g,d)*1.e6,
                score=abs(c-f)/max(1.,abs(f))*1.e6)
