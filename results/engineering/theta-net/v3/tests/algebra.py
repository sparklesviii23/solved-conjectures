# (c) 2026 Vlad-Andrei Pomirleanu
"""Independent finite witnesses for the four-symbol, lattice and transport operators."""
import math
import hashlib
import numpy as np
from scipy.spatial.distance import cdist
from theta3.hankel import convolution,integers,schur,schoenberg
from theta3.lattice import hadamard,quantize,walsh,gram
from theta3.recruit import feasibility,select
from theta3.isometry import contraction,rotate,bf_distance
from theta3.chirality import handedness,step_chi,invariants,coarse
from theta3.priors import screw
from theta3.ribbon import decompose
from theta3.config import Config
from theta3.training import Solver,flat
from theta3.streaming import pack_state,step_state
from theta3.folded import relative
from omega.dyadic import exact_sum
from tests.interval import interval
from tests.subnormal import patterns
from inputs import AUTHOR

def integer_bound():
    # Bound either coordinate under each absolute shear increment with outward integer rounding.
    delta=2**24
    q=p=delta
    path=[]
    for step in range(4):
        p+=(45*delta+99)//100+2
        q+=(68*delta+99)//100+2
        path.append([p,q])
    assert max(q,p)<2**31
    return dict(author=AUTHOR,spacing_bits=24,modulus=2**32,intervals=path,
                limit=2**31-1,headroom=2**31-1-max(q,p),integer_dot_bound=64*127*127)

def grading(o,x,w,seed):
    a,b,d=[o.array(t) for t in (x,w,seed)]
    if o.is_torch:
        u,v=a.requires_grad_(True),b.requires_grad_(True)
        y=contraction(o,u,v)
        g=o.xp.autograd.grad(y,(u,v),d)
    else:
        f=lambda u,v:contraction(o,u,v)
        y,g=o.xp.vjp(f,[a,b],[d])
        if isinstance(y,(list,tuple)):y=y[0]
    return [o.numpy(v).copy() for v in (y,*g)]

def make_stems(n,length,stems):
    x=np.arange(n*3).reshape(n,3).astype(float)*.001
    mate=np.full(n,-1,'i')
    stacks=[]
    for j in range(stems):
        i=2*length*j
        idx=np.arange(i,i+length)
        s=np.stack((idx,2*i+2*length-1-idx),1)
        shape=screw(length)
        if j:shape=shape[:,:,[2,0,1]]+[33.,-10.,11.]
        x[s]=shape
        mate[s[:,0]]=s[:,1]
        mate[s[:,1]]=s[:,0]
        stacks.append(s)
    return x,mate,stacks

