# (c) 2026 Vlad-Andrei Pomirleanu
"""Measure the scales of the orthogonal projections at a specified training state."""
from trace_fit import *
from theta.trunk import entry,modulate,readout,project
from theta.sheaf import support,contractions
from theta import multigrid as mg
from omega.ops import rms


def inspect_geometry(name,base,backend):
    o=setup(backend)
    xp=o.xp
    cfg=Config()
    ref=read(BASE/(base+".json"))
    task=ref["task"]
    d=dataset(task)["train"]
    e=d[ref["training_failure"]["index"]]
    b=o.convert(prepare(e,task,cfg))
    path=Path(".cache")/(base+".npz")
    if digest(path)!=ref["state"]:raise ValueError("Invalid training state")
    w=o.convert(dict(np.load(path,allow_pickle=False)))
    y=o.array(e["X"])
    prior=calibration(d)["logit"]
    def score(p):
        return loss(o,b,forward(o,p,b,prior,True,cfg),y)
    val,g=xp.value_and_grad(score)(w)
    a=o.numpy(g["attend0"])
    columns=np.where(~np.isfinite(a).all(0))[0].tolist()
    state={k:int((~np.isfinite(o.numpy(v))).sum()) for k,v in g.items()}
    print(backend,len(y),float(val.item()),columns,flush=True)
    s=support(o,b)
    valid=b["valid"]
    h,_=entry(o,b,s,w,cfg)
    bank=modulate(o,readout(o,h,valid),w,0,cfg)
    if backend=="metal":
        from theta.metal_v2 import normalize
        z=normalize(h,bank,valid)
    else:
        z=rms(o,h)
        z=(z+.38*bank[:,None]+.12*bank[:,None]*z)*o.float(valid)[...,None]
    q=project(o,z,w["attend0"])
    data=xp.tanh(q[...,:32]).reshape(*q.shape[:2],8,4).mean(-1)
    records={"pooled":[float(abs(o.numpy(data)).max())]}
    if not s.layout.dense:
        p,a,n=s.layout.p,s.layout.a,len(h)
        c=data[:,:p].swapaxes(1,2)
        v=data[:,a:a+p].swapaxes(1,2)
        edge=contractions(o,s,cfg)[0]
        u=(c.swapaxes(0,1)@mg.cross_inverse(o,mg.points(o,c,s.piv).swapaxes(0,1),cfg)).swapaxes(0,1)
        global_=edge(u,v)
        keep=o.float(s.free[:,None]&s.lv[o.ids(n)//64])[:,None]
        col=(data[:,p:a].swapaxes(1,2)-mg.cross(o,u,v,s,True))*keep
        rhs=(data[:,a+p:2*a].swapaxes(1,2)-mg.cross(o,v,u,s,True))*keep
        block=mg.local_rows(o,col,s)*o.float(s.lv)[:,None,:,None]
        first=mg.flatten(mg.leaf_view(o,col)@mg.cross_inverse(o,block,cfg),n)
        r=mg.leaf_view(o,mg.action(o,u,v,rhs)*o.float(s.free)[:,None,None])
        x=mg.orthogonal_leaf(o,u,v,first,rhs,s.free)
        same=(s.nbr//64==o.ids(n)[:,None]//64)&s.valid
        local=edge(x,rhs)*o.float(same)[...,None]
        def dot(y,z):
            return ((y*z)*o.float(s.valid)[...,None]).sum(1).sum(0)
        gg=dot(global_,global_)
        slope=dot(global_,local)/xp.where(gg>1.e-24,gg,1.)
        delta=local-global_*slope
        for k,t in (("normal",(r*r).sum(-1).sum(-1)),("first",gg),("second",dot(local,local)),("orthogonal",dot(delta,delta))):
            records[k]=o.numpy(t).tolist()
            print(k,np.asarray(records[k]).round(30),flush=True)
    record(name,dict(training_state=base,backend=backend,task=task,case=ref["training_failure"]["index"],
        fields=records,nonfinite=state,columns=columns))


if __name__=="__main__":
    from pilots import BASE
    from inputs import read
    begin()
    inspect_geometry(*sys.argv[1:4])

