# (c) 2026 Vlad-Andrei Pomirleanu
"""Perturbation, symmetry and activity certificates on development observations."""
from dataclasses import replace
import numpy as np
import mlx.core as mx
from schur.datasets import atom_input
from schur.observations import Input,points
from schur.runtime import fp,ix,array_id,relative
from schur.models import variables
from seal import ensure,CREDIT,read
from contract import STORE
from v2.geometry import prepare,MAIN,WIDE,RANDOM,GLOBAL,SCALES,invert
from v2.operator import network,full,fields,polar,far,moments,lift,read_edges,read as read_head
from v2.weights import block,initialize
def radial():
    from scipy.spatial import cKDTree
    rows=[]
    for src in ('1AON','1XCK','diamond','silica','3WU2','halite'):
        o=atom_input('N2',src,2048)
        f=prepare(o,MAIN)
        d=cKDTree(o.x).query(o.x,17)[0][:,1:]
        ensure(np.max(abs(d[f.order]-f.r))<2.e-6,'Nearest distances')
        for name in (MAIN,WIDE,GLOBAL,RANDOM):
            z=f if name==MAIN else prepare(o,name)
            r,t=z.trace
            ensure((t<r).all() if name!=GLOBAL else np.array_equal(t,r),'Trace contraction')
            ensure(len(np.unique(z.glob))==len(z.glob),'Distinct coarse pivots')
            if name==RANDOM:
                ensure(np.array_equal(z.order[z.glob],f.order[f.glob]),'Common global factor')
                ensure(not np.array_equal(z.order,f.order),'Leaf permutation')
            rows.append(dict(author=CREDIT,source=src,model=name,n=2048,global_trace=r.tolist(),
                        residual_trace=t.tolist(),pivots=array_id(z.order[z.glob])))
    # Independent triangular reconstruction of a complete leaf and a partial leaf.
    o=atom_input('N2','1AON',127);layout=prepare(o,WIDE)
    x=o.x[layout.order].astype('d');species=o.z[layout.order]
    errs=[]
    def column(i,j,scale):
        dist=np.linalg.norm(x[i,None]-x[j],axis=-1)
        return (.96+.04*(species[i,None]==species[j]))*np.exp(-dist/scale)+1.e-5*(i[:,None]==j)
    for m,scale in enumerate(SCALES):
        g=layout.glob;idx=np.arange(len(o))
        a=np.linalg.cholesky(column(g,g,scale))
        u=np.linalg.solve(a,column(g,idx,scale)).T
        errs.append(relative(layout.ug[:,m].reshape(-1,len(g))[:len(o)],u))
        for b,piv in enumerate(layout.leaf):
            p=piv[piv>=0];sl=idx[64*b:64*(b+1)]
            residual=column(p,p,scale)-u[p]@u[p].T
            v=np.linalg.solve(np.linalg.cholesky(residual),column(p,sl,scale)-u[p]@u[sl].T).T
            errs.append(relative(layout.ul[b,m,:len(sl),:len(p)],v))
    ensure(max(errs)<1.e-6,'Conditional Cholesky solve')
    return dict(traces=rows,scales=list(SCALES),solve_relative=errs)
def far_sensitivity(w,step):
    o=atom_input('N2','1AON',2048)
    chart=prepare(o,MAIN)
    x=o.x[chart.order];i=np.arange(10)
    r=np.linalg.norm(x[:,None,:]-x[i],axis=2)
    eligible=np.where((r.min(1)>35.) & (np.arange(len(o))>=64))[0]
    eligible=np.setdiff1d(eligible,np.r_[chart.glob,chart.near[i].ravel()])
    ensure(len(eligible)>=10,'Nonlocal sources')
    ids=eligible[np.linspace(0,len(eligible)-1,10,dtype='i')]
    base=full(chart,w);u=[];v=[]
    for k in ids:
        q=o.q.copy();q[chart.order[k]]+=1.
        shifted=prepare(replace(o,q=q))
        ensure(np.array_equal(chart.glob,shifted.glob) and np.array_equal(chart.order,shifted.order)
               and np.array_equal(shifted.f[i],chart.f[i]),'Target embedding fixed')
        diff=full(shifted,w)[chart.order[i]]-base[chart.order[i]]
        u.append(np.abs(diff[:,0]));v.append(np.linalg.norm(diff[:,1:],axis=1))
    u=np.array(u);v=np.array(v)
    print('Far perturbation',step,float(u.min()),float(v.min()),flush=True)
    ensure(min(u.min(),v.min())>1.e-5,'All 100 far perturbations')
    return dict(author=CREDIT,update=step,targets=chart.order[i].tolist(),sources=chart.order[ids].tolist(),
                distances=r[ids].tolist(),potential=u.tolist(),force=v.tolist())