def cases(o):
    tests=[];fail=[];worst={};cert=hashlib.sha256()
    def check(test,value,tol=0.):
        if not isinstance(value,(bool,np.bool_)):
            value=float(value)
            if np.isfinite(value):
                worst[test]=max(worst.get(test,0.),value)
                passed=value<tol if tol else value==0
            else: passed=False
        else: passed=bool(value)
        label=f"{test}/{k:02}"
        tests.append(label)
        if not passed:fail.append([label,str(value)])
    mirrors=0
    for k in range(36):
        n=8+2*(k%13)
        rng=np.random.default_rng(7461+k)
        c=(8,16,24,32,64,96)[k%6]
        a=rng.normal(size=(n,64)).astype("f")
        w=(rng.normal(size=(64,c))*.125).astype("f")
        d=rng.normal(size=(n,c)).astype("f")
        if k%4==0:
            a[:]=0
            a[np.arange(n),rng.integers(0,64,n)]=np.float32(2**(k//4+11))
        elif k%4==1:
            a[:,k%64]*=2**15
        elif k%4==2:
            a*=2**-13
        y,gx,gw=grading(o,a,w,d)
        check("mixed matrix",relative(y,a.astype(float)@w),2.e-6)
        check("left derivative",relative(gx,d.astype(float)@w.T),2.e-6)
        check("right derivative",relative(gw,a.astype(float).T@d),2.e-6)
        check("finite slices",np.isfinite(y).all())
        z=rotate(o,o.array(a))
        check("Walsh round trip",relative(o.numpy(rotate(o,z)),a),1.e-6)
        check("Walsh energy",abs(np.linalg.norm(o.numpy(z).astype(float))/np.linalg.norm(a.astype(float))-1.),5.e-7)
        check("orthogonal coordinates",relative(o.numpy(z),a.astype(float)@hadamard()/8),6.e-7)
        m=rng.normal(size=(n,64,4)).astype("f")
        if k%3==0:m[0]=0
        q,s=quantize(m)
        check("code range",int(np.abs(q.astype(int)).max())<=127)
        check("scale power",np.all(np.frexp(s.astype("f"))[0]==.5))
        check("storage density",q.nbytes+s.nbytes==258*n)
        rank16,h=quantize(m,16)
        check("ultra density",rank16.nbytes+h.nbytes==66*n)
        i,j=np.arange(n),np.roll(np.arange(n),k+1)
        dot=integers(q,i,j)
        check("exact signed dot",np.array_equal(dot,q.astype("i")@q[j].astype("i").swapaxes(1,2)))
        ag=o.array(q.astype("f"));bg=o.array(q[j].astype("f"))
        exact=o.numpy(ag@bg.swapaxes(1,2))
        check("backend integer contraction",np.array_equal(exact,dot))
        cert.update(exact.tobytes())
        check("scaled Gram",np.array_equal(gram(q,s,i,j),exact*(s.astype("f")*s[j].astype("f"))[:,None,None]))
        check("quantization radius",np.all(np.abs(walsh(m.swapaxes(1,2))-q*s.astype('f')[:,None,None])<=.50001*s.astype("f")[:,None,None]))
        values=rng.integers(-2**28,2**28,(n,7),dtype=np.int32)
        d1=rng.integers(-2**27,2**27,(n,7),dtype=np.int32)
        v,r=o.array(values),o.array(d1)
        check("signed shear inverse",np.array_equal(o.numpy((v+r)-r),values))
        cloud=rng.normal(size=(n,3))
        metric=cdist(cloud,cloud)
        ev,u=schoenberg(metric)
        centered=cloud-cloud.mean(0)
        check("signed spectrum",relative((u*ev)@u.T,centered@centered.T),2.e-12)
        idx,f=schur(cloud,3)
        check("pivot rank",len(set(idx))==3)
        check("Schur reconstruction",relative(f@f.T,cloud@cloud.T),2.e-5)
        amplitudes=rng.normal(size=(n,4))
        pair=rng.normal(size=(4,4))
        r=convolution(amplitudes,pair)
        i,j=np.indices((n,n))
        ref=np.bincount((i+j).ravel(),weights=(amplitudes@pair@amplitudes.T).ravel())
        check("Hankel sum",relative(r,ref),1.e-11)
        check("sum index reversal",relative(convolution(amplitudes[::-1],pair),r[::-1]),1.e-11)
        check("triangle slack",feasibility(metric,np.arange(min(n,8))).min()>=.5-1.e-6)
        for stems in (1,2):
            length=2+(k%7)
            x,mate,stacks=make_stems(4*length+3,length,stems)
            R,_=np.linalg.qr(rng.normal(size=(3,3)))
            R[:,0]*=np.linalg.det(R)
            x=x@R+2*rng.normal(size=3)
            y=x*[1.,-1.,1.]
            ok=handedness(x,stacks)>0 and handedness(y,stacks)<0
            check(f"planted sign {stems}",ok)
            check(f"alternating form {stems}",np.max(abs(invariants(x,stacks)+invariants(y,stacks))),1.e-8)
            check(f"active vote {stems}",coarse(decompose(mate),x)[2].all())
            mirrors+=int(ok)
        n=48+k%5
        a=np.zeros((n,n),bool)
        for i,j in [(0,13),(6,25),(31,47)]:a[i,j]=a[j,i]=True
        data=dict(active=a,cavity=True,plaque=(.12,.2,0.,6),population=3,
                  feasible=np.ones_like(a,"f"),cross_fit=np.zeros_like(a,"f"),intensity_weight=.1)
        order,coords,adj=select(o,o.array(np.full(a.shape,-10.-k,"f")),o.convert(data))
        check("three live patches",np.array_equal(np.unique(o.numpy(order)),[0,1,2,3]))
        check("endpoint exclusion",len(set(o.numpy(coords).ravel()))==6)
        check("finite constant score",np.isfinite(o.numpy(adj)).all())
        if o.device=="metal":
            bf=rng.integers(-5,5,(2,8,8)).astype('f')
            ds=o.numpy(bf_distance(o.array(bf)))
            check("wide distance",np.all(ds==np.sum((bf[:,:,None]-bf[:,None])**2,-1)))
    if len(set(tests))!=len(tests) or len(tests)<540:raise ArithmeticError("Case registry")
    return dict(author=AUTHOR,labels=tests,count=len(tests),failures=fail,maximum=worst,
                integer_digest=cert.hexdigest(),mirror_pairs=mirrors,expected_pairs=72)

def ring(o):
    cfg=Config()
    solver=Solver(o,-1.,3)
    w=solver.unravel(solver.w)
    params=tuple(w[f"{key}{j}"] for j in (0,1) for key in ("a","b","w","c"))
    rng=np.random.default_rng(981)
    x=o.array(rng.normal(size=(32,8,64)).astype("f"))
    d=o.array(rng.normal(size=(32,8,32)).astype("f"))
    a=pack_state(o,x,cfg)
    expected=[o.numpy(v).copy() for v in a[:2]]
    b=step_state(o,a,d,params,cfg)
    c=step_state(o,b,d,params,cfg,True)
    changes=sum(np.count_nonzero(o.numpy(z)!=t) for z,t in zip(c[:2],expected))
    assert all(t.dtype==o.i32 for t in c[:2])
    if changes:raise ValueError("Inverse")
    orig=o.numpy(w["metric_in"]@w["gauge"]).copy()
    transport=[]
    if not o.is_torch:
        solver.step=100
        solver.teleport()
        w=solver.unravel(solver.w)
        transport.append(relative(o.numpy(w["metric_in"]@w["gauge"]),orig))
    else:
        factor=2.**((o.ids(64)%3)-1).float()
        transport.append(relative(o.numpy((w["metric_in"]/factor[None])@(w["gauge"]*factor[:,None])),orig))
    assert max(transport)<1.e-6
    return dict(author=AUTHOR,integer_changes=int(changes),gauge=max(transport),params=solver.params,
                positive_range=integer_bound(),sinkhorn=interval())
