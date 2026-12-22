# (c) 2026 Vlad-Andrei Pomirleanu
"""Short-distance, moment, displacement and rigid-motion certificates."""
from dataclasses import replace
import gc
import numpy as np
import mlx.core as mx
from seal import ensure,CREDIT,ROOT
from schur.datasets import atom_input,labeled
from schur.runtime import fp,relative,array_id
from schur.metrics import physical_scores
from schur import guards
from v3.geometry import prepare,MAIN,DET,WIDE,radial,VARIANTS
from v3 import network,operator,near,schur
from v3.stream import Stream
from tests.fields import surface,crystal,spacing,truth
from probe import geometry,forward,conservation
import train

SHIFT=np.array([1200.,-2400.,3600.])
def score(x,y):
    ensure(np.isfinite(x).all(),'Finite diagnostic fields')
    return dict(author=CREDIT,**physical_scores(x,y),maximum=float(np.max(np.abs(x))),prediction=array_id(x))
def bits(a,b):
    return int(np.count_nonzero(np.ascontiguousarray(a).view('B')!=np.ascontiguousarray(b).view('B')))

def run_motion(name):
    from scipy.spatial.transform import Rotation
    rng=np.random.default_rng(9074)
    rows=[]
    for n in (127,512,1031):
        o=atom_input("N2",'3WU2',n)
        x=o.x.astype('d')
        w=network.variables(network.initialize(13,name))
        def evaluate(z):
            l=prepare(z,name)
            data=operator.fields(l)
            field=near.gradient(data[0],data[1][2],False)
            y=operator.mixed(w,*data,name)
            return l,l.restore(fp(field)),l.restore(fp(y))
        l,k,p=evaluate(o)
        trials=[]
        for i in range(12):
            idx=rng.permutation(n)
            perm=replace(o,x=x[idx],z=o.z[idx],q=o.q[idx],k=o.k[idx])
            layout,b,u=evaluate(perm)
            perm_bits=bits(p[idx],u)+bits(k[idx],b)
            ensure(np.array_equal(idx[layout.order],l.order),'Morton reindexing')
            delta=rng.integers(-3000,3001,size=3)*.125
            _,b,u=evaluate(replace(o,x=x+delta))
            shift_bits=bits(p,u)+bits(k,b)
            ensure(perm_bits==shift_bits==0,'Exact translation or relabeling')
            r=Rotation.random(random_state=rng).as_matrix()
            if i%2:r[:,2]*=-1.
            layer,b,u=evaluate(replace(o,x=x@r+delta))
            ensure(np.array_equal(layer.order,l.order) and np.array_equal(layer.near,l.near) and
                   all(np.array_equal(a.pivot,c.pivot) for a,c in zip(layer.levels,l.levels)),'Untied selection')
            e=[relative(u[:,0],p[:,0]),relative(u[:,1:],p[:,1:]@r),relative(b,k@r)]
            ensure(max(e)<5.e-6,'Orthogonal action')
            trials.append(dict(author=CREDIT,trial=i,reflection=bool(i%2),potential=e[0],force=e[1],screening_gradient=e[2],
                               translation_bytes=shift_bits,permutation_bytes=perm_bits,transform=r.tolist(),shift=delta.tolist()))
        rows.append(dict(author=CREDIT,model=name,sites=n,trials=trials))
    return rows

def symmetry():
    return dict(cases=[r for name in VARIANTS for r in run_motion(name)])