def extensive():
    o=atom_input('N2','1AON',2048)
    chart=prepare(o)
    x,ug,ul,_,_=fields(chart)[1]
    def collect(q):
        a=mx.broadcast_to(mx.array(q[chart.order,None]),(len(o),5))
        s=moments(x,a,None)
        return fp(lift(ug,s).sum(0)),fp(lift(ul,s))
    orig=collect(o.q);twice=collect(2.*o.q)
    sheet=collect(np.ones_like(o.q))
    plus=collect(o.q+1.)
    errors=[];rise=[]
    for a,b,c,d in zip(orig,twice,sheet,plus):
        for sl in (slice(0,1),slice(1,4)):
            ensure(np.array_equal(2.*a[...,sl],b[...,sl]) and np.linalg.norm(a[...,sl])>0.,'Extensive moments')
            errors.append(relative(d[...,sl]-a[...,sl],c[...,sl]))
            rise.append(float(np.linalg.norm(b[...,sl])/np.linalg.norm(a[...,sl])))
    ensure(max(errors)<1.e-6,'Background superposition')
    w=variables(initialize(13))
    def initial(q):
        z=prepare(replace(o,q=q))
        f,t,_,_=fields(z)
        a,b=polar(block(w,0),f@w['embed'],mx.zeros((z.rows,3,8)))
        return fp(lift(t[1],moments(t[0],a,b)).sum(0))
    u=initial(o.q);v=initial(2.*o.q)
    err=[relative(v[...,k],2.*u[...,k]) for k in (slice(0,1),slice(1,4))]
    ensure(max(err)<1.e-6,'Initial projected source scaling')
    return dict(author=CREDIT,lift_ratios=rise,sheet_relative=errors,projected_relative=err)
def hops(w):
    # Differentiate at the input state, with both pivot paths removed, to isolate neighbor propagation.
    o=atom_input('N2','1AON',512);graph=prepare(o);data=fields(graph)
    root=37
    seen={root};front={root};shells=[]
    for _ in range(4):
        front=set(graph.near[list(front)].ravel().tolist())-seen
        ensure(front,'Nonempty shell')
        shells.append(sorted(front));seen.update(front)
    def score(f):
        y=network(w,(f,*data[1:]),MAIN,isolate=True)
        return y[root,0]+mx.sum(y[root,1:])
    g=fp(mx.grad(score)(data[0]))
    norms=[float(np.linalg.norm(g[s])) for s in shells]
    unseen=sorted(set(range(len(o)))-seen)
    ensure(unseen and np.all(g[unseen]==0.) and min(norms)>0.,'Directed dependency radius')
    return dict(author=CREDIT,hop_norm=norms,hops=list(map(len,shells)),outside=len(unseen))
def activity(grad,step):
    sizes={k:int(np.count_nonzero(fp(a))) for k,a in grad.items()}
    ensure(sum(v.size for v in grad.values())==750657 and all(np.isfinite(fp(v)).all() for v in grad.values())
           and min(sizes.values())>0,'Finite tensor activity')
    return dict(author=CREDIT,step=step,active=sum(sizes.values()),counts=sizes)
def sanity():
    from train import run,dataset
    history=[];far_rows=[];paths=[]
    def visit(step,w,grad):
        if step in (0,50):
            far_rows.append(far_sensitivity(w,step))
            paths.append(hops(w))
        if step in (1,50):history.append(activity(grad,step))
    trial=run(MAIN,13,dataset(MAIN),1000,visit)
    prev=read(STORE/'fits/N2/SchurOp-16/13/fit.json')['trace'][4]
    ensure(prev['step']==1000 and trial['trace'][-1]['validation']<.8*prev['validation'],'Substantial development gain')
    return dict(trial=trial,old=prev,far=far_rows,active=history,paths=paths,extensive=extensive())
def unpack(chart,w):
    y,states=network(w,fields(chart),MAIN,save=True)
    values=[]
    for _,_,_,(s,q,d,v,_) in states:
        def restore(t):return np.swapaxes(fp(t)[chart.inverse],1,2)@chart.frame.T
        values.append([fp(s)[chart.inverse],fp(q)[chart.inverse],restore(d),restore(v) if v is not None else None])
    return chart.restore(fp(y)),values
def compare_symmetry(pred,base,rotation):
    err=[relative(pred[:,0],base[:,0]),relative(pred[:,1:],base[:,1:]@rotation.T)]
    ensure(max(err)<5.e-6,'Orthogonal action')
    return err
def symmetry():
    w=variables(initialize(13))
    rng=np.random.default_rng(625)
    rows=[]
    for n in (127,512,1031):
        o=atom_input('N2','1AON',n)
        chart=prepare(o)
        pred,base=unpack(chart,w)
        perm=rng.permutation(n)
        po=replace(o,x=o.x[perm],z=o.z[perm],k=o.k[perm],q=o.q[perm])
        p=full(prepare(po),w)
        ensure(np.array_equal(p,full(chart,w)[perm]),'Input order')
        for iteration in range(12):
            rot=np.linalg.qr(rng.normal(size=(3,3)))[0]
            rot[:,0]*=np.linalg.det(rot)*(-1 if iteration%2 else 1)
            t=rng.uniform(-500.,500.,3)
            x=o.x.astype('d')
            test,trans=unpack(prepare(replace(o,x=x+t)),w)
            count=int(np.count_nonzero(pred.view('B')!=test.view('B')))
            for src,dst in zip(base,trans):
                for a,b in zip(src,dst):
                    if a is not None:count+=int(np.count_nonzero(a.view('B')!=b.view('B')))
            ensure(count==0,'Pure translation')
            # Kappa is an observed scalar field. A change of basis moves it with its site.
            y,banks=unpack(prepare(replace(o,x=x@rot.T+t)),w)
            out=compare_symmetry(y,pred,rot)
            stats=[]
            for src,dst in zip(base,banks):
                stats.append([relative(b,a@rot.T if k>=2 else a) if a is not None else 0.
                              for k,(a,b) in enumerate(zip(src,dst))])
            ensure(np.max(stats)<5.e-6,'Multipole action')
            rows.append(dict(author=CREDIT,n=n,iteration=iteration,determinant=round(float(np.linalg.det(rot))),
                             translation=t.tolist(),translation_changed=count,potential_relative=out[0],
                             force_relative=out[1],multipole_relative=stats,permutation_changed=0))
    return dict(symmetry=rows)