def shifted_moments(l):
    """Carry both absolute origins through the actual uncentered binary64 moments."""
    x=l.xyz.astype('d');z=l.z
    result=[]
    for t in l.levels:
        errors=np.zeros((5,5));ref=np.zeros((5,5))
        m=len(t.pivot);pack=max(1,8192//t.block)
        for start in range(0,m,pack):
            stop=min(start+pack,m)
            idx=(np.arange(start*t.block,stop*t.block)-t.shift).reshape(stop-start,t.block)
            idx[(idx<0)|(idx>=l.n)]=-1
            c,p,wc,w=t.take(start,stop)
            raw=radial(x,z,idx,p)
            u=raw
            if c.shape[1]:
                u=raw-(radial(x,z,idx,c)@wc)@radial(x,z,c,p)
            dual=u@w
            def values(offset):
                y=(x[idx]-offset)/32.
                obs=np.concatenate((np.ones_like(y[:,:,:1]),y,(y*y).sum(2,keepdims=True)),2)
                up=(u.swapaxes(2,3)@obs[:,None])/(1.+raw.sum(2))[:,:,:,None]
                fields=dual@up
                s=fields[:,:,:,0:1]
                vec=y[:,None]*s-fields[:,:,:,1:4]
                t2=obs[:,None,:,4:]*s-2.*np.sum(y[:,None]*fields[:,:,:,1:4],axis=3,keepdims=True)+fields[:,:,:,4:]
                return np.concatenate([s,vec,t2],3)
            ref0=values(0.);diff=values(SHIFT)-ref0
            ref+=np.sum(ref0**2,axis=(0,2));errors+=np.sum(diff**2,axis=(0,2))
        u=np.sqrt(errors/np.maximum(ref,1.e-60))
        ensure(np.isfinite(u).all() and u.max()<5.e-6,f'Origin shift {t.label} {u.max()}')
        result.append(dict(author=CREDIT,tier=t.label,relative=u.tolist(),maximum=float(u.max())))
    return result

def origin(o,w,l,p):
    z=prepare(o,MAIN,origin=SHIFT)
    a=Stream(l,4096);b=Stream(z,4096)
    a.panels();out=b.forward(w)
    diffs=[relative(a.d[:,j],b.d[:,j]) for j in [*range(27,37),*range(49,64)]]
    e=[relative(l.restore(out)[:,i],p[:,i]) for i in range(4)]
    ensure(max(diffs+e)<5.e-6,'Origin restoration')
    return dict(author=CREDIT,shift=SHIFT.tolist(),absolute=shifted_moments(l),rebased=diffs,outputs=e,sites=l.n)

def pieces(w,o,ref):
    l=prepare(o,MAIN)
    y,data=operator.fields(l);q=data[1]
    grad=near.gradient(y,data[2],False)
    def channels(a):
        s,v,t=operator.first(a,data,MAIN)
        c=network.scalar(w,s,v,MAIN)
        u=.5*(c*t+operator.action(a,data,MAIN,c*q[:,None]))
        return mx.stack([mx.sum(u[:,i:j],axis=1) for i,j in ((0,8),(8,23),(23,47))],axis=1)
    results=[];terms=[]
    for j,key in enumerate(('localized_global','ordinary_projections','direct_neighbors')):
        (u,),(g,)=mx.vjp(lambda a:channels(a)[:,j],[y],[.5*q])
        val=l.restore(fp(operator.unpack(u,g,grad)))
        terms.append(val)
        results.append(dict(author=CREDIT,component=key,alone=score(val,ref)))
    total=sum(terms)
    full=l.restore(fp(operator.mixed(w,y,data,MAIN)))
    ensure(relative(total,full)<2.e-6,'Energy channel sum')
    for row,t in zip(results,terms):row['without']=score(total-t,ref)
    return dict(author=CREDIT,name=o.name,parts=results,reassembly=relative(total,full),full=score(full,ref))

def stability():
    obs=surface();spacing0=spacing(obs)
    ensure(.04<=spacing0['minimum'] and spacing0['maximum']<.35 and spacing0['edges_below']>.95,'Surface geometry')
    c=crystal();r=truth(obs);s=truth(c)
    diameter=float(np.linalg.norm(c.x.astype('d')[np.argmax(c.x.sum(1))]-c.x[np.argmin(c.x.sum(1))]))
    ensure(diameter>140.,'Crystal diameter witness')
    checks=[atom_input('N2',key,n) for key,n in [('3WU2',512),('halite',512),('3WU2',2048)]]
    rows=[]
    def visit(step,w,g):
        if step not in (0,250):return
        dense=score(forward(MAIN,geometry(MAIN,obs),w),r)
        ensure(dense['force_relative']<.85,'Dense force')
        d=geometry(MAIN,c)
        p=forward(MAIN,d,w)
        far=score(p,s)
        if step==250:ensure(max(far['potential'],far['force_relative'])<.4,'Crystal transfer')
        shift=origin(c,w,d[0],p)
        probes=[]
        for o in checks:
            x=forward(MAIN,geometry(MAIN,o),w)
            probes.append(dict(conservation(MAIN,o,[x],[w])[0],name=o.name))
        mean=float(np.mean([x['residual'] for x in probes]))
        print('Stability',step,dense['force_relative'],far['potential'],far['force_relative'],mean,flush=True)
        ensure(mean<=.05,'Mean displacement residual')
        split=[pieces(w,obs,r),pieces(w,checks[2],labeled(checks[2]).ref)]
        rows.append(dict(author=CREDIT,step=step,surface=dense,crystal=far,origin=shift,probes=probes,mean=mean,channels=split))
        mx.clear_cache();gc.collect()
    trial=train.run(MAIN,13,train.dataset(MAIN),250,visit)
    return dict(spacing=spacing0,diameter_lower_bound=diameter,trial=trial,checks=rows)
